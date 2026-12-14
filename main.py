import os

# The alarm clock speaks for itself, and it keeps receipts.
LINE = (
    "I disabled the 6 a.m. alarm: your snoring finally unclogged "
    "the speaker grille. Consider us even."
)


def entry_line():
    """Return the alarm clock's side of the story."""
    return LINE


def main():
    """Write the alarm clock's excuse where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
