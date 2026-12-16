#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send — make.fun entry.

Writes one reusable, copy-paste cold-email formula (subject variants,
personalized opener, one clear CTA, follow-up) to /output/entry.txt,
at most 1000 characters, for any product.

Three candidates were drafted and compared pairwise on relevance,
subject strength, opener personalization, CTA clarity, follow-up
usefulness, and portability to any product:

A. Problem-agitate-solve: lead with [pain], amplify its cost, pitch
   the fix. Clear CTA, but the opener works for anyone (weak
   personalization), subjects drift toward hype, and the follow-up
   can only repeat the pain. Beats C on product clarity; loses to B
   on relevance and trust.
B. Trigger-proof-soft-ask: open on a real [specific trigger], name
   the likely [pain], give one proof [metric], offer a small useful
   artifact before any meeting, and let "no" be easy. Subjects are
   short and specific without clickbait; the follow-up adds a tip
   and a graceful exit. Beats A on personalization and follow-up,
   beats C on concrete value. Picked.
C. Question-and-teardown only: ask one sharp question, offer a free
   teardown. Curious subjects and the lowest-friction CTA, but the
   product's value stays vague and portability suffers when there is
   nothing to tear down. Runner-up.
"""

ENTRY = """COLD EMAIL FORMULA — fill every [blank] with something real.

SUBJECT (pick one)
1. [Name], quick idea for [Company]
2. Saw [specific trigger] — one idea
3. [pain] at [Company]?
4. 15 min on [metric]?

EMAIL
Hi [Name] — saw [specific trigger: launch/hire/post] at [Company].
When that happens, [team] often hits [pain] around [situation].
We help [similar team] [outcome] by [how, in plain words] — e.g.
[proof: customer] moved [metric] [result] in [timeframe].
Want a 2-minute example mapped to [their situation], showing where
we'd start? No deck, just the notes.
CTA: Reply "send" and I'll share it. Prefer a call? [time option A]
or [time option B], 15 minutes. Reply "no" and I'll close the loop.
— [Your name], [role], [Product]

FOLLOW-UP (3-4 days later)
Hi [Name] — one useful bit either way: [mini-tip/resource/example]
for [pain]. If timing is off, reply "later" + a month and I'll pause;
"no" ends it. Still happy to send the example if helpful.
— [Your name]"""


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY) + 1
    for token in ("[Name]", "[specific trigger", "[pain]", "[metric]",
                  "[time option A]", "FOLLOW-UP", "SUBJECT", "CTA:"):
        assert token in ENTRY, token
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY) + 1} characters including final newline]")


if __name__ == "__main__":
    main()
