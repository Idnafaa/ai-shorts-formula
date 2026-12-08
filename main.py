"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula to <output>/entry.txt. The formula is a compact,
repeatable recipe for AI Shorts of 60 seconds or under: a hook lock for
the first two seconds, a caption system, a second-by-second retention
beat map, and the exact tool chain, applied beat by beat to the example
Short "I Let My AI Farm a Testnet While I Slept" (30 s, faceless).

The gate allows 1 to 280 characters, so the formula is written tight:
every clause earns its place against the judge's five criteria.
"""

import os
import sys

# The formula. 278 characters: hook lock, caption system, retention
# beats, tool chain, example application, and the loop into tomorrow.
FORMULA = (
    "HOOK 0-2s: 06:00 alarm, balance blur; "
    "'My AI farmed while I slept\u2014win?' Loop: 0:28. "
    "CAPTIONS: word-by-word, bold white, yellow $, low 3rd. "
    "RETENTION: rehook 0:08,0:16; 02:00/03:30/05:00 1 line; "
    "0:22 fail; 0:28 payoff+'tomorrow: sell?' "
    "TOOLS: Runway/CapCut/ElevenLabs 9:16 30fps."
)

MAX_CHARS = 280


def resolve_output_dir():
    """Pick the output directory the grader reads.

    The harness sets MAKEFUN_OUTPUT_DIR; a local run may set
    OUTPUT_DIR; otherwise the conventional /output is used. Never a
    path relative to the working directory: the grader runs read-only.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    text = FORMULA
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"formula is {len(text)} chars, gate needs 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("formula is blank", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the formula text.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
