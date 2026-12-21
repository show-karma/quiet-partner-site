---
title: Is it safe to put donor data into ChatGPT?
description: What actually happens to a donor list you upload to ChatGPT, what your privacy policy probably promised, and safer ways to get the same answers.
section: AI basics
---
Short answer: it depends on which version of ChatGPT you use, what your privacy policy told donors, and what is in the file. For most small nonprofits on a free or Plus account, uploading a full donor export with names, addresses and gift history is a bad idea. Not because something terrible will definitely happen, but because you can't take it back, and you probably told donors you wouldn't do it.

Here is how to think it through, and what to do instead when you still need the analysis.

## What happens when you upload a file

When you drop a spreadsheet into ChatGPT, the file goes to OpenAI's servers. The model reads it there, not on your laptop. That's true of every cloud AI tool, including Claude, Gemini and Copilot. The question isn't whether the data leaves your organization. It does. The question is what the company is allowed to do with it once it has it.

For OpenAI, that depends on your plan:

- **Free and Plus accounts.** By default, OpenAI may use your conversations to train its models. You can turn this off in Settings under Data Controls, or use a Temporary Chat. OpenAI explains this on its page about [how your data is used to improve model performance](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/).
- **Business (formerly Team) and Enterprise.** OpenAI says it does not train on business data by default, and offers a data processing agreement. See its [enterprise privacy page](https://openai.com/enterprise-privacy/).

Turning off training is worth doing, but it isn't the same as the data never being stored. Conversations are still kept on OpenAI's systems for some period, for abuse monitoring and legal reasons, and a staff member's personal account is outside your organization's control entirely.

If your team uses Claude instead, the rules are different in the details. We cover them in [Is it safe to put donor data into Claude?](/guides/donor-data-in-claude.html)

## The question most people skip: what did you promise?

Open your website's privacy policy and read the section about donor information. Many nonprofit privacy policies include a line like "we do not share your personal information with third parties except as needed to process your gift." Some say donor information is only used by staff. If yours says something like that, uploading the donor file to a consumer AI tool is hard to square with it, whatever OpenAI's settings are.

Then check three more places:

1. **Your CRM or database agreement.** Some vendors restrict exporting data to other services.
2. **Grant agreements.** Government and some foundation grants carry data rules, especially for client or program data.
3. **Your board.** A growing number of boards have adopted an AI policy. If yours hasn't, the person asking "can I upload this?" shouldn't be the one deciding alone.

If you're in the UK or EU, donor data falls under GDPR, and sending it to a US service needs a lawful basis and proper safeguards. If you work with health information in the US, HIPAA rules are much stricter than anything here. We cover both in separate guides.

## Not all donor data carries the same risk

It helps to sort what's in the export before deciding.

| Field | Risk if it leaks or is misused |
|---|---|
| Name, email, home address | High. This identifies people. |
| Gift amounts and dates tied to a name | High. Giving history is personal and sometimes sensitive. |
| Notes field | Often the highest. Staff write things like health updates, family situations or "going through a divorce." |
| Gift amounts and dates with an ID number only | Lower, as long as the ID can't be looked up outside your system. |
| Totals by month, fund or campaign | Low. No individuals. |

That last row is the key to the safe options below.

## Three safer ways to get the same answer

### 1. Remove the people before you upload

Most questions about donor data don't need names. "What was our retention rate last year?" or "Which appeal brought in the most first-time donors?" can be answered from donor ID, gift date, amount and appeal.

Before uploading:

1. Make a copy of the export. Never edit the original.
2. Delete name, email, phone, street address and the notes column.
3. Replace the donor ID with a new number if your IDs appear on receipts or in emails. A simple way in Excel: add a column with `=ROW()-1`, then delete the original ID column.
4. Keep city or ZIP only if you need it for the question, and consider trimming ZIP codes to the first three digits.

This is called de-identifying, and it isn't perfect. A donor who gave $50,000 on one date in a small town can still be recognized. But it removes most of the risk for most questions.

### 2. Summarize first, ask second

If the question is about trends, give the AI totals, not records. A pivot table of giving by month and fund, pasted as text, is enough for ChatGPT to help you write the board summary or spot a pattern. It never sees a single donor.

### 3. Use a tool that runs on your own computer

The alternative is an AI model that runs locally, on the machine in front of you. The file is read from your hard drive and the answer is produced there. Nothing is uploaded, so the questions about training, retention and third parties don't come up. This is the approach Quietsense takes, and it's the reason we built it: plenty of nonprofits have the data and the questions, but a policy that says the data stays in-house. Free local apps exist too; our [comparison of private AI tools](/guides/private-ai-tools-for-nonprofits.html) covers them, and [AI tools for analyzing donor data](/guides/ai-tools-for-donor-data-analysis.html) lays out every route side by side.

Local tools have trade-offs. They need a reasonably recent computer, the models are smaller than the ones behind ChatGPT, and they're better at specific jobs (counting, comparing, summarizing your own data) than at open-ended writing.

## A quick checklist before anyone uploads

- Does the file contain names, contact details or notes? If yes, remove them or stop.
- Is the person using a personal ChatGPT account? If yes, use an organization account or a different approach.
- Is training turned off, or is this a Business or Enterprise plan?
- Does your privacy policy allow sharing donor data with service providers like this?
- Would you be comfortable telling a major donor exactly what you uploaded?

That last question tends to settle it. If the honest answer is "I'd rather they didn't know," that's your answer.

## What to tell staff

Staff are often already doing this, usually with good intentions and a deadline. Banning AI outright tends to push it out of sight. A clearer rule works better: summaries and de-identified files are fine in approved tools, raw donor and client records are not, and here is the tool to use when you need to work with the real data. Writing that down is the start of an AI policy, which is the subject of its own guide.
