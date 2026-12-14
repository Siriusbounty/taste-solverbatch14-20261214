"""Write the one-line Taste of Home entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Mie Goreng Jawa: let kecap manis caramelize in a smoking iron wok "
    "before the noodles go in, so every strand turns glossy, smoky, and "
    "sticky-sweet like a midnight street stall."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
