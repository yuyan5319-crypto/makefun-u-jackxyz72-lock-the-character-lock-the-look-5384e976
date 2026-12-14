# Locked Look — 1 character, 5 locks, 0 drift

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yuyan5319-crypto/makefun-u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yuyan5319-crypto/makefun-u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A program that writes one reusable AI-video formula (under the 1,000-character
gate) for keeping an original animated character recognisable in every shot,
with one steady voice and a polished finish.

## What the formula locks down

1. **Identity sheet** — turnaround, six faces, three poses, and frozen anchors:
   face/eyes/brows, hair and outfit with hex colours, a palette of at most
   four, head-to-body proportion, and a signature prop. LoRA/adapter where the
   tool supports one, otherwise the sheet rides along as a character
   reference on every shot.
2. **Shot template** — bracketed slots for anchors (verbatim), action, place
   and props, camera/move/framing, light/colour and style, plus a fixed seed
   and a negative prompt that names the classic drift failures.
3. **Continuity** — same seed, reference weight 0.7–0.9, edit denoise capped
   at 0.45, a wardrobe/prop/background bible, each shot seeded from the prior
   last frame, matched direction and eyeline, and a five-anchor reject rule:
   regenerate, never patch drift.
4. **Voice and sound** — one locked pitch/pace/accent profile from a clean
   30-second sample, dialogue capped at 14 chars/sec, audio recorded or
   synthesised before animating so lip-sync follows the voice, ambience and
   music levels in dB, SFX only on visible action, peaks at −1 dB.
5. **Finish** — generate at 720p, deflicker, inpaint hands/face, interpolate
   12→24 fps, upscale 2× last, and export settings (resolution, codec, frame
   rate, bitrate, audio) that survive the pipeline.
6. **Fix list** — one-line cures for drift, outfit swaps, flicker, lip
   mismatch and mush.

## Run

```sh
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

`main.py` self-checks the gate (1–1,000 characters, non-blank) before writing
and reads the file back afterwards. No dependencies, no network.

## Licence

MIT — see `LICENSE`.
