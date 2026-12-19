---
title: Data hygiene checklist before a mailing
description: A step-by-step checklist for cleaning a donor list before a printed appeal or email campaign, so you don't mail the deceased, double up, or ignore opt-outs.
section: Data cleanup
---
The week before a mailing is when data problems become expensive. Every duplicate is a second letter and second postage stamp. Every bad address is a returned envelope. And a few mistakes cost more than money: an appeal sent to someone who died last spring, or to a donor who asked never to be mailed again.

This checklist takes a few hours for a list of a few thousand. Do it on a copy of the export, then make the same fixes in your CRM.

## The checklist

### 1. Pull the right list

- Confirm the selection criteria in writing: who's in, who's out, and why. For example: "All donors who gave in the last 36 months, plus event attendees from 2026, excluding major donors (who get a personal letter)."
- Note the count. If it's very different from last year's equivalent mailing, find out why before going further.

### 2. Remove people who shouldn't get it

- **Do not mail / do not solicit flags.** Filter these out first. Check all the flag fields your CRM uses; there are often several, added at different times.
- **Deceased.** Check your CRM's deceased flag, and ask staff if they know of any recent deaths that haven't been recorded. Your mail house's NCOA processing also flags some.
- **Anonymous donors** who asked not to be listed don't need to be removed from mailings, but make sure they're not in any honor roll printed with the appeal.
- **Recent major donors** being handled personally.
- **People who gave in the last few weeks** may not want an appeal immediately after giving. Many organizations hold back anyone who gave in the last 30 to 60 days.

### 3. Remove duplicates

- Check for matching addresses: sort by cleaned street address and ZIP code, and look for repeats.
- Decide on households: one letter per household, addressed to both, unless they give separately.
- Our guide to [finding duplicate donors](/guides/find-duplicate-donors.html) has the full method.

### 4. Fix names and salutations

- No names in all capitals or all lowercase.
- No "Dear N/A," "Dear Friend Friend" or "Dear ," from blank fields. Filter the salutation field for blanks and fill a default.
- Check couples: "Dear Robert and Linda" rather than "Dear Robert and Linda Chen and Chen."
- Organizations and foundations get an appropriate salutation, not "Dear Smith Family Foundation."

### 5. Check addresses

- ZIP codes are five digits with leading zeros intact.
- No addresses missing a street line, city or state.
- International addresses are in a separate file (postage and formatting differ).
- The mail house will run CASS and NCOA. Ask for the returned file and the list of undeliverable or moved addresses.

### 6. Check personalization fields

If the letter mentions the donor's last gift ("Your gift of $100 last year..."):

- Check that the "last gift" field reflects their last real gift, not an event ticket or an in-kind donation.
- Check for $0 or blank amounts.
- Check that soft credits (DAF gifts, matching gifts) don't produce odd wording.
- Decide what to do for people with no gift history (event attendees, new names). They need a different version.

### 7. Check the ask amounts

If you use ask strings based on previous giving ("Will you give $50, $75, or $100?"):

- Make sure the formula doesn't produce silly numbers, like $1,237.50.
- Cap the top of the string, so a donor whose last gift was a one-time $5,000 isn't asked for $7,500 in a form letter.
- Round to familiar amounts.

### 8. Send a test

- Print five real letters chosen from different segments and read them as the donor would.
- For email, send test messages to colleagues with different email providers and check how they look on a phone.

### 9. Record what you sent

- Add an appeal code to every record in the mailing, in the CRM, so gifts can be tracked back to it.
- Save the final mailing file with the date.

## For email campaigns

Most of the list applies. Add:

- **Unsubscribes and bounces.** Your email platform handles these, but if you're importing a list from the CRM, make sure people who unsubscribed in the email platform aren't re-imported.
- **Consent.** If you have supporters in the EU or UK, check that you have a lawful basis to email them.
- **Typos in addresses.** gmial.com, yaho.com, hotmal.com. Fixing them before sending improves deliverability.

## A worked example

A food bank prepares its 6,200-name year-end mailing:

| Step | Removed or fixed |
|---|---|
| Do not mail / do not solicit | 214 removed |
| Deceased (CRM flag plus staff knowledge) | 31 removed |
| Gave in last 45 days | 388 held back |
| Duplicate addresses merged into households | 297 letters saved |
| Blank or "N/A" salutations fixed | 142 fixed |
| Ask strings capped at $1,000 | 19 fixed |
| **Final mailing** | **5,270 letters** |

At about $1.10 per letter for printing and postage, the duplicate merge alone saved over $300, and the do-not-mail and deceased checks avoided a few very unpleasant phone calls.

Quietsense can run most of the cleanup checks on your own computer: blank and filler values, names in capitals, ZIP codes missing a zero, email typos and likely duplicates. It shows every proposed change and applies only the ones you approve, and every change can be undone.
