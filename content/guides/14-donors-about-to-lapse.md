---
title: Spotting donors who are about to lapse
description: How to find donors who are late, giving less or whose monthly gift has stopped, and what to say to them before year end.
section: Donor analysis
---
A donor who is about to lapse usually shows it in their gift history first. They're later than usual, or they gave less last time, or a monthly gift stopped and nobody noticed. You can find all three with a gift export and a few spreadsheet columns.

## The warning signs

### 1. They're late compared to their own pattern

This is the strongest signal. A donor who has given every November for six years and hasn't given by mid-December is far more worrying than a donor who gives irregularly. So compare each donor with their own history.

**How to find it:** For donors with at least three gifts, calculate the average number of days between gifts. Then compare the days since their last gift to that average.

1. In a pivot of the gift export, get for each donor: first gift date, last gift date, number of gifts.
2. Average gap in days: `=(C2-B2)/(D2-1)`, where B is first gift, C is last gift, D is gift count.
3. Days since last gift: `=TODAY()-C2`.
4. Overdue ratio: `=E2/F2`, days since last gift divided by average gap.

A ratio above 1.5 means they're well past their usual time. Above 2 is a real concern.

### 2. Their gifts are getting smaller

A donor who went from $500 to $250 to $100 over three years counts as retained every year, so your retention report won't flag them.

**How to find it:** In a pivot with donors in rows and years in columns, compare the last two full years: `=IF(AND(F2>0,G2>0),G2/F2,"")`. Flag anyone below 0.6, meaning they gave 40% or more less than the year before.

### 3. Their monthly gift stopped

Recurring donors rarely decide to stop. More often a card expires or gets replaced after fraud, and the gift fails without anyone telling them. If your payment processor or CRM can list failed or ended recurring gifts, start with that list. Most of these people would keep giving if they knew.

**How to find it:** Filter recurring donors whose last gift is more than 45 days ago (for monthly gifts).

### 4. They stopped opening or attending

If you have email engagement or event attendance data, a donor who used to open every newsletter and hasn't opened one in six months may be losing interest. Email tracking is unreliable, so give this less weight than the gift signals.

### 5. Something changed on your side

Their contact person left your organization. The program they supported ended. You moved from a personal thank-you call to a form letter. None of this is in the export, so ask staff.

## Putting it together

Sort the donors who show any of the first three signs by how much they gave last year. Here's an invented example for an animal shelter in mid-October:

| Signal | Donors | Their giving last year |
|---|---|---|
| Overdue (ratio above 1.5), 3+ gifts | 214 | $61,400 |
| Gift dropped 40% or more | 158 | $38,900 |
| Recurring gift stopped | 37 | $9,250 |
| Any of the above (some overlap) | 361 | $96,800 |

Total giving last year was about $520,000, so these 361 donors gave nearly a fifth of it. Contact them in three groups:

- **Top 25 by giving:** a personal call or handwritten note from the ED or development director in the next two weeks. Thank them and give them an update. Don't ask for money yet.
- **Recurring donors with stopped gifts:** an email and, if possible, a phone call explaining their gift didn't go through and how to update the card. Make updating it take under a minute.
- **The rest:** a specific, warm touch before the year-end appeal. Show what their past gifts did.

## What to say

- **Thank before you ask.** Make the first contact a thank-you.
- **Be specific.** "Your gifts over the past five years helped us take in more than 200 cats" is better than "We value your support."
- **Ask for feedback.** "We noticed we haven't heard from you this year, and wanted to make sure we're keeping you informed in the way you prefer." Some will tell you they moved or had a bad experience.
- **Don't guilt them.** Never mention that they haven't given.

## Make it a routine

Run the check quarterly, and always in September or October so you can act before year-end. Keep a simple log of who was contacted and what happened. After a year you'll know which of these signals hold up for your donors.

You can also ask Quietsense, which works from your export on your own computer: "donors who gave every year from 2021 to 2025 but haven't given in 2026," or "donors whose 2025 total was less than half of 2024."
