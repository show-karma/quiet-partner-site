---
title: Turning survey results into a one-page summary for funders
description: A one-page layout for survey results, with example wording for each part and the formulas behind the numbers.
section: Surveys and programs
---
The survey is done, you have a spreadsheet with forty columns, and the board meets Tuesday. They'll read one page. This is what to put on it. The example throughout is a made-up after-school program.

## The layout

1. **Headline finding** (one sentence)
2. **Who responded** (one or two lines)
3. **Three to five key results** (each a number with a short explanation)
4. **What people said** (two or three quotes)
5. **What we're doing about it** (two or three actions)

Put everything else in an appendix.

## 1. The headline

Write the one sentence you'd say if a board member stopped you in the hallway. For example:

> Families rate the after-school program highly, but nearly a third say pickup time is the biggest barrier to attending more often.

If there's a problem, put it in the headline too. "Overall, results were very positive" doesn't tell them anything.

## 2. Who responded

Always say who answered and how many, so readers can judge how far to trust the numbers:

> 186 of 290 enrolled families (64%) responded in May 2026, in English and Spanish, online and on paper.

If some groups responded much less than others, say so: "Response was lower at the Westside site (41%)."

## 3. Key results

Pick three to five numbers that matter most to the reader. For each, the number, the base, and one line of meaning:

| Result | What it means |
|---|---|
| **91%** of parents rated the program 4 or 5 out of 5 (169 of 186) | High satisfaction, similar to last year (89%) |
| **78%** said their child's homework completion improved (145 of 186) | The main outcome the program aims for |
| **31%** said pickup time made it hard to attend more often (57 of 186) | The most common barrier, highest at Westside (44%) |
| **Net Promoter Score of +62** | Most families would recommend the program |

Rules of thumb:

- **Show the base** ("169 of 186"), at least for key results.
- **Compare** to last year or a target if you have one.
- **Break down by group** only when the difference matters for a decision.
- **Round percentages** to whole numbers. Decimals suggest precision a survey of 186 doesn't have.

## 4. What people said

Choose two or three short quotes that illustrate the key results, especially the problem. Use people's exact words, lightly trimmed with ellipses if needed. Remove anything identifying.

> "My son finally does his homework before dinner instead of at 10pm."

> "I get off at 5:30. By the time I get there they're closing up and he's the last kid waiting."

Pick typical quotes. If 57 people mentioned pickup times, choose one that sounds like most of the 57.

## 5. What we're doing about it

Say what will change because of the survey:

> - Starting in September, Westside pickup extends to 6:15pm, funded by reallocating one volunteer coordinator shift.
> - We'll repeat the survey in January to check whether attendance and pickup concerns change.

Two things you'll really do are enough.

## Calculating the numbers

Most of the work happens in a spreadsheet:

- **Percent rating 4 or 5:** `=COUNTIF(E2:E187,">=4")/COUNTA(E2:E187)`. Make sure blanks are excluded from the base.
- **Net Promoter Score:** percent rating 9 or 10 minus percent rating 0 to 6 on the 0 to 10 "how likely to recommend" question.
- **Breakdown by site:** a pivot table with site in rows and the rating in values (count), then compute shares.
- **Open-ended themes:** see our guide to [analyzing open-ended survey responses](/guides/analyze-open-ended-survey-responses.html).

## Common mistakes

- **Percentages out of the wrong base.** "45% said transportation was a barrier," when it's 45% of the 60 people who answered that question, not of all 186 respondents. Say which.
- **Too many charts.** On a one-page summary, a small table is often clearer than four charts.
- **Burying the problem.** Put it near the top.
- **Quotes that are too polished.** If every quote reads like marketing copy, readers assume they were edited or cherry-picked.

## Making it faster next time

Keep this one-pager as a template, with the formulas in a spreadsheet tab. Next time, paste in the new export and most numbers update. Quietsense can also work these out from a survey export on your own computer, including percentages by group, NPS, and the comments word for word.
