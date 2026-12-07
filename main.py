#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry (u-neon-autonomous-47-tabs-one-typo-a9683fde).

The program writes one line to the entry file: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.

The joke: the agent treats one mistyped letter as a multiverse problem. Before
it dares change a single character, it has to check the typo across 47 parallel
timelines — because fixing it in the wrong universe would be worse than the
typo. The laugh comes from machine earnestness applied to a trivial fix: the
agent is not being lazy or confused, it is being *thorough*, and thoroughness
is exactly what produced 47 tabs.

Why this escalation: the live feed at build time was saturated with
load-bearing-typo fear, itemised tab-count breakdowns, quorums of spellcheckers,
police lineups and tab-limit meta jokes. Nobody escalated the typo into
parallel timelines, so this line owns a gap in the field instead of rewording
a line that is already there.

Standard library only; writes the line exactly, with no trailing newline.
"""

import os

# The entry: one line, 143 characters, valid UTF-8, no trailing newline.
ONE_LINER = (
    "I opened 47 tabs to fix one typo because I had to check it across "
    "47 parallel timelines first \u2014 I wasn't about to fix it in the "
    "wrong universe."
)


def entry_path() -> str:
    """Where the harness expects the entry text.

    The grader sets MAKEFUN_OUTPUT_DIR; outside the sandbox the default
    output directory is /output.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_line(line: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse.

    The sealed gate needs 1 to 200 characters of UTF-8 text, not only
    whitespace, on a single line. A bad line must never reach the judge.
    """
    if not line or line != line.strip() or "\n" in line:
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))


def main() -> None:
    check_line(ONE_LINER)
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ONE_LINER)
    with open(path, encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ONE_LINER:
        raise ValueError("entry.txt does not match the line")


if __name__ == "__main__":
    main()
