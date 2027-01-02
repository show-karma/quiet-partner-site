---
title: Is it safe to put donor data into Claude?
description: What Anthropic does with an uploaded file on each Claude plan, and what to take out of a donor export first.
section: AI basics
---
Not on a personal account. On an organization's Team plan Anthropic won't train on the file by default, but it still leaves your office, and your privacy policy may not allow that.

## What happens to an uploaded file

When you attach a spreadsheet to a Claude conversation, it is sent to Anthropic's servers and read there. Claude does not run on your computer, even in the desktop app. What Anthropic may do with it after that depends on the plan.

## Personal plans: Free, Pro and Max

Since late 2025, people on Claude's personal plans choose whether their conversations can be used to train future models. Anthropic describes this in its [update to the consumer terms](https://anthropic.com/news/updates-to-our-consumer-terms):

- If you **allow** training, conversations can be kept for up to five years.
- If you **don't allow** it, Anthropic keeps conversations for 30 days on its systems, with longer periods possible for content flagged for safety review.
- The setting is under Settings, Privacy, and can be changed at any time. It applies to new and resumed chats.

A lot of people clicked through that prompt without reading it. If anyone uses a personal Claude account for work, ask them to check the setting.

Even with training off, a personal account belongs to the person, not the organization. If they leave, their chat history (and anything uploaded in it) leaves with them, and you have no way to delete it.

## Organization plans: Team and Enterprise

Anthropic's business products, which it calls Claude for Work, are excluded from those consumer terms. Anthropic does not train models on Team or Enterprise conversations by default, an admin controls the workspace, and Enterprise adds custom data retention controls.

For nonprofits, Anthropic runs a [Claude for Nonprofits](https://claude.com/nonprofits) program. Eligible organizations (registered 501(c)(3)s and international equivalents, among others) can get the Team plan at a steep discount, verified through Goodstack. Anthropic lists $8 per user per month at the time of writing, with a lower price for organizations in low- and middle-income countries and a two-seat minimum. Prices change, so check the page for the current figure.

If your staff are going to use Claude for anything involving donors, an organization Team plan is much safer than a handful of personal accounts, and at that price most offices can afford one.

## Your privacy policy still applies

A Team plan doesn't change what you told donors. If it says donor information is used only by your staff, or not shared with third parties except to process gifts, uploading the full donor file to any cloud AI service is still hard to justify, whether that's Claude, ChatGPT or Gemini.

Also check:

- **Your CRM's terms.** Claude for Nonprofits includes connectors to tools like Blackbaud and Candid. A connector means Claude can read data from that system directly. Make sure whoever turns one on knows exactly which records it can reach.
- **Funder and grant rules**, especially for client or program data.
- **Where your donors live.** For UK and EU supporters, GDPR applies, and sending their data to a US service needs a lawful basis and a data processing agreement.

## What to remove before uploading anything

Most questions don't need names, so before you upload a donor file to any cloud tool:

1. Work on a copy, never the original export.
2. Delete names, emails, phone numbers and street addresses.
3. Delete the notes or comments column. This is where staff record health news, family situations and other things donors would never expect to see outside your office.
4. Replace donor IDs with new sequential numbers if your IDs appear on receipts or emails.
5. Keep only the columns the question needs: usually date, amount, fund or appeal, and a donor number.

"Which appeal brought in the most first-time donors last year?" works just as well on a file with no names in it.

## When you need to work with the real records

Some jobs do need identifiable data: finding duplicate records, building a call list of lapsed major donors, checking who gave to a specific campaign. For those, a cloud tool is the wrong place regardless of plan.

Use your CRM's own reports, a spreadsheet, or an AI model that runs on your own computer. Quietsense is one of those. It answers questions about donor, program and survey files without sending them anywhere. It won't write your newsletter, so you'd probably still want Claude for that.

## How to split the work

- **Claude Team (or ChatGPT Business) for writing and thinking work:** drafting appeals, summarizing reports, preparing for meetings, working with de-identified or summary data.
- **Your CRM or a local tool for anything with donor or client names in it.**
- **A one-page AI policy** that says which is which.
