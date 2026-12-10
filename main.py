"""Entry for make.fun's 'One Line, One Whole Story'.

The grader runs this file with python3; it writes exactly one line to
/output/entry.txt and stops. Nothing else is read, downloaded or generated.
"""

import os
import pathlib

STORY_PARTS = (
    "I sold his workshop on a Tuesday,",
    "and that night the buyer texted asking why every drawer was labelled with my name",
    "and still full of things he was saving for me.",
)
STORY = " ".join(STORY_PARTS)

OUTPUT_DIR = pathlib.Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))


def write_story(output_dir: pathlib.Path, line: str) -> pathlib.Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    write_story(OUTPUT_DIR, STORY)


if __name__ == "__main__":
    main()
