---
title: Donor upgrade and downgrade analysis
description: How to see which donors gave more, less or the same as last year, how much money each group represents, and what to do with each list.
section: Donor analysis
---
Retention tells you whether donors came back. It doesn't tell you whether they came back with more or less. Two organizations can both retain 45% of donors while one is quietly growing gifts and the other is shrinking them. An upgrade and downgrade analysis shows which is happening to you, and gives you two very useful lists.

## The groups

Compare each donor's total this year with their total last year:

| Group | Definition |
|---|---|
| Upgraded | Gave at least 10% more than last year |
| Same | Within 10% either way |
| Downgraded | Gave at least 10% less than last year |
| Lapsed | Gave last year, nothing this year |
| New | Nothing last year, gave this year (split into brand new and returning lapsed if you can) |

The 10% band is a common choice. Some organizations use 25% to focus on bigger changes. Pick one and keep it.

## Building it in a spreadsheet

From a gift export, make a pivot with Donor ID in rows and year in columns, summing amounts. Paste as values. With last year in column B and this year in column C:

`=IFS(AND(B2>0,C2=0),"Lapsed", AND(B2=0,C2>0),"New", C2>=B2*1.1,"Upgraded", C2<=B2*0.9,"Downgraded", TRUE,"Same")`

Blank cells from the pivot should be zeros first (select the range, Find and Replace blanks with 0, or use `=N(B2)`).

Then a small pivot on the new column: count of donors and sum of each year's giving by group.

## A worked example

A community theater compares 2025 and 2026:

| Group | Donors | 2025 giving | 2026 giving | Change |
|---|---|---|---|---|
| Upgraded | 182 | $41,200 | $63,900 | +$22,700 |
| Same | 214 | $38,600 | $38,800 | +$200 |
| Downgraded | 131 | $47,300 | $29,100 | −$18,200 |
| Lapsed | 498 | $52,700 | $0 | −$52,700 |
| New | 455 | $0 | $49,400 | +$49,400 |
| **Total** | **1,480** | **$179,800** | **$181,200** | **+$1,400** |

Total giving was flat, which in a board report would look like "a steady year." Underneath, $52,700 walked out the door with lapsed donors, $18,200 shrank among downgraders, and new donors and upgraders just barely made up the difference. That's a lot of churn to stay in the same place.

The downgrade group is worth a closer look. 131 donors gave $18,200 less. Sorted by the size of the drop, the top 15 account for $11,400 of it.

## What to do with each list

### Upgraded

Thank them in a way that notices: "Your gift this year was your most generous yet." Don't immediately ask for more. Upgraders are good prospects for mid-level or major giving conversations and for monthly giving.

### Same

The steady core. Keep them informed and thanked. A modest upgrade ask in next year's appeal ("Would you consider $150 this year?") often works with this group.

### Downgraded

This is the list most organizations never look at. Sort by dollar drop. For the top 10 to 20, find out what happened if you can:

- Did they give somewhere else instead, or give less overall?
- Did their circumstances change (retirement, illness, moving)?
- Did something change on your side (a program they loved ended, their contact left, they weren't thanked properly)?
- Was it a data issue? A gift made through a donor-advised fund or a spouse's account may have been recorded elsewhere.

A personal call or note, framed as a thank-you and a check-in, not an ask, often reveals the reason.

### Lapsed

See our guide on [LYBUNT and SYBUNT donors](/guides/lybunt-and-sybunt.html).

### New

Separate brand-new donors from returning lapsed donors. Both need a welcome, but the messages are different.

## Look at it over several years

Run the same analysis for the last three or four year pairs. Patterns emerge: maybe downgrades always spike after a gala year, or upgrades rise after you started personal thank-you calls. That's the kind of evidence that tells you what's actually working.

## Check before reporting

- Merge duplicates first. A donor split across two records can appear as one lapsed donor and one new donor.
- Exclude event tickets and in-kind gifts consistently.
- Decide how to treat a single unusually large gift last year (a one-time $10,000 donation from someone who usually gives $200 will always show as a big downgrade). Flag those rather than chasing them.

Quietsense can answer these from your gift export on your own computer: "who gave less in 2026 than in 2025?" and then "only those who gave at least $500 in 2025, sorted by how much less," without uploading the file.
