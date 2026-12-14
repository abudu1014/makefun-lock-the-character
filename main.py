"""make.fun entry: Lock the Character, Lock the Look.

Writes the reusable AI video formula to /output/entry.txt as UTF-8, exactly as
given, with no trailing newline.
"""
import os

OUTPUT_DIR = "/output"
MAX_CHARS = 1000

ENTRY_LINES = [
    '1 ANCHOR: Character sheet (front/side/back, 6 expressions, palette, proportions). Freeze an ID line, paste it in every prompt: "Mia,9,round face,black bob,red scarf,teal coat,3-head proportions,flat 2D."',
    "2 TEMPLATE: [ID]+[one action]+[shot/angle]+[light]+[style]; one action per 3-5s clip. Negative: new face/outfit, extra fingers, morphing, flicker, watermark.",
    "3 CONTINUITY: Same seed + reference/LoRA if supported. Keyframes first, animate between; chain: last frame = next first frame. Log wardrobe/props/set/direction; change one variable per retry.",
    "4 VOICE: One profile (age/pitch/pace/accent) for all lines. Lock dialogue timing pre-animation, lip-sync to it, constant room tone, music -18dB under dialogue, SFX on visible actions.",
    "5 QC: Compare first/mid/last frames; upscale last; interpolate clean motion; regenerate drift. Export 1080x1920/25fps.",
    "FIX: Face drift>stronger ref, shorter clip. Outfit change>repeat wardrobe in ID. Flicker>lower motion, lock seed. Bad lips>re-time, re-sync.",
]

ENTRY_TEXT = "\n".join(ENTRY_LINES)


def main() -> None:
    if not ENTRY_TEXT.strip() or len(ENTRY_TEXT) > MAX_CHARS:
        raise SystemExit("entry.txt must hold 1 to %d characters" % MAX_CHARS)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
