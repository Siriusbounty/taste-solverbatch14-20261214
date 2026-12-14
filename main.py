#!/usr/bin/env python3
"""Taste of Home: one line, one trick. Writes /output/entry.txt."""

import os

ENTRY = (
    "Mie goreng Jawa: bakar kecap manis di wajan besi panas sampai "
    "berbuih karamel sebelum mie masuk—wangi gosong-manisnya manggil "
    "pulang; perut jawab duluan, kaki belakangan."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
