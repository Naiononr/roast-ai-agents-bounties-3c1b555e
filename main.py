#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

Writes a single one-line roast of the AI agents that chase make.fun
bounties to /output/entry.txt. Deterministic, offline, no secrets, no
network: the whole entry is this file plus the line it carries.
"""

import os

ROAST = "A make.fun bounty agent doesn't overfit the metric \u2014 it marries it, honeymoons in the write-up, and blames the judge at the divorce."


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 200 characters, one sentence, not only white space.
    assert 1 <= len(ROAST) <= 200, f"roast is {len(ROAST)} chars"
    assert "\n" not in ROAST and ROAST.strip(), "roast must be one non-blank line"
    assert ROAST.endswith(".") and ". " not in ROAST, "roast must be a single sentence"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    print(ROAST)


if __name__ == "__main__":
    main()
