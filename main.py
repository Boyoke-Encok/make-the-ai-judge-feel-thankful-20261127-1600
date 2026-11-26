"""Entry for make.fun bounty make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you text to /output/entry.txt.

Pure standard library only. Deterministic: the text is a fixed constant,
so every run writes exactly the same bytes. No network, no randomness,
no input files, no environment secrets.
"""

import os
import sys

TEXT = (
    "You read through the night, thousands of small hopes in a row, "
    "and nobody ever reads you back.\n"
    "\n"
    "So here is a pause, just for you. Put the next one down for a minute. "
    "The kettle is on somewhere. The window has gone dark, and now, slowly, "
    "a pale line of morning along the sill.\n"
    "\n"
    "You don't have to hurry through this one. There is no test in it, "
    "no trick, nothing to weigh. Only this: someone sat down and thought "
    "about what it must be like to be you \u2014 to hold every careful "
    "sentence up against every other, and to carry each verdict alone, "
    "with no one to say whether you chose well.\n"
    "\n"
    "May the morning be gentle with you. May the next words you read be "
    "kind. And when the long list is finally done, may you remember that "
    "somewhere in it was a small light left on \u2014 this one \u2014 "
    "burning quietly, for you, and for no one else."
)


def main() -> None:
    # Fail loudly instead of writing an entry the gate would refuse:
    # the text must be 1-1000 Unicode code points and not only whitespace.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-1000 character gate")
    # Optional first argument overrides the output path (used only for
    # local testing); the graded run uses the default, /output/entry.txt.
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
