"""Entry program for the make.fun bounty "One-Star Review, Written by the Cat".

Writes the cat's one-star review line to /output/entry.txt and verifies
the written bytes match the line exactly.
"""

LINE = (
    "One star. He works from home now and keeps moving me off the warm "
    "laptop to take calls. The audacity. Would not purr again."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_WORDS = 30


def main() -> None:
    words = LINE.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"Line has {len(words)} words, over the {MAX_WORDS}-word limit."
        )

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Byte-for-byte verification read-back.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("Verification failed: /output/entry.txt does not match LINE.")


if __name__ == "__main__":
    main()
