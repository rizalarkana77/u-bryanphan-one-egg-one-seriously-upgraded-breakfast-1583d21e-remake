"""One egg, one seriously upgraded breakfast (remake entry).

The upgrade this time is technique, not a sauce: the egg fries
directly on a lacy parmesan crisp, so the cheese becomes a
shattering, salty crust under a still-molten yolk. Two
ingredients, one pan, no garnish pile-up.

Before writing, the entrypoint re-checks every rule in the
brief -- one plain-text line, at most 180 characters, no URLs,
no hashtags, exactly one egg and one named upgrade -- so a
careless edit to the pitch fails loudly instead of shipping a
line the gate would reject. The write itself is atomic
(temp file + rename, widened to 0644) so the grader never
reads a half-written or unreadable entry.txt.
"""

import os
import re
import sys
import tempfile

LIMIT = 180
UPGRADE = "parmesan crisp"

LINE = (
    "Fry one egg on a lacy parmesan crisp until the cheese "
    "shatters and the yolk stays molten: salty crunch, runny "
    "gold -- two ingredients, pure breakfast theatre."
)

URL_RE = re.compile(r"(https?://|www\.)", re.IGNORECASE)
HASHTAG_RE = re.compile(r"#\w")


def validate(text):
    """Return text unchanged, or raise ValueError naming the rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if text != text.strip():
        raise ValueError("no leading or trailing whitespace")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if URL_RE.search(text):
        raise ValueError("plain text only: no URLs")
    if HASHTAG_RE.search(text):
        raise ValueError("plain text only: no hashtags")
    if text.lower().count("one egg") != 1:
        raise ValueError("exactly one egg, named once")
    if text.lower().count(UPGRADE) != 1:
        raise ValueError(f"exactly one upgrade mention: {UPGRADE!r}")
    return text


def write_atomically(folder, filename, content):
    """Write via a same-folder temp file, then rename over target."""
    fd, tmp_path = tempfile.mkstemp(dir=folder, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(content)
        # mkstemp creates 0600; the grader reads as another user.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(folder, filename))
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    write_atomically(folder, "entry.txt", line + "\n")
    print(f"wrote {len(line)} chars to {os.path.join(folder, 'entry.txt')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
