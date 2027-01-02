---
title: What LYBUNT and SYBUNT mean, and how to find them in your list
description: What the two terms mean, how to pull both lists from a gift export, and what to write to the people on them.
section: Donor analysis
---
LYBUNT stands for "Last Year But Unfortunately Not This." It's a donor who gave last year and hasn't given yet this year. SYBUNT is "Some Year But Unfortunately Not This": someone who gave in any earlier year, not necessarily last year, and hasn't given this year.

Every LYBUNT donor is also a SYBUNT donor. The LYBUNT list is shorter, and those donors are more likely to give again, so it's usually where a year-end appeal earns the most per letter.

## Why the lists matter

Fewer than half of US donors give again the following year. The [Fundraising Effectiveness Project](https://www.donorperfect.com/nonprofit-technology-blog/fundraising-software/afp-fep-q4-2025/) put overall donor retention at about 43% for 2025. So an average organization ends the year with more than half of last year's donors still on its LYBUNT list. The report gives you their names while there's time to write to them.

## Decide what "year" means first

Two choices change the answer, so make them before you pull anything:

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

### An example

Say a food pantry (we made this one up) exports 9,840 gifts from 2,410 donors across 2021 to 2026. After the pivot:

| Donors who gave in 2025 | 1,180 |
|---|---|
| ...and have also given in 2026 | 615 |
| LYBUNT (2025, not 2026) | 565 |

Sort those 565 by what they gave in 2025 and start at the top. A few dozen names will usually account for a large share of the money.

## Finding SYBUNT donors

Same pivot, different filter: the 2026 column is blank, and at least one earlier column isn't. In Excel, add a helper column:

`=IF(AND(G2="", COUNT(B2:F2)>0), "SYBUNT", "")`

where B to F are 2021 to 2025 and G is 2026.

Then split the list by how long it's been since the last gift, because someone who gave in 2024 is much easier to win back than someone who last gave in 2019:

- **Last gave last year** (this is LYBUNT)
- **Last gave two to three years ago** (lapsed, but often recoverable)
- **Last gave four or more years ago** (long lapsed; check the address is still good before mailing)

## What to send each group

- **LYBUNT, before your year-end appeal:** thank them for last year's gift specifically. Name the amount and what it did, then ask. "Your gift of $100 last spring helped stock the pantry through the summer" will do better than a generic "we miss you."
- **LYBUNT major donors:** don't mail them at all at first. Call or write a personal note. If a $5,000 donor hasn't given by October, someone should know why.
- **Lapsed two to three years:** acknowledge the gap. Tell them what has changed since they last gave.
- **Long lapsed:** a low-cost email or postcard, or leave them out of expensive mailings entirely.

### A SYBUNT appeal that doesn't read like a form letter

Most people on the SYBUNT list haven't given for a couple of years or more, so the usual "thank you for your continued support" doesn't make sense. Write the letter like this:

1. **Open with their last gift.** Use the year and amount from the export: "In 2022 you gave $75 to our summer reading program."
2. **Say what has happened since.** One concrete change, in a sentence or two: a new site, a waiting list cleared, a program that grew because people like them started it.
3. **Make a small, specific ask.** Ask for the same amount they last gave, or a little less. Asking a $75 donor for $250 after three quiet years is how you lose them for good.

A short version:

> Two years ago you gave $75 to help kids keep reading over the summer. That year 140 children took part. This summer it was 210, and we added a second library site in Eastside. Would you help us keep it going with a gift of $75 again this year?

Pull the year and amount into a mail merge from the same spreadsheet you used to find the list.

## Common mistakes

- **Running the report too early.** LYBUNT in March is mostly people who simply give in December. Run it from September on, or compare against the same date last year.
- **Counting household members separately.** If a couple gave last year from a joint account and this year from one spouse's card, they may show up as one LYBUNT and one new donor. Clean up duplicates first.
- **Forgetting recurring donors.** A monthly donor whose card expired in January is LYBUNT by February. Follow those up separately, and quickly.
- **Mixing soft credits.** If your CRM credits gifts from donor-advised funds or employers to the individual, be consistent about whether those count.

## Doing it without the pivot tables

If your CRM has a built-in LYBUNT report, use it, but check how it defines the year and which gift types it includes. If you're working from exports, Quietsense can answer "who gave last year but not this year?" from the raw file on your own computer.
