---
title: "AI tools for analyzing donor data: what works for a small nonprofit"
description: The four realistic ways a small nonprofit can use AI on donor data, from your CRM's own tools to ChatGPT to software that runs on your computer, with what each gets right and wrong.
section: Donor analysis
---
Most small development teams have the same list of questions and not enough time to answer them. How many donors did we keep from last year? Who lapsed? Which of our $100 donors gave more than once? Is the spring appeal up or down?

The answers are all sitting in the donor database. Getting them out usually means an export, an afternoon in Excel, and a nagging worry that a formula is off somewhere. AI tools promise to shorten that afternoon. Some do. Here's an honest look at the four routes open to a small nonprofit, and how to pick.

## 1. Your donor database's own tools

Start here, because it costs nothing extra and the data is already inside.

Most donor CRMs have standard reports for retention, lapsed donors, giving by fund and campaign results. Many have added AI features in the last two years: suggested asks, likely-to-lapse scores, written summaries of a donor's history. Check your plan; some of these sit in higher tiers.

**Good at:** the standard reports, kept up to date with no exporting.
**Weak at:** questions the report builder didn't anticipate. "Donors who gave to the gala in 2024 but only online in 2025" is often three reports and a spreadsheet.
**Privacy:** no new exposure. The data is already with that vendor.

## 2. AI inside your spreadsheet

If you export to Excel or Google Sheets anyway, the AI built into them can help. Copilot in Excel and Gemini in Google Sheets can write formulas, build pivot tables and explain what a column of numbers shows. For many nonprofits on Google Workspace, Gemini is already included at no extra cost. Copilot in Excel needs a paid Copilot license on most work accounts.

**Good at:** writing the formula you couldn't remember. Building a pivot table from a plain-English description.
**Weak at:** messy exports. If the same donor appears as "Bob Smith" and "Robert Smith," or dates come in three formats, the answer will be wrong in ways that are hard to spot. Our guide to [cleaning a donor spreadsheet](/guides/cleaning-a-donor-spreadsheet.html) covers the fixes.
**Privacy:** the file goes to Microsoft's or Google's AI service under your organization's agreement with them. For most organizations already using Microsoft 365 or Workspace, that's the same place the file was stored anyway.

## 3. ChatGPT or Claude with an uploaded file

Upload a CSV, ask a question, get an answer and often a chart. ChatGPT writes and runs code on the file to answer data questions, so the arithmetic is genuinely calculated, not guessed. Claude can do the same with its analysis tool. For a de-identified file, this is fast and quite good.

**Good at:** quick exploration. "What's the median gift by year?" "Plot first-time donors by month."
**Weak at:** checking its own assumptions. It will pick a definition of "retained donor" without asking, and if your export has refunds or soft credits mixed in, it may count them without telling you. Always ask it to show the steps, and spot-check one number by hand.
**Privacy:** this is the real issue. The file is uploaded to OpenAI or Anthropic. On a free or personal plan, conversations may be used for training unless you turn that off. On an organization plan, they aren't, but the data still sits on someone else's servers, which may conflict with what your privacy policy told donors. Our guides on [donor data in ChatGPT](/guides/donor-data-in-chatgpt.html) and [donor data in Claude](/guides/donor-data-in-claude.html) go through the details.

A workable compromise: strip names, emails, addresses and notes before uploading, and keep only a donor ID, dates and amounts. You can do most retention and trend analysis on that. You'll need to match IDs back to names yourself afterward.

## 4. AI that runs on your own computer

The fourth option keeps the whole file on your machine. The AI model is downloaded once and runs locally, so names and gift histories never travel anywhere.

General local apps such as LM Studio and GPT4All are free, but they're built for chatting, not for tables. Ask one about a 3,000-row export and it will read part of the file and guess. Our comparison of [private AI tools for nonprofits](/guides/private-ai-tools-for-nonprofits.html) covers those apps in more detail.

Quietsense, which we make, is built for this job. It imports messy exports, cleans them with your approval, and answers questions by running a query on the full data instead of reading it, then shows the result and how it got there. It covers the usual fundraising questions (retention, [LYBUNT and SYBUNT](/guides/lybunt-and-sybunt.html), upgrades and downgrades, campaign totals) and survey analysis too.

**Good at:** sensitive data, repeat questions, and messy exports from any CRM.
**Weak at:** open-ended writing. A small local model won't draft an appeal letter as well as ChatGPT. It also needs a reasonably recent computer with at least 8 GB of memory.
**Privacy:** the data stays on your computer.

For a direct comparison with uploading to ChatGPT, see [Quietsense vs ChatGPT for donor data](/guides/quietsense-vs-chatgpt-for-donor-data.html).

## A worked example

Say you want your donor retention rate for 2025: of the people who gave in 2024, what share gave again in 2025?

Your export has 1,840 donors who gave in 2024. Of those, 772 gave again in 2025. The retention rate is 772 divided by 1,840, which is 42.0%.

Each route gets there differently:

- **CRM report:** one click, if the report exists and you trust how it treats soft credits.
- **Spreadsheet AI:** ask for a formula that flags donors with a gift in both years, then count. Correct, if the donor IDs are clean.
- **ChatGPT:** upload, ask, get 42% back in under a minute. Then check whether it counted households or individuals.
- **Local tool:** ask the same question, get the count of 772 and the list behind it, on your own machine.

If a tool gives you a number with no way to see the 772 people behind it, be cautious about putting it in a board report. Our [donor retention guide](/guides/donor-retention-rate.html) explains the common ways this number goes wrong.

## Which should you use?

- **Already on a CRM with good reports?** Use them first. Add another tool only for the questions they can't answer.
- **Data is de-identified or the question is about totals?** A spreadsheet AI or ChatGPT on an organization plan is fine.
- **The file has names, gift histories or notes, and your privacy policy promised discretion?** Keep it local.
- **No time to clean exports?** Pick something that handles messy data for you, or budget an hour for cleanup before any AI tool sees it.

Whatever you choose, keep one habit: check one number by hand before you share any result. AI tools are fast. The board meeting is where a wrong number gets expensive.
