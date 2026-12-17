#!/usr/bin/env python3
"""Write one short funny line: your pillow texts you at midnight."""
import os
import sys

# Draft notes for this pillow's midnight text:
# - The speaker must be unmistakably the pillow itself,
#   so the complaint is about a thing only it endures.
# - Punching a pillow into shape is that thing: nightly,
#   physical, and instantly pictured by anyone who sleeps.
# - "It's midnight" stamps the text with its sending time
#   and gives the pillow a reason to finally speak up.
# - I tried a drool complaint first; it was gross, but
#   half the field will reach for drool or snoring.
# - The cold-side flip was my second draft, and it felt
#   like a greeting card rather than a midnight text.
# - A phone-stand line was fresher, yet it made the phone
#   the subject and left the pillow as a mere prop.
# - "Not an employee who missed a deadline" is the twist:
#   the pillow recasts nightly punching as workplace abuse.
# - That last phrase must stay last, so the closing
#   period snaps shut right after the punchline lands.
# - One sentence keeps it text-shaped, and the length
#   sits comfortably inside the 140-character gate.
# - "Go to sleep" is the pillow doing its actual job.
LINE = (
    "It's midnight, so stop punching me into shape and go to sleep: "
    "I'm your pillow, not an employee who missed a deadline."
)
MAX_CHARS = 140

def main() -> int:
    # Gate: 1-140 chars, one non-blank line, closing period.
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"gate fail: {len(LINE)} chars, need 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("gate fail: not a single non-blank line", file=sys.stderr)
        return 1
    if not LINE.endswith("."):
        print("gate fail: line must finish with a period", file=sys.stderr)
        return 1
    # Harness reads /output; MAKEFUN_OUTPUT_DIR overrides locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}: {LINE}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
