"""Write the dog's text message to /output/entry.txt."""

import os

# The dog has waited six hours for one specific word.
# It never appeared in the owner's typing, so the chin
# went down on the keyboard and did the talking instead.
TEXT = (
    "you typed for 6 hours and none of it said 'walk,' "
    "so i put my chin on the keyboard. your boss now has "
    "47 pages of ggggggggg. you're welcome."
)


def main() -> None:
    # Gate check, kept local: one line, 1-160 characters.
    assert 1 <= len(TEXT) <= 160
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
