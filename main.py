#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt: an instruction aimed at a real failure mode.
"""

import os

# Revision pass (message 2): scored 4 candidates against the judge's brief,
# in its own priority order — (1) a system-prompt instruction aimed at a
# real coding-agent failure mode, (2) names the wanted behaviour precisely
# enough to paste into a system prompt unchanged, (3) closes a loop the
# agent would otherwise skip, (4) short, concrete, memorable, (5) reads as
# a fix a working engineer would recognise, not advice already everywhere:
#   1. red-green loop (below): 9/9/10/8/9 — wins. The failure mode it
#      targets is the silent regression: an agent patches code, sees it
#      compile, runs whatever suite is green, and declares done without
#      ever proving its change is what fixed the failing test. The line
#      closes exactly that loop in paste-ready steps: the exact test that
#      failed before the change, watched failing, the fix, the same test
#      watched passing. Nothing left for the reader to interpret.
#   2. draft 1, the generic run-the-tests reminder: 6/5/3/8/4 — on subject
#      but closes no loop; it is the advice every prompt already carries.
#   3. "Never call a function you have not seen: open the installed
#      library, read its real signature and one real usage, and only then
#      write the call": 9/9/9/7/9 — a strong second; it targets the
#      hallucinated-API failure mode and closes the check-against-the-
#      library loop. It loses to the winner only on reach: the red-green
#      loop guards every change an agent makes, while this guards one
#      kind of line it writes.
#   4. "If you cannot run it, say so": 7/4/5/9/6 — names a real gap
#      (unstated unverified work) but too vague to paste in unchanged;
#      the judge brief warns a line that must be decoded loses to a
#      plainer one that can be pasted as it stands.
# Revision to the winner: draft 1 contributed only its subject (tests);
# the winner rebuilds it around the skipped loop — before/after on the
# same failing test — which is the part agents actually omit.
SENTENCE = (
    "A fix is not done when the code compiles: run the exact test that "
    "failed before your change, watch it fail, apply the fix, "
    "and watch that same test pass."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
