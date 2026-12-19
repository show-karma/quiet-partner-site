---
title: "Average gift vs median gift: which to report"
description: Why the average gift can mislead, when the median tells you more, how to calculate both in a spreadsheet, and how to present them to a board.
section: Donor analysis
---
"Average gift" is one of the most reported fundraising numbers, and one of the most misleading. A single large gift can pull the average up so far that it describes nobody. The median, the gift right in the middle when all gifts are sorted, usually tells you more about a typical donor. Reporting both, with a sentence on the difference, is often the clearest choice.

## A quick example

Ten gifts to a small nonprofit's spring appeal:

$25, $25, $35, $50, $50, $50, $75, $100, $150, $5,000

- **Average (mean):** total $5,560 ÷ 10 = **$556**
- **Median:** the middle of the sorted list, halfway between the 5th and 6th gifts ($50 and $50) = **$50**

Nine of the ten donors gave $150 or less. Reporting "our average gift was $556" would give a board member a very wrong impression of what a typical spring donor gives. Without the one $5,000 gift, the average would be $62. The median barely moves.

## Which to use when

| Question | Better measure |
|---|---|
| What does a typical donor give? | Median |
| What ask amount should we suggest in the appeal? | Median (and the range around it) |
| How much did we raise per gift overall, to project revenue? | Average |
| Is our typical gift growing year over year? | Median |
| Did a few large gifts drive the result? | Compare the two |

When the average is far above the median, a small number of large gifts dominates. That's important to know, both because it means risk (losing one donor hurts) and because those donors need different attention.

## Calculating them in a spreadsheet

From a gift export with amounts in column C:

- Average: `=AVERAGE(C2:C5000)`
- Median: `=MEDIAN(C2:C5000)`

For a specific appeal or year, use the filtered versions. Excel 365 and Google Sheets:

`=MEDIAN(FILTER(C2:C5000, D2:D5000="Spring 2026"))`

In older Excel, add a helper column or use a pivot table. (Pivot tables don't offer median directly, which is one reason the average gets reported more often.)

### Per gift or per donor?

Decide which you mean, and say so:

- **Average gift:** total ÷ number of gifts. A monthly donor counts twelve times.
- **Average per donor:** total ÷ number of donors. Each donor counts once, using their total for the period.

The per-donor figure is usually more useful for annual reporting. The per-gift figure is useful for a specific appeal. For monthly donors especially, the two can differ a lot.

## A worked example

A literacy nonprofit's year, per donor (each donor's total for the year):

| | Average per donor | Median per donor |
|---|---|---|
| 2024 | $212 | $75 |
| 2025 | $248 | $75 |
| 2026 | $291 | $70 |

The average rose 37% over two years, which looks great in a board report. The median actually dipped. Growth came from a handful of larger donors, while the typical donor gave a little less. Both facts matter: the larger donors deserve thanks and attention, and the dip at the middle deserves a question about whether ask amounts or appeals changed.

## Other useful measures

- **Gift ranges.** A small table of how many donors gave $1 to $99, $100 to $249, $250 to $999, and $1,000+ shows the shape of your file better than any single number.
- **Percentiles.** The 75th and 90th percentile gifts (`=PERCENTILE.INC(C2:C5000,0.9)`) help set ask strings and define mid-level donors.
- **Concentration.** The share of total giving from your top 10 donors, or top 10% of donors. If 10 donors give half your revenue, that's a key fact for the board.

## Presenting to a board

Keep it to one small table and one sentence:

> Our median donor gave $70 this year, about the same as last year. The average was $291, because 18 donors gave $2,500 or more and together accounted for 41% of individual giving.

That sentence gives the board three things: what a typical donor gives, that it's stable, and that giving is concentrated, which is both an opportunity and a risk.

## Before you calculate

Remove things that distort both measures: test gifts, $0 records, refunded gifts, and anything you don't count as a gift (event tickets, in-kind, grants). And merge duplicate donor records first, or "per donor" figures will be wrong.

Quietsense can answer questions like "average gift by year for the last three years" or "how many donors gave $1,000 or more in 2026?" from your gift export, on your own computer, without uploading anything.
