import os
from pathlib import Path

TEXT = (
    "One skillet trick: toast the dry noodle brick 30 seconds a side "
    "until amber, then simmer it—roasted-wheat aroma, springy strands, "
    "and a glossy broth suddenly nutty, not instant."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
