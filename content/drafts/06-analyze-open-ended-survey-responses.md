---
title: How to analyze open-ended survey responses
description: A practical method for turning hundreds of written survey comments into themes you can count, quote and report, with or without AI.
section: Surveys and programs
---
The multiple-choice questions in a survey are easy. Excel counts them for you. The open-ended ones ("What could we do better?" "Anything else you'd like to tell us?") are where the useful information usually is, and they're the part that often sits unread because nobody has a free afternoon to go through 400 comments.

This guide is a method that works for a few dozen comments or a few thousand. It's the same basic approach researchers call qualitative coding, simplified for a program manager with a deadline.

## Before you start

Export the responses to a spreadsheet with one row per person and one column per question. Keep any columns you might want to compare by later, such as program site, age group, or how they rated you overall. Delete names and emails from your working copy. You don't need them to find themes, and it makes the file safer to share with a colleague.

## Step 1: Read a sample first

Pick 30 to 50 responses at random. In Excel, add a column with `=RAND()`, sort by it, and take the top rows. Read them all the way through without taking notes. You're getting a feel for what people are talking about and how they talk about it.

Then read them again and jot down the topics that come up. Don't worry about wording yet. You'll end up with something like:

- times don't work for me
- staff were kind
- hard to park
- wanted more food / ran out
- kids loved it
- didn't know about it until a friend told me
- forms are confusing

## Step 2: Turn the notes into a short list of themes

Group the notes into eight to twelve themes. Fewer than six and you lose detail. More than fifteen and you'll spend all your time deciding between them.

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

Also add a column for tone: positive, negative, mixed or neutral. It's useful later, and it's quick to fill in while you're already reading.

This is the slow part. Expect two to four hours for 400 short comments. If you have more than one person helping, have both code the same 30 responses first and compare. Where you disagree, tighten the definitions.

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

Then compare by group. A pivot table with site in rows and themes in values often shows the real finding. Maybe "Schedule" is 24% overall but 45% at the site that only opens on weekday mornings.

Combine with tone, too. "Staff" might be your second most common theme, but if 95% of those mentions are positive, it belongs in the strengths section, not the problems.

## Step 5: Pick the quotes

Numbers tell the board what matters. Quotes make them believe it. For each major theme, pick two or three comments that say it clearly in the person's own words. Choose typical ones, not only the most dramatic. Remove anything that could identify the person: names, specific dates, unusual details about their family.

Always use quotes word for word. If you shorten one, mark the cut with an ellipsis. Never tidy up someone's grammar to make it read better in a report.

## Where AI helps, and where to be careful

AI tools are good at the first pass: suggesting themes from a sample, and drafting a first round of coding that you then check. They're much faster than a person at reading 2,000 comments.

They have two weaknesses to plan around:

1. **They summarize when you wanted quotes.** Ask for exact quotes and then check them against the spreadsheet. Some tools will paraphrase and present it as a quote.
2. **They're confident about counts they didn't actually make.** "About a third of respondents mentioned food running out" may be a guess. Have the tool label each response, then count the labels yourself in Excel.

And there's the privacy question. Survey comments from clients, patients or students often contain things people wouldn't want sent to a tech company: health details, immigration status, family problems. Read through a sample before uploading anything to ChatGPT, Claude or Gemini. If comments like that are in there, either remove those rows, or use a tool that keeps the file on your computer. Quietsense does that: it reads the survey export locally, gives you counts by group, and shows comments word for word rather than rewritten.

## A short checklist for the report

- How many people answered the open-ended question, out of how many surveyed
- The themes, with counts and shares
- What differed by group or site
- Two or three exact quotes per major theme
- What you'll do about the top two issues, and when people will hear back

That last line matters most. People keep filling in your surveys when they can see something changed because of the last one.
