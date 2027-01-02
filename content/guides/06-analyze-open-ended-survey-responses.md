---
title: How to analyze open-ended survey responses
description: How to sort a few hundred written comments into themes you can count and quote, by hand or with AI.
section: Surveys and programs
---
Excel will count the multiple-choice questions for you. The open-ended ones ("What could we do better?") often sit unread, because nobody has a free afternoon to go through 400 comments.

You can get through them in about that time. Researchers call the method qualitative coding. This is a short version of it that works for a few dozen comments or a few thousand.

## Before you start

Export the responses to a spreadsheet with one row per person and one column per question. Keep any columns you might want to compare by later, such as program site, age group, or how they rated you overall. Delete names and emails from your working copy. You don't need them to find themes, and it makes the file safer to share with a colleague.

## Step 1: Read a sample first

Pick 30 to 50 responses at random. In Excel, add a column with `=RAND()`, sort by it, and take the top rows. Read them all the way through without taking notes. Then read them again and jot down the topics that come up. The wording doesn't matter yet. You'll end up with something like:

- times don't work for me
- staff were kind
- hard to park
- wanted more food / ran out
- kids loved it
- didn't know about it until a friend told me
- forms are confusing

## Step 2: Turn the notes into a short list of themes

Group the notes into eight to twelve themes. With fewer than six you lose detail, and with more than fifteen you'll spend your time deciding between them.

Write a one-line definition for each, so you (or a colleague) apply it the same way every time:

| Theme | Use it when the comment is about... |
|---|---|
| Schedule | Days, times, hours, wait to get in |
| Staff and volunteers | How people were treated, by name or in general |
| Supply | Running out, quantity, variety of food or items |
| Access | Location, parking, transport, building access |
| Finding out | How they heard about it, wishing they'd known sooner |
| Paperwork | Forms, ID requirements, eligibility questions |
| Children | Kids' experience, childcare, family needs |
| Other | Anything that doesn't fit; review these at the end |

## Step 3: Code every response

Add a column for each theme. Go through each response and put a 1 in every theme it touches. A single comment can hit several:

> "The volunteers are always friendly but by the time I get there after work there's hardly anything left."

That's Staff (1), Schedule (1) and Supply (1).

Also add a column for tone: positive, negative, mixed or neutral. You'll want it in step 4.

Expect two to four hours for 400 short comments. If you have more than one person helping, have both code the same 30 responses first and compare. Where you disagree, tighten the definitions.

## Step 4: Count, then compare

Sum each theme column. Divide by the number of people who wrote something (not the number who took the survey) to get a share:

| Theme | Mentions | Share of 412 comments |
|---|---|---|
| Supply | 131 | 32% |
| Staff and volunteers | 118 | 29% |
| Schedule | 97 | 24% |
| Access | 52 | 13% |
| Paperwork | 41 | 10% |
| Finding out | 33 | 8% |
| Children | 29 | 7% |

Then compare by group. A pivot table with site in rows and themes in values is the quickest way. "Schedule" might be 24% overall and 45% at the site that only opens on weekday mornings.

Check tone as well. If 95% of the "Staff" comments are positive, that theme is a strength, however often it comes up.

## Step 5: Pick the quotes

For each major theme, pick two or three comments that say it clearly in the person's own words. Choose typical ones. Remove anything that could identify the person: names, specific dates, unusual details about their family.

Quote people word for word. If you shorten one, mark the cut with an ellipsis. Never tidy up someone's grammar to make it read better in a report.

## Where AI helps, and where to be careful

An AI tool can suggest themes from a sample and do a first round of coding for you to check. With 2,000 comments that saves days. Two things go wrong:

1. **They summarize when you wanted quotes.** Ask for exact quotes and then check them against the spreadsheet. Some tools will paraphrase and present it as a quote.
2. **They're confident about counts they didn't actually make.** "About a third of respondents mentioned food running out" may be a guess. Have the tool label each response, then count the labels yourself in Excel.

Survey comments from clients, patients or students often contain things people wouldn't want sent to a tech company: health details, immigration status, family problems. Read through a sample before uploading anything to ChatGPT, Claude or Gemini. If comments like that are in there, remove those rows or use a tool that keeps the file on your computer. Quietsense reads the survey export locally, counts by group, and shows you the comments word for word.

## What to put in the report

- How many people answered the open-ended question, out of how many surveyed
- The themes, with counts and shares
- What differed by group or site
- Two or three exact quotes per major theme
- What you'll do about the top two issues, and when people will hear back

Don't leave out that last one. People are more willing to fill in the next survey if they saw something change after this one.
