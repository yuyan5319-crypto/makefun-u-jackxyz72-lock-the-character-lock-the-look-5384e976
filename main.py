#!/usr/bin/env python3
"""Writes one reusable AI-video formula (<=1000 chars) to entry.txt."""
import os

ENTRY = """LOCKED LOOK
1 SHEET: turnaround+6 faces+3 poses. Anchors: face/eyes/brows, hair+hex, outfit+hex, palette<=4, head:body 1:5, signature prop. LoRA/adapter if supported, else REF as char-ref every shot.
2 SHOT: "[anchors verbatim]+[action]+[place/props]+[camera/move/framing]+[light/colour]+[style], seed fixed". Neg: "new face/hair/outfit, extra fingers, morph, text".
3 CONTINUITY: same seed, REF .7-.9, denoise<=.45; wardrobe/prop/bg bible:hex+pos; start=prior last frame, match direction/eyeline; fail 5-anchor check=regenerate, never patch.
4 VOICE: locked pitch/pace/accent (30s clean sample); dialogue<=14 chars/s, record/TTS first, lip-sync to audio, vowels shape mouth; ambience-24dB, music-18dB ducked, SFX=visible action only, peaks-1dB.
5 FINISH: 720p, deflicker, inpaint hands/face, 12->24fps, 2x upscale last; export 1080x1920/1920x1080 H.264 24fps 12-16Mbps AAC320k.
FIX drift:REF up,motion down; outfit:restate anchors; flicker:lock seed; lips:re-time audio; mush:shorter/closer."""


def main() -> None:
    # Gate self-check: 1..1000 chars, not only whitespace.
    assert ENTRY.strip() and 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:  # read back what was written
        assert fh.read() == ENTRY


if __name__ == "__main__":
    main()
