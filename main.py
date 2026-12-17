"""Write the late-to-work excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Sorry - I was on time until my reflection asked if this was really "
    "the outfit, and honestly, it had a point."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
