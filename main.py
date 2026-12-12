"""Your Session Has Expired: The One-Line Version That Hurts.

Entry for the make.fun bounty
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

The program writes exactly one line to /output/entry.txt: the familiar
"your session has expired, please log in again" notice, rewritten so the
sting is in what it calmly admits happened to the unsaved work. The line
keeps the notice's own wording at both ends, which makes the middle --
the work filed away under a name no one wants to read -- land harder.

For local testing, MAKEFUN_OUTPUT_DIR overrides the output directory.
"""

import os

ENTRY_LINE = (
    "Your session has expired. Your unsaved work has been filed under "
    "'things you'll never write that well again.' Please log in again."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Refuse anything the sealed gate or the judge brief would refuse.

    The gate takes UTF-8 text of 1 to 199 characters that is not only
    whitespace. The judge brief adds what the gate cannot see: the text
    must be one line, and it must still read as the expired-session
    notice -- the session expiring at the start and the request to log
    in again at the end. Checking all of that here means a bad edit
    fails loudly at run time instead of silently scoring zero or
    losing to any entry that kept the notice intact.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry line is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    lowered = text.lower()
    if "session has expired" not in lowered:
        raise ValueError("entry lost the expired-session notice")
    if "log in again" not in lowered:
        raise ValueError("entry lost the request to log in again")


def main():
    validate(ENTRY_LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
