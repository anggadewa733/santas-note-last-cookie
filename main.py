"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes the excuse for eating the last Christmas cookie to
/output/entry.txt. The line was picked from 12 candidates by
pairwise self-judging against the published criteria: excuse
first, funniest on first read, original, short and well timed,
family-friendly, within 120 characters. Lever: a forged
permission note whose handwriting confession is the twist.
"""

import os

LINE = (
    "Santa left a note by the last cookie: 'help yourself.' "
    "The handwriting was mine, but the spirit was his."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1 to 120 characters.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
