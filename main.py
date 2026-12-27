from pathlib import Path

ENTRY = "Sorry, pressure fine, steam ready, beans ground; they demanded hazard pay for Monday, so I'm paying one drip at a time."


def self_check(text):
    assert text == text.strip(), "entry must be stripped"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith("."), "entry must end with a period"
    assert len((text + "\n").encode("utf-8")) <= 160, "entry plus newline must fit 160"
    lowered = text.lower()
    for beat in ("pressure", "steam", "beans", "drip", "monday"):
        assert beat in lowered, f"missing beat: {beat}"
    text.encode("utf-8")


def main():
    self_check(ENTRY)
    payload = ENTRY + "\n"
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(payload, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
