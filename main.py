"""Santa's Late Delivery Excuse entry for make.fun.

The bounty asks for one line, 1-140 characters, in Santa's own voice,
explaining why a Christmas delivery is late. The frozen winning line
turns the excuse into gig-economy pettiness: the recipient's house
rated Santa 4.9 stars last year, Mrs. Alvarez gave a perfect 5.0 and
tips in cash, so she jumped the queue. The 0.1-star gap is the whole
joke and the whole punishment, which is why the wording below is
final and must not be edited.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.
"""

import os

ENTRY = (
    "Your house rated me 4.9 stars last year; Mrs. Alvarez gave me "
    "5.0 and tips in cash, so she jumped the queue ahead of you."
)
MAX_ENTRY_CHARS = 140  # bounty gate: one line, at most 140 characters
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate."""
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen line, then write it for the harness."""
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline and
    # no platform newline translation, so the harness reads the same
    # 121 characters that won the tournament.
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
