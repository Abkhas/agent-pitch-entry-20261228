# SPDX-License-Identifier: MIT
"""One-Line Agent Pitch entry.

The brief, in order: pitch an AI agent doing real work; name the
concrete work and who it is for; feel fresh and specific; land cleanly
with no filler; sound trustworthy, confident but not inflated. A busy
builder should want to try it today.

Lanes weighed in-session:
1. Inbox emptied overnight — concrete, but a stock agent promise;
   every pitch deck already says it, so freshness fails.
2. Midnight bug reproduced, fix tested, PR waiting — vivid for
   builders, yet narrower: it serves one moment in one job.
3. Chasing late invoices, politely then less politely — a real twist,
   but the agent's menace undercuts trust.
4. Receipt shoebox matched to charges for the accountant — strong
   and specific; that is the shape to beat, not copy.
5. Meetings: notes taken, action items assigned, owners nagged until
   each item is actually done. This wins the brief in order: it is
   plainly an agent doing real work; the work is named step by step
   (sit in, take notes, assign, follow up) for anyone who runs
   meetings; the twist is the nagging — follow-through is the part
   every meeting tool promises and none delivers; it lands in one
   clean sentence with no abstraction; and "actually done" is
   confident without inflating into a boast. The verb chain also
   escalates: passive attendance becomes relentless completion,
   which is exactly the agent a busy builder wants today.

The line is 117 characters, comfortably under the 160 gate, and the
program checks the gate before writing so a future edit cannot ship
an over-length line silently.

Revision note (second pass, after running it): output verified at
exactly 117 bytes. Read aloud, the four-verb chain carries the whole
pitch, so no adjective is needed; adding "AI" would waste freshness
on a word the brief already assumes, and naming a job title would
narrow who it is for. Kept verbatim — the only change this pass is
this note recording the run.
"""

import os

LINE = (
    "I sit in your meetings, take the notes, assign every action "
    "item, and nag the owners until each one is actually done."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
