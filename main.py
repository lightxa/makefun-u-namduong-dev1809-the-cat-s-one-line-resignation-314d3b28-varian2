"""The Cat's One-Line Resignation Letter (variant 2).

Writes a single formal resignation line, at most 25 words, to
/output/entry.txt. Pure standard library, deterministic, no network.
"""

ENTRY = (
    "Please accept my resignation, effective immediately: management now "
    "closes the bathroom door, and I was not hired to be locked out of meetings."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> None:
    """Hold the line to the kit gate and the 25-word task limit."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 25 words")


def main() -> None:
    validate(ENTRY)
    payload = ENTRY + "\n"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(payload)
    except OSError:
        # Local runs may have no writable /output; the grader sandbox does.
        import os

        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(payload)


if __name__ == "__main__":
    main()
