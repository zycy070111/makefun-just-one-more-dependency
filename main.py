#!/usr/bin/env python3
"""Plead, in a single line, for permission to add one more dependency.

The joke is the gap between the pitch ("one tiny helper") and the
receipts: hundreds of transitive packages and a lockfile diff measured
in thousands of lines.  Keeping both numbers in the sentence is what
makes the plea land, so the self-check below guards them explicitly.
"""

import os
from pathlib import Path

# The pitch is assembled from its beats so each comic turn stays readable:
# the reassurance, the entourage, and the quietly enormous diff.
PLEA_BEATS = (
    "Trust me, it's one tiny helper — ",
    "the other 412 packages are just its emotional-support ",
    "transitive dependencies, and the lockfile diff is only 9,000 lines.",
)
PLEA = "".join(PLEA_BEATS)

# Competition ceiling for this entry: one line, at most 280 characters.
PLEA_LIMIT = 280


def check_plea(candidate: str) -> None:
    """Reject any draft that would break the one-line promise."""
    if not candidate:
        raise AssertionError("the plea must not be empty")
    if "\n" in candidate or "\r" in candidate:
        raise AssertionError("the plea must fit on exactly one line")
    if candidate != candidate.strip():
        raise AssertionError("no leading or trailing whitespace allowed")
    if "  " in candidate:
        raise AssertionError("double spaces would look like a paste error")
    if len(candidate) > PLEA_LIMIT:
        raise AssertionError(
            f"plea is {len(candidate)} chars, over the {PLEA_LIMIT} cap"
        )
    # The minimising pitch and the bloated reality both have to survive.
    for required in ("tiny helper", "transitive", "lockfile"):
        assert required in candidate, f"missing the {required!r} beat"
    # Bloat, quantified: dropping either figure deflates the punchline.
    assert "412" in candidate, "the package count must stay specific"
    assert "9,000" in candidate, "the diff size must stay specific"
    assert candidate.endswith("."), "the plea should end like a sentence"
    # "Emotional-support" is the euphemism doing the heavy lifting.
    assert "emotional-support" in candidate, "keep the euphemism intact"


def emit_plea() -> None:
    """Validate the plea, write it out, and echo it with its length."""
    check_plea(PLEA)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    plea_file = destination / "entry.txt"
    plea_file.write_text(PLEA + "\n", encoding="utf-8")
    print(f"{len(PLEA)}/{PLEA_LIMIT} chars: {PLEA}")


if __name__ == "__main__":
    emit_plea()
