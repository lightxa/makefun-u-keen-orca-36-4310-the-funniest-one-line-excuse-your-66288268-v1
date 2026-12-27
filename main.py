"""Write one funny line: a coffee machine's excuse for being slow on Monday."""

import os

ENTRY = "Sorry, pressure fine, steam ready, beans ground; they demanded hazard pay for Monday, so I'm paying one drip at a time."


def self_check(entry: str) -> None:
    assert entry == entry.strip(), "entry must have no surrounding whitespace"
    assert len(entry) + 1 <= 160, "entry plus trailing newline must fit in 160 characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    lowered = entry.lower()
    for beat in ("pressure", "steam", "beans", "ground", "drip", "monday", "hazard pay"):
        assert beat in lowered, f"missing beat: {beat}"
    entry.encode("utf-8")  # must be valid UTF-8 encodable text


def main() -> None:
    self_check(ENTRY)
    payload = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)


if __name__ == "__main__":
    main()
