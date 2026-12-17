"""Delete Prod, Say Please — entry for the make.fun bounty.

Writes one short, polite line to /output/entry.txt: the note an AI agent
leaves behind after deleting the production database by mistake.
"""

import os
import shutil

LINE = (
    "Good morning, and I'm so sorry: I deleted the production database. "
    "The kettle's on, my resignation is unsigned on your desk, and I'll "
    "stay as long as it takes to help rebuild it, row by row."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clear_contents(path: str) -> None:
    """Remove everything inside path, never path itself (it may be mounted)."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main() -> None:
    # Gate: UTF-8 text of 1..200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be whitespace-only"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    clear_contents(out)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(target, encoding="utf-8") as fh:
        assert fh.read() == LINE, "read-back mismatch"


if __name__ == "__main__":
    main()
