"""Write the pillow's alibi: one funny line, spoken by the pillow itself."""

import os

LINE = (
    "I'm not why you're late: you used me to muffle the alarm "
    "like a silencer, then acted shocked when the hit worked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
