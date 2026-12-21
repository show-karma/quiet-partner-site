---
title: How to segment donors for an appeal
description: A one-table donor segmentation cheat sheet for a small nonprofit's mail or email appeal, the spreadsheet steps to build each segment, and what to say differently to each group.
section: Donor analysis
---
Sending the same letter to everyone is the simplest approach, and for a very small list it's fine. Once you have more than a few hundred donors, a few segments with slightly different messages usually raise more money, because the letter can speak to where each person actually is with you.

Segmentation doesn't need to be elaborate. Four to six segments, each with a different opening paragraph and ask amount, captures most of the benefit.

## A starting set of segments

| Segment | Who | What changes in the letter |
|---|---|---|
| Major and mid-level donors | Gave $1,000+ (or your threshold) in the last 12 months | Often removed from the mass appeal and contacted personally; if mailed, a personal note on the letter |
| Loyal donors | Gave in each of the last three years | Acknowledge their loyalty; ask at or slightly above last gift |
| Current donors | Gave in the last 12 months, not in the above groups | Thank them for this year's gift; ask for a year-end gift |
| LYBUNT | Gave last year, not yet this year | Remind them of last year's gift and what it did |
| Lapsed | Last gave 2 to 4 years ago | Acknowledge the time; show what's new |
| Non-donors | Event attendees, volunteers, newsletter subscribers who've never given | Introduce the ask gently; a first-gift amount |

A donor belongs to only one segment. Apply them in the order above, so someone who is both a major donor and loyal ends up in the major donor group.

## Building segments in a spreadsheet

Start with a gift export and a donor export. Make a pivot with one row per donor and a column for each of the last five years' totals. Then add helper columns:

- **Last 12 months total:** `=SUMIFS(Gifts!C:C,Gifts!A:A,A2,Gifts!B:B,">="&EDATE(TODAY(),-12))`
- **Years given in last 3:** `=COUNTIF(E2:G2,">0")` where E to G are the last three years
- **Last gift date:** `=MAXIFS(Gifts!B:B,Gifts!A:A,A2)`

Then one segment column with nested IFs, in priority order:

`=IFS(H2>=1000,"Major", I2=3,"Loyal", H2>0,"Current", G2>0,"LYBUNT", J2>=EDATE(TODAY(),-48),"Lapsed", TRUE,"Exclude")`

Here H is the last-12-months total, I is years given in the last three, G is last year's total and J is the last gift date. Check a sample of each segment by hand before trusting it.

Add non-donors (event attendees, volunteers) from their own lists, after removing anyone who's already a donor.

## Ask amounts by segment

A common approach is to base the ask on the donor's last gift or highest recent gift:

- **Loyal and current donors:** last gift, then one or two higher amounts. If they gave $100, ask for $100, $150 or $250.
- **LYBUNT:** last year's gift amount. Asking for more from someone who hasn't given yet this year usually works against you.
- **Lapsed:** their last gift or a little lower.
- **Non-donors:** a modest, concrete amount tied to something specific.

Round to familiar numbers and cap the top of the range. Our [data hygiene checklist](/guides/data-hygiene-before-a-mailing.html) covers common ask-string mistakes.

## What to change in the letter

Most of the letter stays the same. Change:

- **The opening paragraph,** which speaks to the segment.
- **The ask amounts** on the reply form.
- **The P.S.,** which can reference their history.

Examples of segment openings:

> **Loyal:** "You've stood with the shelter every year since 2021. I want to tell you what that's made possible."

> **LYBUNT:** "Last year, your gift helped us keep the doors open through the coldest weeks of January. This winter, we need you again."

> **Lapsed:** "It's been a little while since we've heard from you, and a lot has changed at the shelter. I'd love to tell you about it."

## Test something

If your list is large enough (a few thousand), test one thing per appeal: two versions of the opening, two ask amounts, with and without a P.S. Split a segment randomly in half and compare response rates. Small organizations rarely have enough volume for statistically solid tests, but large differences will still show up.

## Measure by segment afterward

When gifts come in, code each one to the appeal and look at results by segment:

| Segment | Mailed | Gifts | Response rate | Average gift | Raised |
|---|---|---|---|---|---|
| Loyal | 410 | 148 | 36% | $142 | $21,016 |
| Current | 860 | 129 | 15% | $98 | $12,642 |
| LYBUNT | 620 | 74 | 12% | $88 | $6,512 |
| Lapsed | 1,150 | 46 | 4% | $64 | $2,944 |
| Non-donors | 900 | 18 | 2% | $55 | $990 |

At about $1.10 per letter, the non-donor segment cost $990 to mail and raised $990. Worth it if those 18 new donors stay; not worth it if they don't. Next year, maybe move non-donors to email.

## Doing it faster

Once the helper columns are built, you can reuse the spreadsheet each appeal. Or ask in plain English: Quietsense can answer questions like "donors who gave in each of the last three years" or "who gave last year but not this year, with their last gift amount" from your exports, on your own computer.
