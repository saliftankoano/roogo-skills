#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "librosa"]
# ///
"""Measure the sound: speaking pace, pauses, stressed words, music level, tempo, cut timing.

Usage: uv run audio.py <video> --out <dossier> [--langue fr] [--visuel <dossier>/visuel.json]
       (plain `python3 audio.py ...` also works; tempo and beats then need librosa installed)
Writes <dossier>/audio.json and audio.md (the "pace score": every phrase with its
speed, every pause with its length, stressed words marked).

This script measures; it does not hear. Timbre, warmth, accent and whether a
delivery is funny or sincere are judgements to make from the transcript, the
numbers and the frames, and to label as judgements.
"""
import argparse, json, pathlib, re, shutil, statistics, subprocess, sys

import numpy as np

SR = 22050
HOP = 0.010
VOWELS = re.compile(r"[aeiouyàâäéèêëîïôöùûüœæ]+", re.I)


def load_audio(video, voice_band=False):
    af = ["-af", "highpass=f=300,lowpass=f=3400"] if voice_band else []  # where speech lives; drops bass and cymbals
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", str(SR)] + af + ["-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def envelope(y):
    hop, win = int(SR * HOP), int(SR * 0.025)
    n = max((len(y) - win) // hop, 1)
    idx = np.arange(n)[:, None] * hop + np.arange(win)[None, :]
    rms = np.sqrt((y[idx] ** 2).mean(axis=1) + 1e-12)
    return 20 * np.log10(rms + 1e-9)


def transcribe(video, out, langue, modele):
    tdir = out / "transcription"
    tdir.mkdir(exist_ok=True)
    wav = tdir / "voix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
    if not shutil.which("mlx_whisper"):
        print("mlx_whisper not found: pace and pauses skipped (pip install mlx-whisper, Apple Silicon).", file=sys.stderr)
        return None
    cmd = ["mlx_whisper", str(wav), "--model", modele, "--word-timestamps", "True",
           "--output-format", "json", "--output-dir", str(tdir), "--verbose", "False",
           "--condition-on-previous-text", "False", "--hallucination-silence-threshold", "2"]
    if langue:
        cmd += ["--language", langue]
    subprocess.run(cmd, check=True, capture_output=True)
    return json.loads((tdir / "voix.json").read_text())


def syllables(w):
    return max(len(VOWELS.findall(w)), 1)


def longest_quiet_run(db, t0, t1, thr):
    i0, i1 = max(int(t0 / HOP), 0), min(int(t1 / HOP), len(db))
    best = run = 0
    for v in db[i0:i1]:
        run = run + 1 if v < thr else 0
        best = max(best, run)
    return best * HOP


def lufs(video):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r, re.S)
    if not m:
        return {}
    j = json.loads(m.group(0))
    return dict(lufs=float(j["input_i"]), loudness_range=float(j["input_lra"]), true_peak=float(j["input_tp"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--langue", default=None, help="fr, en... (default: detected)")
    ap.add_argument("--modele", default="mlx-community/whisper-large-v3-turbo")
    ap.add_argument("--noms", default=None, help="comma-separated names from the captions, used to correct misspelt names")
    ap.add_argument("--visuel", default=None, help="visuel.json, to check where cuts fall against speech and beats")
    a = ap.parse_args()
    out = pathlib.Path(a.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)

    y = load_audio(a.video)
    if len(y) < SR:
        sys.exit("No audio track.")
    dur = len(y) / SR
    db = envelope(load_audio(a.video, voice_band=True))
    res = dict(duration=round(dur, 2), **lufs(a.video))

    tr = transcribe(a.video, out, a.langue, a.modele)
    words = []
    if tr:
        res["language"] = tr.get("language")
        for seg in tr.get("segments", []):
            for w in seg.get("words", []):
                t = w["word"].strip()
                if not t or w["end"] <= w["start"]:
                    continue
                if words and (t[0] in "'’-" or words[-1]["w"][-1] in "'’"):  # c + 'est -> c'est
                    words[-1]["w"] += t
                    words[-1]["end"] = float(w["end"])
                else:
                    words.append(dict(w=t, start=float(w["start"]), end=float(w["end"])))

    fixed = {}
    if a.noms and words:
        import difflib
        names = [n for n in a.noms.split(",") if n]
        low = {n.lower() for n in names}
        for w in words:
            core = re.sub(r"^\W+|\W+$", "", w["w"])
            if len(core) > 4 and core[0].isupper() and core.lower() not in low:
                best = difflib.get_close_matches(core, names, n=1, cutoff=0.8)
                if best and best[0][0] == core[0]:
                    fixed[core] = best[0]
                    w["w"] = w["w"].replace(core, best[0])
    if fixed:
        res["names_corrected"] = fixed

    phrases = []
    if len(words) >= 3:
        in_speech = np.zeros(len(db), bool)
        for w in words:
            in_speech[int(w["start"] / HOP): int(w["end"] / HOP)] = True
        speech_level = float(np.median(db[in_speech]))
        floor = float(np.percentile(db, 5))
        thr = floor + 0.4 * (speech_level - floor)

        # Whisper glues a silence onto the START of the word that follows it ("oui" lasting 2 s).
        # A word far longer than its syllables allow gives the excess back as a pause before it.
        for w in words:
            w["syl"] = syllables(w["w"])
        typ = statistics.median([(w["end"] - w["start"]) / w["syl"] for w in words])
        est = {}
        for i, w in enumerate(words):
            d, fair = w["end"] - w["start"], w["syl"] * typ * 1.6 + 0.1
            if i and d > max(0.6, 2 * fair):
                est[i - 1] = round(d - fair, 2)
                w["start"] = w["end"] - fair

        # Pauses. Whisper tends to stretch a word over the silence that follows it,
        # so the gap between timestamps under-reports; the level dip corrects it.
        for i, w in enumerate(words[:-1]):
            nx = words[i + 1]
            gap = max(nx["start"] - w["end"], 0.0)
            run = longest_quiet_run(db, (w["start"] + w["end"]) / 2, (nx["start"] + nx["end"]) / 2, thr)
            w["pause"] = round(max(gap, run if run >= 0.12 else 0.0, est.get(i, 0.0)), 2)
        words[-1]["pause"] = 0.0

        for w in words:
            i0, i1 = int(w["start"] / HOP), max(int(w["end"] / HOP), int(w["start"] / HOP) + 1)
            w["peak"] = float(db[i0:i1].max()) if i1 <= len(db) else speech_level
        syl_dur = statistics.median([(w["end"] - w["start"]) / w["syl"] for w in words])

        cur = []
        for w in words:
            cur.append(w)
            ends_sentence = w["w"][-1] in ".?!…"
            if w["pause"] >= 0.30 or (ends_sentence and w["pause"] >= 0.12):
                phrases.append(cur)
                cur = []
        if cur:
            phrases.append(cur)

        plist = []
        for ph in phrases:
            t0, t1 = ph[0]["start"], ph[-1]["end"]
            d = max(t1 - t0, 0.2)
            med_peak = statistics.median([w["peak"] for w in ph])
            for w in ph:
                marks = []
                if w["peak"] - med_peak >= 5 and len(w["w"]) > 3 and len(ph) >= 4:
                    marks.append("loud")
                if (w["end"] - w["start"]) / w["syl"] >= 1.8 * syl_dur and len(w["w"]) > 3 and w is not ph[0]:
                    marks.append("held")
                if marks:
                    w["stress"] = marks
            plist.append(dict(start=round(t0, 2), end=round(t1, 2), words=len(ph),
                              wpm=round(len(ph) / d * 60), syl_per_s=round(sum(w["syl"] for w in ph) / d, 1),
                              pause_after=ph[-1]["pause"], text=" ".join(w["w"] for w in ph),
                              inner_pauses=[w["pause"] for w in ph[:-1] if w["pause"] >= 0.15],
                              stressed=[w["w"].strip(".,;:?!…") for w in ph if w.get("stress")]))

        pauses = [w["pause"] for w in words[:-1] if w["pause"] >= 0.15]
        speech_span = words[-1]["end"] - words[0]["start"]
        talk = speech_span - sum(pauses)
        after_sentence = [w["pause"] for w in words[:-1] if w["w"][-1] in ".?!…"]
        after_comma = [w["pause"] for w in words[:-1] if w["w"][-1] in ",;:"]
        buckets = dict(micro_150_300ms=0, short_300_600ms=0, medium_600_1000ms=0, long_over_1s=0)
        for p in pauses:
            buckets["micro_150_300ms" if p < 0.3 else "short_300_600ms" if p < 0.6 else
                    "medium_600_1000ms" if p < 1.0 else "long_over_1s"] += 1
        curve = []
        for t in np.arange(0, dur, 10):
            n = sum(1 for w in words if t <= w["start"] < t + 10)
            curve.append(int(n * 6))
        res["voice"] = dict(
            words=len(words), first_word_at=round(words[0]["start"], 2), last_word_at=round(words[-1]["end"], 2),
            wpm_overall=round(len(words) / speech_span * 60), wpm_while_talking=round(len(words) / max(talk, 1) * 60),
            syllables_per_s_while_talking=round(sum(w["syl"] for w in words) / max(talk, 1), 1),
            speech_share_of_video=round(talk / dur, 2), pause_share_of_speech=round(sum(pauses) / speech_span, 2),
            pauses=len(pauses), pauses_per_minute=round(len(pauses) / speech_span * 60, 1), pause_buckets=buckets,
            median_pause_after_sentence=round(statistics.median(after_sentence), 2) if after_sentence else None,
            median_pause_after_comma=round(statistics.median(after_comma), 2) if after_comma else None,
            phrases=len(plist), median_words_per_phrase=statistics.median([p["words"] for p in plist]),
            longest_phrase_words=max(p["words"] for p in plist),
            phrase_wpm_range=[min(p["wpm"] for p in plist if p["words"] >= 3) if any(p["words"] >= 3 for p in plist) else None,
                              max(p["wpm"] for p in plist if p["words"] >= 3) if any(p["words"] >= 3 for p in plist) else None],
            wpm_per_10s=curve)
        res["phrases"] = plist

        # Music / ambience: what is left when nobody speaks.
        quiet = ~in_speech
        gaps_level = float(np.median(db[quiet])) if quiet.sum() > 50 else None
        res["mix"] = dict(voice_level_db=round(speech_level, 1), between_words_level_db=round(gaps_level, 1) if gaps_level else None,
                          bed_under_voice_db=round(speech_level - gaps_level, 1) if gaps_level else None)
        res["mix"]["reading"] = ("no bed: silence between phrases" if gaps_level is None or speech_level - gaps_level > 30 else
                                 "quiet bed well under the voice" if speech_level - gaps_level > 14 else
                                 "bed clearly audible under the voice" if speech_level - gaps_level > 7 else
                                 "music or ambience as loud as the voice (or sung/wall-to-wall speech)")
    else:
        res["voice"] = None
        res["note"] = "No speech found: music-only or silent video."

    try:
        import librosa
        tempo, beats = librosa.beat.beat_track(y=y, sr=SR, units="time")
        onset_env = librosa.onset.onset_strength(y=y, sr=SR)
        onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=SR, units="time", delta=0.25)
        res["rhythm"] = dict(tempo_bpm=round(float(np.atleast_1d(tempo)[0])), beats=len(beats), onsets_per_s=round(len(onsets) / dur, 2),
                             caution="Tempo is only meaningful when there is music; on bare speech it tracks syllables.")
    except ImportError:
        beats, onsets = [], []
        res["rhythm"] = dict(note="librosa missing: run with `uv run audio.py ...` for tempo and beats")

    if a.visuel and pathlib.Path(a.visuel).exists():
        cuts = json.loads(pathlib.Path(a.visuel).read_text()).get("cuts", [])
        if cuts:
            near = lambda t, arr, tol: bool(len(arr)) and float(np.min(np.abs(np.asarray(arr) - t))) <= tol
            c = dict(cuts=len(cuts))
            if len(beats):
                c["on_a_beat_pct"] = round(100 * sum(near(t, beats, 0.08) for t in cuts) / len(cuts))
                c["on_a_sound_hit_pct"] = round(100 * sum(near(t, onsets, 0.08) for t in cuts) / len(cuts))
            if words:
                inside = lambda t: any(w["end"] - 0.05 <= t <= w["end"] + max(w["pause"], 0.0) + 0.1 and w["pause"] >= 0.15 for w in words[:-1])
                talking = [t for t in cuts if words[0]["start"] <= t <= words[-1]["end"]]
                if talking:
                    c["in_a_speech_pause_pct"] = round(100 * sum(inside(t) for t in talking) / len(talking))
                c["before_first_word"] = sum(1 for t in cuts if t < words[0]["start"])
            c["reading"] = "Compare with chance: beats cover roughly 16 percent of the time at 120 bpm with this tolerance."
            res["cut_timing"] = c

    (out / "audio.json").write_text(json.dumps(dict(summary={k: v for k, v in res.items() if k != "phrases"},
                                                    phrases=res.get("phrases", []), words=words), ensure_ascii=False, indent=1))

    md = ["# Sound measurements\n"] + ([f"- Names corrected from the captions: {res['names_corrected']}"] if res.get("names_corrected") else []) + [ f"- Loudness: {res.get('lufs')} LUFS, range {res.get('loudness_range')} LU"]
    v = res.get("voice")
    if v:
        md += [f"- Language: {res.get('language')}; {v['words']} words; first word at {v['first_word_at']} s",
               f"- **Pace: {v['wpm_overall']} words/min overall, {v['wpm_while_talking']} while talking** "
               f"({v['syllables_per_s_while_talking']} syllables/s); phrase speeds from {v['phrase_wpm_range'][0]} to {v['phrase_wpm_range'][1]} wpm",
               f"- **Pauses: {v['pauses_per_minute']} per minute, {int(v['pause_share_of_speech'] * 100)}% of the speaking time**; {v['pause_buckets']}",
               f"- Median pause after a sentence {v['median_pause_after_sentence']} s, after a comma {v['median_pause_after_comma']} s",
               f"- Phrases: {v['phrases']}, median {v['median_words_per_phrase']} words between two breaths, longest {v['longest_phrase_words']}",
               f"- Words/min every 10 s: {v['wpm_per_10s']}",
               f"- Mix: {res['mix']['reading']} (voice {res['mix']['voice_level_db']} dB, between words {res['mix']['between_words_level_db']} dB)"]
    else:
        md.append("- No speech found.")
    r = res.get("rhythm", {})
    if "tempo_bpm" in r:
        md.append(f"- Rhythm: about {r['tempo_bpm']} bpm, {r['onsets_per_s']} sound hits/s ({r['caution']})")
    if "cut_timing" in res:
        md.append(f"- Cut timing: {res['cut_timing']}")
    if v:
        md += ["", "## Pace score", "",
               "One line per phrase (a phrase ends at a breath). `(0.2)` is a pause in seconds inside the phrase, "
               "**bold** is a word said louder, _italic_ a word held longer, `⏸` the pause before the next phrase. "
               "Pause lengths are good to about 0.05 s; under music they are less sure.", ""]
        for ph, meta in zip(phrases, res["phrases"]):
            bits = []
            for w in ph:
                t = w["w"]
                s = w.get("stress", [])
                t = f"**{t}**" if "loud" in s else f"_{t}_" if "held" in s else t
                bits.append(t)
                if w is not ph[-1] and w["pause"] >= 0.15:
                    bits.append(f"({w['pause']})")
            md.append(f"- `{meta['start']:6.2f}s  {meta['wpm']:3d} wpm` {' '.join(bits)}  `⏸ {meta['pause_after']}`")
    (out / "audio.md").write_text("\n".join(md) + "\n")
    print("\n".join(md[:14]))


if __name__ == "__main__":
    main()
