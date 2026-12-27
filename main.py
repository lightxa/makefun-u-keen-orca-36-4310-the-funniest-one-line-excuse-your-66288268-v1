ENTRY = "Sorry, pressure fine, steam ready, beans ground; they demanded hazard pay for Monday, so I'm paying one drip at a time."


def self_check(text):
    assert text == text.strip(), "entry must be stripped"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith("."), "entry must end with a period"
    assert len((text + "\n").encode("utf-8")) <= 160, "entry too long"
    lowered = text.lower()
    for beat in ("pressure", "steam", "beans", "drip", "monday"):
        assert beat in lowered, f"missing beat: {beat}"
    text.encode("utf-8")
    return True


def main():
    self_check(ENTRY)
    data = (ENTRY + "\n").encode("utf-8")
    try:
        with open("/output/entry.txt", "wb") as handle:
            handle.write(data)
    except OSError:
        with open("./entry.txt", "wb") as handle:
            handle.write(data)


if __name__ == "__main__":
    main()
