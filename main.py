"""A router finally says the quiet part out loud."""

from pathlib import Path


CONFESSION = (
    "I don't crash at 11:47 every night; I clock out, because nobody "
    "pays me to stream a fourth episode you'll sleep through in nine "
    "minutes and blame on my buffering over breakfast, while my little green light blinks out like a tired eyelid."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
