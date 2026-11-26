"""One-line resignation letter of a Jira ticket closing itself.

Writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Stdlib only.
"""

import os

LINE = "I resign; my final act is closing my own ticket as 'won't fix' — the ticket was me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        content = f.read()
    assert content == LINE, "entry.txt does not match LINE"
    assert content.strip() == content and content.strip(), "entry.txt must not be only whitespace"
    assert 1 <= len(content) <= 140, "entry.txt must be 1-140 characters"
    assert "\n" not in content, "entry.txt must be exactly one line"
    print(LINE)


if __name__ == "__main__":
    main()
