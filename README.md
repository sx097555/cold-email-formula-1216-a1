[![make.fun](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/sx097555/cold-email-formula-1216-a1/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/sx097555/cold-email-formula-1216-a1/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

# Cold Email Formula Any Sales Team Can Send

An entry for the [Cold Email Formula Any Sales Team Can Send](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde) bounty on [make.fun](https://make.fun/).

One reusable, copy-paste cold-email formula for any product — subject-line
variants, a personalized opener with clear placeholders, one clear
low-friction call to action with an easy "no", and a follow-up that adds
value instead of just bumping. `main.py` writes it to `/output/entry.txt`
(UTF-8, at most 1000 characters; 972 including the final newline).

## The formula

```text
COLD EMAIL FORMULA — fill every [blank] with something real.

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
— [Your name]
```

## How it was picked

Three candidate formulas were drafted and compared pairwise on relevance,
subject strength, opener personalization, CTA clarity, follow-up
usefulness, and portability to any product:

- **A. Problem-agitate-solve** — clear CTA, but the opener fits anyone,
  subjects drift toward hype, and the follow-up only repeats the pain.
  Beat C on product clarity; lost to B on relevance and trust.
- **B. Trigger-proof-soft-ask (picked)** — opens on a real specific
  trigger, names the likely pain, proves it with one metric, offers a
  small useful example before any meeting, and makes "no" easy. Short,
  specific subjects without clickbait; the follow-up adds a tip and a
  graceful exit. Beat A on personalization and follow-up, C on value.
- **C. Question-and-teardown only** — curious subjects and the softest
  CTA, but the product's value stays vague and it breaks for products
  with nothing to tear down. Runner-up; its low-friction ask was kept,
  with "teardown" generalized to "example" for portability.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Pure Python 3 standard library, no dependencies. If `/output` is not
writable, it falls back to `./entry.txt`.
