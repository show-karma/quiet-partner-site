---
title: "Missing donor phone numbers, emails and addresses: how to find and fill them"
description: How to list the donors with missing or broken phone numbers and emails, where to find the details, and which gaps you can leave alone.
section: Data cleanup
---
You don't need to fill every blank in your donor database. Fix email and street addresses for active donors, get phone numbers for the people you plan to call, and leave most of the rest. If you need phone numbers this week, skip to that section.

## Step 1: Measure the gaps

In a spreadsheet export with one row per donor, count blanks in each column:

`=COUNTBLANK(D2:D5000)`

Also count filler values that are effectively blank: "N/A," "none," "unknown," "x," "-". They make your data look more complete than it is:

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

## If you need phone numbers this week

Say you're planning thank-you calls before year end and half the call list has no number. Work on that list and ignore the rest of the database.

**1. Start with the people you'd actually call.** Filter your export to donors who gave in the last two years and whose largest gift is above your call threshold, say $250. For most small organizations that's a few hundred rows, not thousands.

**2. Flag the blanks and the junk.** Blanks aren't the only problem in a phone column. You'll also find "N/A," "0000000000," a number with seven digits and no area code, or an email address typed into the wrong field. Add a helper column that counts the digits and flags anything that isn't a usable US number:

`=IF(E2="","fix",LET(d,TEXTJOIN("",TRUE,IFERROR(MID(E2,SEQUENCE(LEN(E2)),1)*1,"")),IF(OR(LEN(d)=10,AND(LEN(d)=11,LEFT(d,1)="1")),"ok","fix")))`

Here E is the phone column. It marks blanks, strips everything except digits, then checks for 10 digits, or 11 starting with 1. Filter the helper column to "fix." The formula can't spot a well-formed fake like 0000000000 or 555-555-5555, so sort the "ok" rows too and glance at the top and bottom. Older versions of Excel don't have `LET` and `SEQUENCE`; in that case sort the phone column and scan it, since the junk clusters at the top and bottom.

**3. Look where the number probably already is.** In rough order of payoff:

- Your online giving platform's export, because most donation forms ask for a phone number even when it never makes it into the CRM
- Event registration and ticketing exports
- Volunteer sign-up forms
- Scanned checks or reply cards, since many personal checks have a phone number printed on them
- Your board and staff, for the top 25 names

Match on email first, because it's the most reliable key, then on name plus ZIP code. Review each match before you paste it in. There may be two Mary Johnsons in the same ZIP.

**4. Write back what you found.** Update the CRM as well as the call sheet, or you'll be doing this again next December.

If you're done in an hour and still have 40 donors with no number, that's normal. Send those 40 a handwritten note instead.

## Step 2: Decide which gaps matter

Ask what each field is used for:

- **Email:** high value. Email is how most small organizations thank, update and ask cheaply. Fix a 38% gap.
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

Gaps don't stop you from reporting, but they should be visible. "Average gift by appeal" with 24% of gifts uncoded should include an "Unknown" row, not quietly leave those gifts out. "We have email addresses for 62% of active donors" is a useful thing to tell the board.

Quietsense flags blank and filler values like "N/A" during data cleanup, on your own computer. If your data can't answer a question, it tells you so.
