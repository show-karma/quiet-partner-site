---
title: Writing a grant report from data you already have
description: How to pull the numbers a funder asks for out of your existing spreadsheets and exports, and turn them into a report that's honest, specific and quick to write.
section: Writing with your data
---
Grant reports are due at the worst times, and they tend to ask for numbers nobody planned to collect. The good news is that most small nonprofits already have more of the data than they think. It's sitting in sign-in sheets, intake spreadsheets, survey exports and the donor database. The work is finding it, counting it consistently, and saying plainly what it shows.

## Start with what the funder actually asked

Before opening any spreadsheet, put the funder's questions in a table. Copy them word for word from the report template or the original grant agreement.

| Funder asks | What we promised in the proposal | Where the data lives |
|---|---|---|
| Number of individuals served | 400 youth | Program attendance sheet |
| Demographics of participants | Not specified | Intake form export |
| Progress toward outcomes | 70% improve reading level by one grade | Pre/post assessment spreadsheet |
| Challenges and lessons learned | n/a | Staff notes, survey comments |
| Budget vs actual | Grant budget | Accounting export |

The middle column matters. Funders compare the report against what you promised. If you promised 400 and served 310, say so up front with the reason. Program officers deal with shortfalls all the time; what they dislike is discovering one you didn't mention.

## Counting people correctly

"Number served" is the most common question and the easiest to get wrong.

- **Unique people, not visits.** If 120 kids came to 30 sessions each, you served 120 people and recorded 3,600 attendances. Report both, clearly labeled.
- **Within the grant period.** Filter dates to the period the grant covers, which may not match your fiscal year.
- **Count each person once.** Use a participant ID if you have one. If you only have names, clean them first (trim spaces, fix capitals) and count unique values: `=COUNTA(UNIQUE(B2:B5000))` in Excel 365 or Google Sheets.
- **Define "served."** Did someone who came once count? Many funders accept your definition as long as you state it: "Served means attended at least three sessions."

## Outcomes: compare before and after, honestly

If you promised that 70% of participants would improve, you need the share of participants who have both a before and an after measure, and how many of those improved.

A worked example from a tutoring program:

| | Count |
|---|---|
| Students enrolled during the grant period | 312 |
| Students with both fall and spring reading assessments | 241 |
| Of those, improved at least one grade level | 168 |
| **Share improved (of those assessed twice)** | **69.7%** |

Notice what's reported: 168 of 241, not 168 of 312. Students who left before the spring assessment can't be counted as improved or not improved. Say how many had both assessments and why the others didn't (moved schools, enrolled mid-year). A funder will trust 69.7% with a clear denominator far more than a vague "about three-quarters of students improved."

Also report something about the students who didn't improve, if you can. "Most of the 73 students who didn't improve enrolled after January" is useful information for both of you.

## Demographics

Pull these from the intake export with a pivot table: count of participant ID by age group, by ZIP code, by whatever categories the funder uses. Two cautions:

- **Use the funder's categories,** even if your intake form uses different ones. Map yours onto theirs and note where they don't line up.
- **Report "not collected" or "declined to answer"** as its own row. Don't spread unknowns across the other categories.

## Stories and quotes

Most reports ask for a participant story or quotes. Open-ended survey answers are the best source, because they're in people's own words and you collected them for this purpose. Pick ones that illustrate the numbers, not just the most moving ones. Get consent for anything identifying, and change names if your consent form doesn't cover publication.

## Writing it

Keep the narrative short and specific. For each section:

1. **The number,** with its denominator and time period.
2. **What it means**, in one or two sentences.
3. **What you'll do differently**, if anything.

For example:

> Between September 2025 and June 2026, 241 of the 312 enrolled students completed both reading assessments. Of those, 168 (70%) improved by at least one grade level, in line with our goal of 70%. Students who enrolled after January improved less often, mostly because they had fewer sessions before the spring assessment. Next year we'll assess mid-year enrollees separately and offer them an extra summer block.

That paragraph is more convincing than a page of adjectives.

## Where AI helps

AI tools are useful for two parts of this: drafting the narrative once you have the numbers, and pulling themes out of open-ended feedback. Paste in your numbers table and the funder's questions, and ask for a plain first draft. Then edit it into your voice and check every figure against your spreadsheet.

Be careful with participant data. Intake records, assessments and case notes shouldn't go into ChatGPT, Claude or Gemini, even with names removed, unless your grant terms and privacy commitments clearly allow it. Do the counting on your own computer (in a spreadsheet, or in a local tool like Quietsense, which can answer "how many unique participants between September and June?" from your export without uploading it), then give the cloud AI only the totals.

## Make next year's report easier

As soon as this report is submitted, write down:

- The exact definitions you used ("served," "improved," the date range)
- Which files and columns each number came from
- What you wished you'd collected

Then add the missing question to your intake form or survey now, while you remember. Next year's report will take half the time.
