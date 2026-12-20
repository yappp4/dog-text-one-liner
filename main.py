# SPDX-License-Identifier: MIT
"""Write one dog text message to the entry output file."""
import os
from pathlib import Path

TEXT = (
    "MOM. 3 squirrels in OUR yard at 6:12am. THREE. "
    "i alerted the whole street 19 times. bring the good leash, "
    "this is not a drill. i am already outside."
)


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
