---
title: "Average gift vs median gift: which to report"
description: One large gift can make your average meaningless. When to use the median, and how to calculate and present both.
section: Donor analysis
---
Report both, with a sentence explaining the difference. One large gift can pull the average up until it describes nobody on your list. The median is the gift in the middle when you sort them all, so it's closer to what a typical donor gives.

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

When the average is far above the median, a small number of large gifts dominates. Losing one of them would hurt, so make sure someone is looking after them.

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

## An example

Three years at an imaginary literacy nonprofit, using each donor's total for the year:

| | Average per donor | Median per donor |
|---|---|---|
| 2024 | $212 | $75 |
| 2025 | $248 | $75 |
| 2026 | $291 | $70 |

The average rose 37% over two years, which looks great in a board report. The median actually dipped. Growth came from a handful of larger donors, while the typical donor gave a little less. Ask whether your ask amounts or appeals changed.

## Other useful measures

- **Gift ranges.** A small table of how many donors gave $1 to $99, $100 to $249, $250 to $999, and $1,000+ shows the shape of your file better than any single number.
- **Percentiles.** The 75th and 90th percentile gifts (`=PERCENTILE.INC(C2:C5000,0.9)`) help set ask strings and define mid-level donors.
- **Concentration.** The share of total giving from your top 10 donors, or top 10% of donors. If 10 donors give half your revenue, the board should know.

## Presenting to a board

Keep it to one small table and one sentence:

> Our median donor gave $70 this year, about the same as last year. The average was $291, because 18 donors gave $2,500 or more and together accounted for 41% of individual giving.

## Before you calculate

Remove things that distort both measures: test gifts, $0 records, refunded gifts, and anything you don't count as a gift (event tickets, in-kind, grants). And merge duplicate donor records first, or "per donor" figures will be wrong.

Quietsense can answer questions like "average gift by year for the last three years" or "how many donors gave $1,000 or more in 2026?" from your gift export, on your own computer.
