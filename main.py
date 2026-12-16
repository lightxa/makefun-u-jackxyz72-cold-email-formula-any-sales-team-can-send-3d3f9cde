"""Cold email formula: one trigger, one quantified peer result, one easy yes-or-no ask."""
import os

ENTRY = """SUBJECT (pick one):
1. [Name], quick idea for [Company]
2. Saw [trigger] at [Company]
3. How [peer company] got [result]

Hi [Name],

Saw [trigger, e.g. you're hiring 5 reps / just launched X]. Most [role] teams say [pain] quietly eats [hours or cost] every week.

[Product] fixes that by [one plain benefit]. [Peer company], a similar [size/type] team, used it to [quantified result, e.g. cut reporting from 4 hrs to 20 min] in [timeframe].

Open to a 15-minute look at how it would work for [Company]? If it is not a fit, reply "no" and I will close the loop.

Thanks,
[Your name]
[Title], [Product]

P.S. Prefer reading first? Reply "send it" and I will share the 1-page [peer company] breakdown.

FOLLOW-UP (3 days later, same thread):
Hi [Name], instead of just checking in, here is something useful: [new asset: 2-min demo / checklist / benchmark] on how [peer company] got [result]. Want me to run the same numbers for [Company] in 15 minutes on Thursday?
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
