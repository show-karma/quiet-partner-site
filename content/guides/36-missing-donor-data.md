---
title: What to do about missing emails, addresses and dates in donor records
description: How to measure gaps in a donor database, which ones are worth fixing, practical ways to fill them, and how to report honestly when data is incomplete.
section: Data cleanup
---
Every donor database has holes. Donors without an email address. Gifts without a campaign code. Records with a city but no street. Event attendees with a name and nothing else. Some gaps matter a lot and some barely at all. The trick is knowing which is which, and not spending a week filling in fields nobody uses.

## Step 1: Measure the gaps

Before fixing anything, find out how big each gap is. In a spreadsheet export with one row per donor, count blanks in each column:

`=COUNTBLANK(D2:D5000)`

Also count filler values that are effectively blank: "N/A," "none," "unknown," "x," "-". These hide in plain sight and inflate your "complete" numbers:

`=COUNTIF(D2:D5000,"N/A")+COUNTIF(D2:D5000,"none")+COUNTIF(D2:D5000,"unknown")`

Put it in a table, as a share of active donors (those who gave in the last three years), since gaps on donors from 2009 matter less:

| Field | Missing among active donors |
|---|---|
| Email | 38% |
| Street address | 6% |
| Phone | 71% |
| First name (organization records excluded) | 2% |
| Gift campaign/appeal code | 24% of gifts |
| Gift date | 0.3% of gifts |

## Step 2: Decide which gaps matter

Ask what each field is used for:

- **Email:** high value. Email is how most small organizations thank, update and ask cheaply. A 38% gap is a real cost.
- **Street address:** high value for anyone who mails appeals or receipts.
- **Phone:** useful for major and lapsed donors, less so for everyone else. A 71% gap is normal and mostly fine.
- **Appeal code:** high value for analysis. Without it, you can't tell which appeals work.
- **Gift date:** critical. A gift without a date breaks every retention and timing analysis.
- **Date of birth, gender, employer:** usually low value for small organizations, and some of it is more sensitive than useful. Don't chase it.

Fix the high-value gaps among active donors first.

## Step 3: Fill gaps from sources you already have

Often the information exists somewhere else:

- **Payment processor and giving platform exports** usually have email addresses and sometimes phone numbers for online donors. Match by name and address and pull the email across.
- **Event registration lists** often have emails for people who are in the CRM only as check donors.
- **Volunteer databases or sign-up sheets.**
- **Returned mail and email bounces** tell you which addresses are bad, which is as important as knowing which are missing.
- **Staff knowledge.** For the top 50 donors, someone usually knows the right address or email. Ask.

In Excel, `XLOOKUP` against a cleaned email or name-and-ZIP key pulls values from another export:

`=IF(D2="",XLOOKUP(K2,Platform!K:K,Platform!D:D,""),D2)`

where K is a name-plus-ZIP match key and D is email. Review the matches before pasting them in.

## Step 4: Ask donors

For email gaps, the most reliable fix is asking:

- Add an email field (optional, clearly explained) to printed reply forms.
- Include a line in mailed thank-you letters: "Want updates by email instead? Visit [short URL]."
- At events, collect emails at check-in.

Over a year or two, this closes a meaningful share of the gap.

For mailing addresses, your mail house's NCOA (National Change of Address) processing updates many moved donors. Ask for the update file after every major mailing.

Avoid buying "email append" services that match your donors to emails from third-party data sellers unless you're confident about consent and your privacy policy allows it. Emails gathered that way often bounce or get marked as spam, and donors may not appreciate it.

## Step 5: Fix gift-level gaps carefully

Missing appeal codes and dates on gifts need more care than contact fields, because they change your numbers:

- **Missing dates:** check the deposit record or batch. Never guess; a gift moved from December to January moves it into a different fiscal year.
- **Missing appeal codes:** if the gift came from a known source (a specific online form, a reply envelope with a code), code it. If not, use a clear "unknown" code rather than guessing.

## Step 6: Stop new gaps

- Make the essential fields required in your online forms: name, email, address for receipt purposes.
- Agree that every gift entered gets an appeal code, with an "unknown" option, so blanks don't creep back.
- Review completeness quarterly using the same table from step 1.

## Reporting with incomplete data

Gaps don't stop you from reporting, but they should be visible. "Average gift by appeal" with 24% of gifts uncoded should include an "Unknown" row, not quietly leave those gifts out. "We have email addresses for 62% of active donors" is a useful fact for the board, not an embarrassment.

Quietsense flags blank and filler values (like "N/A" or "none") during data cleanup, so you can see the real gaps, and if a question can't be answered from the data you have, it says so instead of guessing. It runs on your own computer, so the donor file isn't uploaded anywhere.
