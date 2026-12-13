"""Emit the game character's one-line Yelp review of their player.

The review goes to the path in ENTRY_OUTPUT (default /output/entry.txt),
as a single line of at most 199 characters.
"""
import os

REVIEW = (
    "Two stars. Regular since 2019; he still doesn't know I can block. "
    "Six years of face-tanking. Loyalty program is a concussion."
)


def main():
    if not 1 <= len(REVIEW) <= 199 or "\n" in REVIEW:
        raise ValueError("review must be one line of 1..199 characters")
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
