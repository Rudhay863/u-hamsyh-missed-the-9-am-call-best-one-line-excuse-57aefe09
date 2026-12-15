"""Write a one-line excuse for missing the 9 AM call to /output/entry.txt."""

import os

EXCUSE = "Sorry — I gave my update to yesterday's 9 AM link. The empty room loved it."


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
