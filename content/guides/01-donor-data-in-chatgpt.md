---
title: Is it safe to put donor data into ChatGPT?
description: What happens to a donor list you upload to ChatGPT, and how to get the same answers without uploading names.
section: AI basics
---
Usually not. If you're on a free or Plus account, don't upload a full donor export with names, addresses and gift history. You can't take it back afterward, and your privacy policy may well say you wouldn't do it. On an organization plan it's less risky, but the policy question is the same.

## What happens when you upload a file

When you drop a spreadsheet into ChatGPT, the file goes to OpenAI's servers. The model reads it there, not on your laptop. The same goes for Claude, Gemini and Copilot. What OpenAI may do with the file after that depends on your plan:

- **Free and Plus accounts.** By default, OpenAI may use your conversations to train its models. You can turn this off in Settings under Data Controls, or use a Temporary Chat. OpenAI explains this on its page about [how your data is used to improve model performance](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/).
- **Business (formerly Team) and Enterprise.** OpenAI says it does not train on business data by default, and offers a data processing agreement. See its [enterprise privacy page](https://openai.com/enterprise-privacy/).

Turn training off if it's on. OpenAI still keeps conversations for a period, for abuse monitoring and legal reasons. And if the account is a staff member's own, your organization has no control over it.

The rules for Claude are a little different. See [Is it safe to put donor data into Claude?](/guides/donor-data-in-claude.html)

## What did you promise donors?

Open your website's privacy policy and read the section about donor information. Many nonprofit privacy policies include a line like "we do not share your personal information with third parties except as needed to process your gift." Some say donor information is only used by staff. If yours says something like that, uploading the donor file to a consumer AI tool is hard to square with it, whatever OpenAI's settings are.

Then check:

1. **Your CRM or database agreement.** Some vendors restrict exporting data to other services.
2. **Grant agreements.** Government and some foundation grants carry data rules, especially for client or program data.
3. **Your board.** If there's no AI policy yet, a staff member shouldn't have to decide this alone.

If you're in the UK or EU, donor data falls under GDPR, and sending it to a US service needs a lawful basis and proper safeguards. If you work with health information in the US, HIPAA rules are much stricter than anything here. We have separate guides on [GDPR](/guides/gdpr-and-ai-for-small-charities.html) and [HIPAA](/guides/hipaa-ai-and-social-service-nonprofits.html).

## Which fields are risky

| Field | Risk if it leaks or is misused |
|---|---|
| Name, email, home address | High. This identifies people. |
| Gift amounts and dates tied to a name | High. Giving history is personal and sometimes sensitive. |
| Notes field | Often the highest. Staff write things like health updates, family situations or "going through a divorce." |
| Gift amounts and dates with an ID number only | Lower, as long as the ID can't be looked up outside your system. |
| Totals by month, fund or campaign | Low. No individuals. |

Most of the options below work by getting you from the top of that table to the bottom.

## Safer ways to get the same answer

### 1. Remove the people before you upload

Most questions about donor data don't need names. "What was our retention rate last year?" or "Which appeal brought in the most first-time donors?" can be answered from donor ID, gift date, amount and appeal.

Before uploading:

1. Make a copy of the export. Never edit the original.
2. Delete name, email, phone, street address and the notes column.
3. Replace the donor ID with a new number if your IDs appear on receipts or in emails. A simple way in Excel: add a column with `=ROW()-1`, then delete the original ID column.
4. Keep city or ZIP only if you need it for the question, and consider trimming ZIP codes to the first three digits.

Someone who knows your town could still work out who gave $50,000 on a particular date, so look for gifts like that and take them out too.

### 2. Upload totals

For a question about trends, the AI doesn't need individual records. A pivot table of giving by month and fund, pasted as text, is enough for ChatGPT to help you write the board summary or spot a pattern.

### 3. Use a tool that runs on your own computer

Some AI models are small enough to run on an office computer. The app reads the file from your hard drive and works out the answer there, so nothing is uploaded. We make one of these, Quietsense, for nonprofits whose policy says donor data stays in-house. There are free ones too. Our [comparison of private AI tools](/guides/private-ai-tools-for-nonprofits.html) covers them, and [AI tools for analyzing donor data](/guides/ai-tools-for-donor-data-analysis.html) compares them with the cloud options.

You'll need a fairly recent computer. The models are also smaller than the ones behind ChatGPT. They can count and compare your records, but ChatGPT is the better writer.

## Before anyone uploads

- Does the file contain names, contact details or notes? If yes, remove them or stop.
- Is the person using a personal ChatGPT account? If yes, use an organization account or a different approach.
- Is training turned off, or is this a Business or Enterprise plan?
- Does your privacy policy allow sharing donor data with service providers like this?
- Would you be comfortable telling a major donor exactly what you uploaded?

## What to tell staff

Someone on your staff has probably uploaded something already, with a deadline and good intentions. If you ban AI they'll keep using it and stop mentioning it. Tell them instead that summaries and de-identified files are fine in approved tools, that raw donor and client records aren't, and which tool to use when they need the real data. Our [AI policy template](/guides/nonprofit-ai-policy.html) has wording for this.
