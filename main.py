"""The One-Sentence Debugging Rule.

Drafted candidates, scored on naming a real trap, handing over a
move usable the same day, and staying recallable mid-debug:

1. Never fix a bug you cannot summon on command (winner)
2. Assert the side effect, not the status code
3. Diff the environments before the code
4. Write the failing test that names the bug first
5. Revert any fix you cannot explain
"""

import os
from pathlib import Path

RULE = (
    "Never fix a bug you can't summon on command: reproduce it, shrink "
    "it until removing one line kills it, then fix only that line and "
    "prove the repro dies."
)

# The gate allows 1..200 characters in a single sentence.
MAX_CHARS = 200


def resolve_output() -> Path:
    """Pick the output folder the harness advertised, else /output."""
    advertised = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(advertised) if advertised else Path("/output")


def main() -> None:
    assert 1 <= len(RULE) <= MAX_CHARS, f"rule length {len(RULE)} outside gate"
    assert RULE.count(".") == 1, "the rule must stay a single sentence"
    destination = resolve_output()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
