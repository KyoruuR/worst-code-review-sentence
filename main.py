"""Entry for make.fun's "The Worst Sentence in a Code Review" bounty.

Writes the single worst code-review sentence to /output/entry.txt.
Deterministic, standard library only, no network, no input.

Draft candidates considered in-session (judge weighs: is it really a
code-review sentence, is it funny from recognition, is it specific
about a diff / pull request / naming / tests, does it sound like a
real person in one breath, and is the angle fresh -- not the stock
"works on my machine" / "tests are someone else's problem" lines):

1. "Nit: split this 900-line PR into the nine PRs I rejected for being too small."
2. "LGTM in principle, so I left 63 blocking comments on naming alone."
3. "Non-blocking: rewrite this whole pull request using the naming I
   approved on Monday and made you revert on Tuesday."  <- sharpest:
   the polite "non-blocking" label, a whole-PR rewrite, and a reviewer
   who contradicts their own approval within 48 hours.
"""

import os

LINE = "Non-blocking: could you rewrite this whole pull request using the naming I approved on Monday and made you revert on Tuesday?"


def main() -> None:
    # The gate accepts 1 to 280 characters of UTF-8 text, not only
    # whitespace, and the line must be a single sentence: guard both
    # here so a bad edit fails loudly instead of scoring invalid.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE and LINE.endswith("?")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
