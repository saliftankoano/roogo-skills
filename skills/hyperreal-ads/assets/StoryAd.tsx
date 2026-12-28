import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Video } from "@remotion/media";
import type { ReactNode } from "react";

type Cue = { startMs: number; endMs: number; text: string };
type Props = {
  scene: string;
  mix: string;
  cues: Cue[];
  ending?: { from: number; content: ReactNode; fullLogo?: boolean };
  badge?: string;
  captionBottom?: number;
  fontFamily?: string;
};

// All files are public-relative. The mix spans the complete edit.
export function StoryAd({
  scene,
  mix,
  cues,
  ending,
  badge,
  captionBottom = 485,
  fontFamily = "Arial, sans-serif",
}: Props) {
  const { durationInFrames, fps } = useVideoConfig();
  const cut = ending?.from ?? durationInFrames;
  const frame = useCurrentFrame();
  if (
    !Number.isInteger(cut) ||
    cut < 1 ||
    (ending && cut >= durationInFrames)
  ) {
    throw new Error("Ending must begin inside the composition");
  }
  let previousEnd = 0;
  const captions = cues.map(({ startMs, endMs, text }) => {
    const from = Math.round((startMs * fps) / 1000);
    const to = Math.round((endMs * fps) / 1000);
    if (
      !Number.isFinite(from + to) ||
      from < previousEnd ||
      from >= to ||
      to > cut ||
      !text.trim()
    ) {
      throw new Error("Check caption timing or text at " + startMs + "ms");
    }
    previousEnd = to;
    return (
      <Sequence key={from} from={from} durationInFrames={to - from}>
        <AbsoluteFill
          style={{
            justifyContent: "flex-end",
            alignItems: "center",
            paddingBottom: captionBottom,
          }}
        >
          <div
            style={{
              maxWidth: 880,
              textAlign: "center",
              whiteSpace: "pre-line",
              fontFamily,
              fontSize: 53,
              lineHeight: 1.15,
              letterSpacing: -0.6,
              color: "white",
              WebkitTextStroke: "3.2px #161318",
              paintOrder: "stroke fill",
              textShadow: "0 2px 4px #000c, 0 1px 14px #0005",
            }}
          >
            {text}
          </div>
        </AbsoluteFill>
      </Sequence>
    );
  });
  return (
    <AbsoluteFill style={{ backgroundColor: "#111" }}>
      <Sequence durationInFrames={cut}>
        <Video
          src={staticFile(scene)}
          muted
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </Sequence>
      <Audio src={staticFile(mix)} />
      {captions}
      {ending && <Sequence from={cut}>{ending.content}</Sequence>}
      {badge && !(ending?.fullLogo && frame >= cut) && (
        <Img
          src={staticFile(badge)}
          style={{ position: "absolute", right: 68, top: 128, width: 115 }}
        />
      )}
    </AbsoluteFill>
  );
}

// For a straight-on still photograph already framed at 1080 by 1920.
// Measure the four edges of the display in composition pixels.
export function PhoneInsert({
  plate,
  screen,
  children,
  handheld = false,
}: {
  plate: string;
  screen: {
    left: number;
    top: number;
    width: number;
    height: number;
    borderRadius: number;
  };
  children: ReactNode;
  handheld?: boolean;
}) {
  const { fps } = useVideoConfig();
  const t = useCurrentFrame() / fps;
  const transform = handheld
    ? "scale(1.035) rotate(" +
      0.42 * Math.sin(t * 1.6) +
      "deg) translateY(" +
      4 * Math.cos(t * 2.2) +
      "px)"
    : undefined;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ transform }}>
        <Img
          src={staticFile(plate)}
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
        <div
          style={{
            position: "absolute",
            ...screen,
            overflow: "hidden",
            filter: "brightness(.97) saturate(.96) blur(.23px)",
          }}
        >
          {children}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
}
