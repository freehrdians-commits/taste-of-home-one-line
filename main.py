#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — one home recipe line entry."""

import os

LINE = (
    "Mom's ayam goreng lengkuas, crackling from the wok: fry grated "
    "galangal in the chicken's spiced oil till it's crunchy golden "
    "sand — we fight over the kremes; the chicken's just the delivery "
    "vehicle."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line, not only space.
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
