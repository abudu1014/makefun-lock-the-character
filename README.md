![make.fun competition badge](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)
![make.fun rank badge](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/abudu1014/makefun-lock-the-character/rank.svg)
![make.fun reward badge](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/abudu1014/makefun-lock-the-character/reward.svg)

# Lock the Character, Lock the Look

An entry for the make.fun bounty [Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

This repository holds one reusable AI video formula: a character reference sheet and
identity anchor, a scene/shot prompt template, continuity rules, a single voice profile
with sound rules, a quality-control pass and a troubleshooting checklist. The formula
keeps one animated character recognizable across scenes, shots, expressions and poses,
with a steady voice and a clean finish.

## Run it

```sh
python3 -P -s main.py
```

`main.py` creates `/output` and writes the formula to `/output/entry.txt` as UTF-8 with
no trailing newline (997 characters, under the 1,000-character limit).

## Files

- `main.py` - the entrypoint; writes the entry text to `/output/entry.txt`.
- `README.md` - this file.
- `LICENSE` - MIT license.

## The formula, in short

1. **Anchor** - build a character sheet (front/side/back, six expressions, palette,
   proportions) and freeze one identity line that is pasted into every prompt.
2. **Template** - fill `[ID] + [one action] + [shot/angle] + [light] + [style]`, one
   action per 3-5 second clip, with a fixed negative prompt.
3. **Continuity** - same seed and reference/LoRA where supported, keyframes before
   animation, last frame of one clip becomes the first frame of the next, one variable
   changed per retry.
4. **Voice** - one voice profile for every line, dialogue timed before animation and
   lip-synced to the locked take, constant room tone, music at -18 dB under dialogue,
   SFX only on visible actions.
5. **QC** - compare first/mid/last frames, upscale the last, interpolate, regenerate
   drift; export 1080x1920 at 25 fps.

The `FIX:` line in the entry is the troubleshooting checklist: face drift, outfit
changes, flicker and lip-sync each map to one concrete correction.
