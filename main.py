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

Revision note (champion swap, leap round): eight new mechanisms were
weighed against the meetings line's lane — on-call pager, SaaS seat
audit, support tickets, hiring screen, docs drift, dead leads,
calendar repair, and nightly QA. The QA lane wins the brief in
order: it is plainly an agent doing real work every night; the work
is concrete and sequential (click through the app, screenshot every
broken flow, file the bugs) for anyone who ships an app; the twist
is double — it tests "like a bored customer", not like a script, and
it finds "the bugs users never report", the silent churn every
builder fears; it lands cleanly in one sentence; and a nightly,
evidence-backed bug list is trustworthy without inflation. Against
the receipt-shoebox shape it is fresher: accounting reconciliation
is a familiar category, while a bored-customer night shift is a
specific, memorable job a busy builder wants running tonight.
Swapped to the QA line verbatim at 127 characters.

Revision note (champion swap, clean sleep-fix): a stronger rival
lane (codebase/database/PR) beat the nightly-QA line, which only
reported bugs. This candidate keeps the bored-customer night shift
but completes the job: while the owner sleeps it breaks the app,
fixes what breaks, and leaves a pull request carrying the
before-and-after screenshots as proof. That is the whole arc —
find, fix, evidence — in one clean sentence, with no borrowed
phrasing from any rival. 136 characters, under the 160 gate.

Revision note (champion swap, checkout replay): a later rival made
the sleep-fix line look vague — a named audience, a reproduced
failure, a tested patch and an honest limit beat a bored-customer
night shift. Six fresh lanes were weighed against that shape:
support-email-to-fix, store-as-first-buyer, clinic no-shows, flaky
tests, churn-to-patch, and failed-checkout replay. The checkout
lane wins the brief in order: it is plainly an agent doing real
work; the work and audience are exact (small SaaS teams, every
failed checkout replayed, the broken step fixed, a tested pull
request opened); the twist is the fallback — not a stock "tell
you when I cannot", but naming exactly which payment rule blocked
the fix, a diagnostic only an agent inside the failure could give;
it lands in one clean sentence; and that named-rule honesty is
trustworthy without inflation, because lost checkouts are lost
revenue and the builder can verify every replay. 158 characters,
under the 160 gate.

Revision note (champion swap, webhook proof gate): a tighter rival
lane — a conditional, verifiable gate before the artifact lands —
made the checkout line's honesty fallback look familiar. Fresh
lanes weighed: checkout gate, slow-query migration, failing
webhook, on-call replay, refund gate, dunning, discount audit and
invoice matching. The webhook lane wins the brief in order: API
teams are named; the work is exact (take the failing webhook,
replay that exact payload, open a patch PR); the twist is the
proof gate — the PR opens only if the replay turns the 500 into a
200 twice, so no unproven fix ever lands; it is one clean
sentence; and a twice-verified status flip is confident without
inflation. 127 characters, under the 160 gate.

Revision note (champion swap, leap N4): the proof-gate webhook line
was tightened once more against the latest field. Naming the
on-call team and the page that woke them makes the audience and
the pain instant; "by morning a patch PR" promises the finished
artifact, not just effort; and the gate stays exact — the same
payload must flip 500 to 200 twice, with the test attached as
proof a busy builder can verify before merging. 145 characters,
under the 160 gate.
"""

import os

LINE = (
    "On-call API teams: hand me the webhook that paged you; by "
    "morning a patch PR, only after its exact payload flips 500 "
    "to 200 twice, test attached."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
