"""Write the mosquito's single 3 a.m. line to the entry file."""

import os

LINE = (
    "At 3 a.m. I'm your ex with wings: past the fan, "
    "off the laundry chair, biting your left ankle."
)


def check_line(line: str) -> None:
    assert 1 <= len(line) <= 100, len(line)
    assert "\n" not in line
    assert "3 a.m." in line
    assert "laundry chair" in line
    assert "left ankle" in line


def main() -> None:
    check_line(LINE)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
