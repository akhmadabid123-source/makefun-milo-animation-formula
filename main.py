#!/usr/bin/env python3.13
"""Scene-Locked Milo formula: writes the formula (1-1000 chars) to /output/entry.txt.

Deterministic, standard library only, no input, no network.
Gate: UTF-8 text of 1 to 1000 characters in /output/entry.txt.
"""

import os

FORMULA = """LOCK-3 MILO: paste CHAR+LOOK verbatim; vary only ACTION/CAM/LIGHT%.
CHAR="Milo chibi orange tabby head:body1:1.4, emerald eyes, cream muzzle/belly/paws, 3 forehead stripes, ringed tail, teal collar, brass bell" Milo_sheet.png --cref --cw100 --seed424242
LOOK="Pixar 3D 35mm, teal rainy night/amber lantern, rim light, wet cobbles, fine rain, grain" Neg:morph,flicker,extra limbs,no bell,drift
FLOW:Flux still9:16 cfg3.5 steps28>approve>Kling2.1 img2vid5s/24fps motion.35 slow push, endN=startN+1>Topaz1080x1920>DaVinci LUT3200K>H.264-14LUFS. Drift:regen seed motion.2
SOUND:no dialogue; rain loop-20dB, paw taps, bell/step, lit hum220Hz-26dB, piano C72BPM-12dB, meow 1 ElevenLabs ID .65/.85
SCENES CHAR+LOOK+:1 rainy street alone, unlit lantern, blue90 wide 2 paw on cold lantern, bell silent, CU 3 gold flicker, sparkles, hum/piano in 4 carries lantern, puddles, tracking 5 shares glow, wet sparrow, awning amber50 6 dawn rain eases, silhouettes amber80 pull-back. QA:#E8893B/#147D82/#FFB84D."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
