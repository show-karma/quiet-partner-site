---
title: Spotting donors who are about to lapse
description: The warning signs in a gift history that a donor is drifting away, how to find those donors in a spreadsheet, and what to do before they're gone.
section: Donor analysis
---
By the time a donor shows up on your LYBUNT report, they've already missed a year. The more useful question is earlier: who is drifting now, while there's still time to do something about it?

Gift histories give off warning signs months before a donor lapses. You don't need predictive software to find them. A gift export and a few spreadsheet columns will do.

## The warning signs

### 1. They're late compared to their own pattern

The strongest signal. A donor who has given every November for six years and hasn't given by mid-December is far more worrying than a donor who gives irregularly. Compare each donor to their own history, not to the average donor.

**How to find it:** For donors with at least three gifts, calculate the average number of days between gifts. Then compare the days since their last gift to that average.

1. In a pivot of the gift export, get for each donor: first gift date, last gift date, number of gifts.
2. Average gap in days: `=(C2-B2)/(D2-1)`, where B is first gift, C is last gift, D is gift count.
3. Days since last gift: `=TODAY()-C2`.
4. Overdue ratio: `=E2/F2`, days since last gift divided by average gap.

A ratio above 1.5 means they're well past their usual time. Above 2 is a real concern.

### 2. Their gifts are getting smaller

A donor who went from $500 to $250 to $100 over three years is telling you something, even though they're technically "retained" every year.

**How to find it:** In a pivot with donors in rows and years in columns, compare the last two full years: `=IF(AND(F2>0,G2>0),G2/F2,"")`. Flag anyone below 0.6, meaning they gave 40% or more less than the year before.

### 3. Their monthly gift stopped

Recurring donors rarely decide to stop. More often a card expires or gets replaced after fraud, and the gift silently fails. If your payment processor or CRM shows failed or ended recurring gifts, that list is the most urgent of all. These donors haven't decided anything yet; they just need a working card.

**How to find it:** Filter recurring donors whose last gift is more than 45 days ago (for monthly gifts).

### 4. They stopped opening or attending

If you have email engagement or event attendance data, a donor who used to open every newsletter and hasn't opened one in six months is cooling. This is weaker than the gift signals, because email tracking is unreliable, but it adds to the picture.

### 5. Something changed on your side

Their contact person left your organization. The program they supported ended. You moved from a personal thank-you call to a form letter. These don't show up in the data, but they often explain the drift.

## Putting it together

Sort the donors who show any of the first three signs by how much they gave last year. A worked example from a mid-sized animal shelter, run in mid-October:

| Signal | Donors | Their giving last year |
|---|---|---|
| Overdue (ratio above 1.5), 3+ gifts | 214 | $61,400 |
| Gift dropped 40% or more | 158 | $38,900 |
| Recurring gift stopped | 37 | $9,250 |
| Any of the above (some overlap) | 361 | $96,800 |

Total giving last year was about $520,000, so these 361 donors represent nearly a fifth of it. That's not a list to send a form letter to. It's a list to split up:

- **Top 25 by giving:** a personal call or handwritten note from the ED or development director in the next two weeks. Not an ask. A thank-you and an update.
- **Recurring donors with stopped gifts:** an email and, if possible, a phone call explaining their gift didn't go through and how to update the card. Make updating it take under a minute.
- **The rest:** a specific, warm touch before the year-end appeal. Show what their past gifts did.

## What works when you reach out

- **Thank before you ask.** A drifting donor often feels unappreciated. The first contact should be about them, not the appeal.
- **Be specific.** "Your gifts over the past five years helped us take in more than 200 cats" lands. "We value your support" doesn't.
- **Ask for feedback.** "We noticed we haven't heard from you this year, and wanted to make sure we're keeping you informed in the way you prefer." Some will tell you they moved, retired, or had a bad experience. All useful.
- **Don't guilt them.** Never mention that they haven't given.

## Make it a routine

Run the check quarterly, and always in September or October so you can act before year-end. Keep a simple log of who was contacted and what happened. After a year you'll know which signals actually predict lapsing for your donors, which matters more than any general rule.

Quietsense can answer these questions directly from your export, on your own computer: "donors who gave every year from 2021 to 2025 but haven't given in 2026," or "donors whose 2025 total was less than half of 2024." Follow-up questions like "only those who gave over $250" refine the list without rebuilding formulas.
