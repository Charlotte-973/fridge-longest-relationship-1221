import os

TEXT = "Swipe right: he buys kale just to watch it die, owns three mustards and no actual food, and visits me naked at 3am for pickles — I'm his fridge, and I'm still his longest relationship."


def checked_line():
    line = TEXT.strip()
    assert 1 <= len(line) <= 200, "profile must fit the gate"
    assert "\n" not in line, "profile must stay one line"
    return line


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(checked_line() + "\n")


if __name__ == "__main__":
    main()
