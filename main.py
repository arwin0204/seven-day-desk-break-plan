#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun bounty entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment. Safety of every movement comes first, then how specific
each day is, then how easily a beginner can follow it cold.
"""

import os
import sys

ENTRY = """Seven-Day Desk-Break Plan — one 5-minute routine a day, no equipment. Sit tall, feet flat. Move slowly, never bounce or force a stretch; stop at once if anything hurts, tingles, or makes you dizzy. Hold each stretch 15-20 seconds.

Day 1 — Neck & shoulders: chin tucks x5; ear to each shoulder, 20 sec; shoulder rolls x10 each way.
Day 2 — Eye rest: gaze 20 ft away, 20 sec, x6; blink slowly x10; palm closed eyes, 30 sec.
Day 3 — Posture reset: sit tall, squeeze shoulder blades 5 sec, x5; stand, reach arms overhead, 20 sec.
Day 4 — Hands & wrists: spread fingers wide 5 sec, x5; wrist circles x10 each way; palms together, press down gently, 20 sec.
Day 5 — Back & hips: seated twist each side, 20 sec; stand, hands on hips, side bends x5 each side.
Day 6 — Breathing reset: inhale 4 counts, exhale 6, x6 slow breaths; drop shoulders on each exhale.
Day 7 — Full reset: favourite move from each day, one minute each, then the Day 2 eye rest.

Do it once mid-morning or mid-afternoon."""


def main() -> int:
    text = ENTRY.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of gate range 1-1000", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
