#!/usr/bin/env python3
"""One-Line Memecoin Pitch — writes the entry to MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
import stat

ENTRY = (
    "LEFTSOCK ($SOCK) loses its pair in every wallet, so supply halves weekly "
    "— hold the last unmatched sock and you own a fortune that smells like warm laundry."
)


def gate(text: str) -> None:
    assert isinstance(text, str)
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")


def main() -> None:
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    gate(back)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"unexpected mode {oct(mode)}"
    print(f"wrote {path}: {len(back)} chars, {len(back.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
