---
title: How to calculate donor retention rate, with a worked example
description: The standard formula, the choices that change the result, and how to split first-time donors from repeat donors in a spreadsheet.
section: Donor analysis
---
Donor retention rate is the share of last year's donors who gave again this year. The formula is:

**Retention rate = donors who gave in both years ÷ donors who gave last year**

If 800 people gave in 2025 and 340 of them also gave in 2026, retention is 340 ÷ 800 = 42.5%.

Two people can still run that formula on the same file and get numbers ten points apart, because of the choices below.

## The choices that change the answer

### Which years

Compare complete years. If you calculate 2026 in October it will look terrible, because so many people give in November and December. If you need a mid-year number, compare against the same point last year: donors who gave in 2024 and also gave between January 1 and October 15, 2025, against the same window in 2026.

Use your fiscal year if that's what the board sees. Just say which one you used.

### Who counts as a donor

Decide this once and write it down:

- Do event ticket buyers count? Most organizations say no, unless the ticket includes a gift.
- Do in-kind donors count?
- Do gifts made through a donor-advised fund or employer match get credited to the person, the fund, or both?
- Is a married couple one donor or two?

Watch the last one. If your CRM stores couples as two records and credits gifts to whichever spouse's card was used, your retention will look lower than it really is.

### Gifts that come back later

Some people skip a year and return. They weren't retained, and they aren't new donors when they come back either. Most reports call them "recaptured" or "reactivated." Track them separately. Otherwise they inflate your count of new donors.

## An example

Here's the calculation for an imaginary arts nonprofit, using calendar years:

| | Count |
|---|---|
| Donors who gave in 2025 | 1,240 |
| Of those, also gave in 2026 | 520 |
| **Retention rate** | **41.9%** |

Now split the 2025 donors by whether 2025 was their first gift ever:

| 2025 donors | Gave again in 2026 | Retention |
|---|---|---|
| First-time donors (first gift in 2025): 470 | 98 | 20.9% |
| Repeat donors (gave before 2025): 770 | 422 | 54.8% |
| All: 1,240 | 520 | 41.9% |

More than half the repeat donors came back. Only one in five first-time donors did, so this organization should look at what happens after a first gift: how fast the thank-you goes out, and when it asks again.

## How to calculate it in Excel or Google Sheets

You need a gift-level export: donor ID, date, amount.

1. Add a **Year** column: `=YEAR(B2)`.
2. Make a pivot table with **Donor ID** in Rows, **Year** in Columns, and **Amount** (Sum) in Values.
3. Paste the pivot as values onto a new sheet.
4. In a new column, flag donors who gave last year: `=IF(F2<>"",1,0)` where F is 2025.
5. Flag donors who gave both years: `=IF(AND(F2<>"",G2<>""),1,0)` where G is 2026.
6. Retention is `=SUM(both column) / SUM(last year column)`.

To split first-time from repeat, add one more flag: did the donor give in any year before 2025? `=IF(COUNT(B2:E2)>0,"repeat","first")`. Then use AVERAGEIFS or another small pivot to get retention for each group.

## Dollar retention

Donor retention counts people. Dollar retention (sometimes called revenue retention) asks how much of last year's money came back from the same donors:

**Dollar retention = this year's giving from retained donors ÷ last year's giving from all of last year's donors**

If 2025 donors gave $310,000 in total, and the ones who came back gave $214,000 in 2026, dollar retention is 69%. Larger donors tend to come back more often, so this is usually well above donor retention. If yours isn't, look at what your top donors did.

## What's a good number?

Across the US sector, retention has hovered in the low 40s for years. The [Fundraising Effectiveness Project](https://www.donorperfect.com/nonprofit-technology-blog/fundraising-software/afp-fep-q4-2025/) reported about 43% for 2025, with first-time donor retention far lower, typically around 20%. Compare yourself with your own past years before you compare with that. A food bank that picked up thousands of one-time donors in a crisis might drop to 35% the next year and still be in better shape than it was.

## Things to check before you report it

- Duplicates are merged, so one person isn't counted as a lost donor and a new one.
- Test gifts, staff gifts and $0 records are removed.
- Refunded or bounced gifts are excluded.
- You used the same gift types for both years.
- The denominator is last year's donors, not this year's.

You can also get this number from AI tools, though [they make mistakes of their own](/guides/ai-tools-for-donor-data-analysis.html). In Quietsense you'd open the export and ask "what was retention last year?" and then "just for donors who gave under $100."
