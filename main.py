"""Write one word describing my boss to /output/entry.txt."""

import os

WORD = "Overhead"
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(word: str = WORD, output_dir: str = OUTPUT_DIR) -> str:
    """Write the single word to entry.txt and return the path written."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
