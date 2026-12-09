from pathlib import Path

# Gate (RULES): /output/entry.txt, UTF-8, 1-140 chars, one line, not only whitespace.
LINE = "Sorry I'm late - my calendar stamped 9:41 as attended."


def write(out: Path) -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


def main() -> None:
    write(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
