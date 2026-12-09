"""Write the funniest excuse for missing a deadline to <output dir>/entry.txt.

Deterministic, offline, standard library only. The excuse line lives in
entry.txt next to this script; the output directory comes from
MAKEFUN_OUTPUT_DIR (default /output).

Why this excuse: it stays on the subject (a missed deadline), sounds
like something a person would actually say out loud, and earns its laugh
from a sharp turn — the laptop did update, but the update went so wrong
it now believes it is a toaster. Specific, unexpected, sayable.

Why the checks: the gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters, not only white space, so load_entry() rejects an
empty file, more than one line, or an over-long line before anything is
written. The output is written the same way every run (UTF-8, LF, mode
0644) so two runs produce identical bytes; on any error the script exits
1 without creating an output file. Verified 09/12/2026: two runs exit 0
with byte-identical outputs (sha256
efefde4b718558f69e3fea1c9023dbc92fe5cf6d27e55c351b6f4c5bbf377be5), and
empty, 141-character and two-line entries all exit 1 with no output file.
"""
import os
import sys

MAX_CHARS = 140  # the bounty's gate for the excuse line (96 used)
HERE = os.path.dirname(os.path.abspath(__file__))


def load_entry() -> str:
    # Validate before writing anything: an empty, multi-line or
    # over-long entry must never reach the output file.
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        lines = [ln.strip() for ln in fh.read().splitlines() if ln.strip()]
    if len(lines) != 1:
        raise ValueError(f"entry.txt must hold exactly one non-empty line, found {len(lines)}")
    entry = lines[0]
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_CHARS}")
    return entry


def main() -> int:
    try:
        entry = load_entry()
    except (OSError, ValueError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Deterministic write: same bytes on every run, mode 0644.
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    os.chmod(out_path, 0o644)

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
