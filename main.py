"""Write the one-line Yelp review to the entry output file.

The destination comes from the ENTRY_OUTPUT environment variable and
falls back to /output/entry.txt when it is not set. The review itself
must stay a single line no longer than 199 characters.
"""

import os

# The winning review text. Keep it verbatim.
REVIEW = (
    "Two stars. Regular since 2019; he still doesn't know I can block. "
    "Six years of face-tanking. Loyalty program is a concussion."
)

MAX_LENGTH = 199


def check_review(text):
    """Reject anything that is not exactly one short, clean line.

    Beyond length and line breaks, guard against leading or trailing
    whitespace so the emitted line never carries stray padding that a
    strict checker might count against the character budget.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("review must not contain line breaks")
    if text != text.strip():
        raise ValueError("review must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("review length must be between 1 and 199 characters")


def main():
    check_review(REVIEW)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW)
        fh.write("\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
