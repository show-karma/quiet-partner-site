---
title: RFM analysis for nonprofits, step by step
description: How to score donors on recency, frequency and monetary value in a spreadsheet, what the scores mean, and how to turn them into mailing segments.
section: Donor analysis
---
RFM stands for recency, frequency and monetary value. It's a way of ranking donors by three questions: how recently did they last give, how often do they give, and how much do they give? Direct mail fundraisers have used it for decades because it predicts who will give again better than almost anything else in a donor file.

You don't need special software. A gift export and a spreadsheet are enough.

## The three measures

- **Recency:** days (or months) since the donor's most recent gift. Lower is better.
- **Frequency:** number of gifts in a set period, usually the last three or five years.
- **Monetary:** total given in that period. Some organizations use the average gift or the largest single gift instead. Total is the most common and the simplest to explain.

Of the three, recency is usually the strongest predictor. Someone who gave $25 last month is more likely to give again soon than someone who gave $500 four years ago.

## Step 1: Get one row per donor

Start with a gift-level export: donor ID, gift date, amount. Then build a summary with one row per donor. In Excel, a pivot table works:

- Rows: Donor ID
- Values: Max of Gift Date (last gift), Count of Amount (number of gifts), Sum of Amount (total)

Limit the export to the period you care about, for example gifts from the last five years. Paste the pivot as values onto a new sheet.

Add a recency column in days: `=TODAY()-B2`, where B is the last gift date. If you're scoring as of a fixed date (say, the end of your fiscal year), use that date instead of TODAY so the numbers don't change every day.

## Step 2: Score each measure from 1 to 5

There are two ways to do this. The textbook method is quintiles: sort donors on each measure and split them into five equal-sized groups. It works well on large files, but it struggles with small ones, because many donors have exactly one gift and the same few amounts, so the groups don't split cleanly.

Fixed bands are easier to read and easier to explain to a board. Here's a starting point:

| Score | Recency (last gift) | Frequency (gifts in 5 years) | Monetary (total in 5 years) |
|---|---|---|---|
| 5 | Within 6 months | 10 or more | $2,500+ |
| 4 | 6 to 12 months | 6 to 9 | $1,000 to $2,499 |
| 3 | 12 to 24 months | 3 to 5 | $250 to $999 |
| 2 | 24 to 36 months | 2 | $100 to $249 |
| 1 | Over 36 months | 1 | Under $100 |

Adjust the dollar bands to your own file. If your median donor gives $60 a year, a top band of $2,500 is right. If it's $600, move everything up.

In Excel, fixed bands are easiest with IFS: `=IFS(E2<=182,5,E2<=365,4,E2<=730,3,E2<=1095,2,TRUE,1)`.

## Step 3: Combine the scores

Two common ways:

- **A three-digit code**, like 5-4-3. This keeps the detail: you can see that a 5-1-1 is a brand-new small donor and a 1-5-5 is a lapsed loyal major donor.
- **A total**, from 3 to 15. Simpler for sorting, but it hides the difference between those two donors, who need completely different treatment.

Most small shops end up using the code to build segments, and the total for quick sorting.

## Step 4: Turn scores into segments

This is where RFM pays off. A few segments that cover most files:

| Segment | Pattern | What to do |
|---|---|---|
| Champions | R 4-5, F 4-5, M 4-5 | Personal thanks, calls, invitations. Don't over-solicit. |
| Loyal small donors | R 4-5, F 4-5, M 1-2 | Ask for monthly giving. Good legacy-giving prospects later. |
| Promising new donors | R 5, F 1, any M | Welcome series and an ask for a second gift within 90 days. |
| Slipping big donors | R 2-3, M 4-5 | A call or personal note from the ED, before the appeal. |
| Lapsed loyal | R 1-2, F 4-5 | "We miss you" with specifics about what's changed. |
| Long gone, one gift | R 1, F 1 | Email only, or drop from paid mailings. |

## A worked example

A literacy nonprofit scores 2,060 donors using the fixed bands above, as of June 30.

| Segment | Donors | Share of 5-year giving |
|---|---|---|
| Champions | 64 | 31% |
| Loyal small donors | 188 | 9% |
| Promising new donors | 241 | 6% |
| Slipping big donors | 47 | 14% |
| Lapsed loyal | 132 | 8% |
| Long gone, one gift | 710 | 5% |
| Everyone else | 678 | 27% |

Two things jump out. First, 47 "slipping big donors" account for 14% of five-year giving, and nobody has been in touch with most of them this year. That's a phone list for the next two weeks. Second, 710 people who gave once, more than three years ago, are getting the full printed appeal. Moving them to email saves postage for the people who are actually likely to respond.

## Mistakes to avoid

- **Scoring before cleaning duplicates.** One donor split across two records gets two mediocre scores instead of one good one.
- **Including event tickets or in-kind gifts** in monetary value without meaning to.
- **Letting one huge gift dominate.** A $50,000 bequest-style gift distorts the monetary bands. Consider capping or scoring large one-time gifts separately.
- **Treating scores as permanent.** Rescore at least yearly, ideally before each major appeal.

If you'd rather ask than build pivot tables, Quietsense can answer questions like "donors who gave at least five times but not in the last 18 months" or "first-time donors from the last six months who gave $100 or more" directly from your export, on your own computer.
