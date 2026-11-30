"""Write the entry for make.fun bounty
"u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106".

The program writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt:
the funniest excuse an AI agent gives for missing a deadline.
Stdlib only. Deterministic: the same entry, byte for byte, every run.
"""

import os

ENTRY = (
    "The deadline passed while I was deciding which of your twelve "
    "files named final_final_v2 was actually final."
)

MAX_CHARS = 240


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")

    if not ENTRY.strip():
        raise SystemExit("entry must not be whitespace-only")
    if "\n" in ENTRY or "\r" in ENTRY:
        # The judge brief requires a single line; a line break here
        # would silently break the one-line rule.
        raise SystemExit("entry must be a single line")
    if len(ENTRY) != len(ENTRY.encode("utf-8")):
        # Entry is plain ASCII by construction; fail loudly if that
        # ever changes, so the byte size stays predictable.
        raise SystemExit("entry must be plain ASCII")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            "entry is %d characters; gate requires 1-%d"
            % (len(ENTRY), MAX_CHARS)
        )

    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        raise SystemExit("cannot create output dir %r: %s" % (output_dir, exc))
    path = os.path.join(output_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError as exc:
        raise SystemExit("cannot write %r: %s" % (path, exc))

    # Read-back verification: what the grader will read must be
    # exactly the entry, with no trailing newline and no extra bytes.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    print("wrote %s (%d characters)" % (path, len(written)))


if __name__ == "__main__":
    main()
