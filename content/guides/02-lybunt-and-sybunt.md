---
title: What LYBUNT and SYBUNT mean, and how to find them in your list
description: Plain definitions of LYBUNT and SYBUNT donors, how to pull both lists from a spreadsheet export, and what to send each group.
section: Donor analysis
---
LYBUNT stands for "Last Year But Unfortunately Not This." It's a donor who gave last year and hasn't given yet this year. SYBUNT is "Some Year But Unfortunately Not This": someone who gave in any earlier year, not necessarily last year, and hasn't given this year.

Every LYBUNT donor is also a SYBUNT donor. The LYBUNT list is the smaller, warmer subset, and it's usually where a fall or year-end appeal gets the best return per letter.

## Why the lists matter

Keeping a donor is much cheaper than finding a new one, and the people who gave last year are the easiest to keep. Across the US sector, fewer than half of donors give again the following year. The [Fundraising Effectiveness Project](https://www.donorperfect.com/nonprofit-technology-blog/fundraising-software/afp-fep-q4-2025/) put overall donor retention at about 43% for 2025. In other words, by December, more than half of last year's donors will be on your LYBUNT list unless something brings them back.

The LYBUNT report turns that into names. Instead of "retention is down," you get "these 312 people gave last year and haven't yet."

## Decide what "year" means first

Before pulling anything, settle two questions, because they change the answer:

- **Calendar year or fiscal year?** If your fiscal year runs July to June, "this year" in October means July 1 onward. Use whichever year your board reports on.
- **What counts as a gift?** Most organizations count cash, checks, online gifts and stock, and leave out event ticket purchases, in-kind gifts and pledges that haven't been paid. Whatever you choose, use the same rule for both years.

## Finding LYBUNT donors in a spreadsheet

You need a gift export with at least a donor ID, a gift date and an amount, one row per gift. Most CRMs can produce this. If yours exports one row per donor with a "last gift date," you can still do a rough version, but you'll miss donors who gave twice.

Say this year is 2026 and you're on calendar years.

1. Add a column called **Year** with `=YEAR(B2)`, where B is the gift date. Fill it down.
2. Insert a pivot table. Put **Donor ID** in Rows, **Year** in Columns and **Amount** in Values (Sum).
3. You now have one row per donor with a total under each year. Blank means no gift that year.
4. Copy the pivot table and paste it as values onto a new sheet so you can filter it.
5. Filter the 2025 column to "not blank" and the 2026 column to "blank."

What's left is your LYBUNT list. Bring names and addresses back in with an XLOOKUP against your donor export:

`=XLOOKUP(A2, Donors!A:A, Donors!B:B, "missing")`

### A worked example

A food pantry exports 9,840 gifts from 2,410 donors across 2021 to 2026. After the pivot:

| Donors who gave in 2025 | 1,180 |
|---|---|
| ...and have also given in 2026 | 615 |
| LYBUNT (2025, not 2026) | 565 |

Those 565 are worth more attention than the number suggests. Sort them by their 2025 total and the top 40 probably account for a third of the money.

## Finding SYBUNT donors

Same pivot, different filter: the 2026 column is blank, and at least one earlier column isn't. In Excel, add a helper column:

`=IF(AND(G2="", COUNT(B2:F2)>0), "SYBUNT", "")`

where B to F are 2021 to 2025 and G is 2026.

Then split SYBUNT by how long it's been since the last gift. Someone who last gave in 2024 is a very different prospect from someone who last gave in 2019. A useful split:

- **Last gave last year** (this is LYBUNT)
- **Last gave two to three years ago** (lapsed, but often recoverable)
- **Last gave four or more years ago** (long lapsed; check the address is still good before mailing)

## What to send each group

Generic "we miss you" letters tend to underperform. A few approaches that work better:

- **LYBUNT, before your year-end appeal:** thank them for last year's gift specifically. Name the amount and what it did, then ask. "Your gift of $100 last spring helped stock the pantry through the summer" is stronger than any template.
- **LYBUNT major donors:** don't mail them at all at first. Call or write a personal note. If a $5,000 donor hasn't given by October, someone should know why.
- **Lapsed two to three years:** acknowledge the gap. Tell them what has changed since they last gave.
- **Long lapsed:** a low-cost email or postcard, or leave them out of expensive mailings entirely.

### A SYBUNT appeal that doesn't read like a form letter

A SYBUNT donor gave at some point but not last year or this year, so the usual "thank you for your continued support" is wrong on its face. Three things make the letter work:

1. **Open with their last gift, not your need.** Use the year and amount from the export: "In 2022 you gave $75 to our summer reading program."
2. **Say what has happened since.** One concrete change, in a sentence or two: a new site, a waiting list cleared, a program that grew because people like them started it.
3. **Make a small, specific ask.** Ask for the same amount they last gave, or a little less. Asking a $75 donor for $250 after three quiet years is how you lose them for good.

A short version:

> Two years ago you gave $75 to help kids keep reading over the summer. That year 140 children took part. This summer it was 210, and we added a second library site in Eastside. Would you help us keep it going with a gift of $75 again this year?

Pull the year and amount into a mail merge from the same spreadsheet you used to find the list. Every SYBUNT letter then names a real gift, which is most of what makes it feel personal.

## Common mistakes

- **Running the report too early.** LYBUNT in March is mostly people who simply give in December. It's most useful from September on, or compared against the same date last year.
- **Counting household members separately.** If a couple gave last year from a joint account and this year from one spouse's card, they may show up as one LYBUNT and one new donor. Clean up duplicates first.
- **Forgetting recurring donors.** A monthly donor whose card expired in January is LYBUNT by February. Those are worth a separate, fast follow-up.
- **Mixing soft credits.** If your CRM credits gifts from donor-advised funds or employers to the individual, be consistent about whether those count.

## Doing it without the pivot tables

If your CRM has a built-in LYBUNT report, use it, but check how it defines the year and which gift types it includes. If you're working from exports, Quietsense can answer "who gave last year but not this year?" from the raw file on your own computer, and you can follow up with "just the ones who gave $250 or more" without rebuilding anything.
