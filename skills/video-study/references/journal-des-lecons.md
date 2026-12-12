# Lessons journal

One line per accepted improvement: date, lesson, evidence. Newest first.

- 2026-11-24: Download the whole video, then measure windows of the local file. Salif's choice after seeing that streaming into ffmpeg fails (403) and window-only fetching still needs yt-dlp. Names are corrected against the captions after transcription: Whisper wrote Delaurieres for Deslauriers. Passing the names to Whisper as a prompt was tried and removed: it dropped the sentence punctuation and cut measured pauses from 21 to 16 a minute.
- 2026-11-24: `--debut/--fin` cut one clip for picture and sound together. Before, only the picture was windowed, so a 13 minute video meant transcribing all 13 minutes. Evidence: first live run, Psycuro study.
- 2026-11-24: Subtitles are fetched apart from the video and only in the original language. Evidence: YouTube answered 429 on the auto-translated French subtitles and the whole download aborted with a message that wrongly blamed yt-dlp.
- 2026-11-24: Whisper glues a silence onto the start of the next word, so the gap between word timestamps misses most pauses under music. A word far longer than its syllables allow now gives the excess back as a pause. Evidence: on the Koh-Lanta sketch the first 23 s came out as one 51-word phrase with no pause; after the fix, 17 phrases and the 6 s reaction gaps appear.
- 2026-11-24: Measure level in the speech band (300 to 3400 Hz) and merge tokens split at an apostrophe ("c" + "'est"). Evidence: same run; stressed-word marks fired on almost every word of the opening line.
- 2026-11-24: Turn off conditioning on previous text and set a hallucination threshold. Evidence: the owner VSL transcript ended with "Merci. Merci." over the music tail, which nobody says.
- 2026-11-24: Animated pieces with soft transitions are under-counted by cut detection (owner VSL: 2 shots in 81 s), so long takes are also sampled every 4 s and the workflow says to check the count against the sheets.
