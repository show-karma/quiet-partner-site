---
title: "What an AI donor score actually tells a fundraiser"
description: What the scores from donor software and wealth screening really measure, what they're built from, how to test one against your own results, and when to ignore it.
section: Donor analysis
---
More donor databases now put a number next to each name: a likelihood score, a capacity rating, an "engagement" grade, a star for likely major donors. Vendors call them AI scores or predictive scores. They can be useful. They can also send a small development team to call the wrong 50 people.

This guide explains what those numbers usually mean and how to check whether yours is worth trusting.

## Three different things called a "score"

Most scores fall into one of three types, and vendors don't always say which one you're looking at.

| Type | The question it answers | What it's usually built from |
|---|---|---|
| Likelihood to give | Will this person give again, or give soon? | Your own giving history: how recently, how often, how much, plus email and event activity |
| Capacity | How much could this person give if they wanted to? | Outside data: property values, business ownership, stock holdings, political and charitable gifts on public record |
| Affinity or engagement | How connected is this person to you? | Your records: years of giving, volunteering, event attendance, opens and clicks |

A likelihood score tells you who's warm. A capacity score tells you who's wealthy. Neither tells you both. Someone with huge capacity and no connection to your work is a stranger with money, not a prospect.

## What's inside a likelihood score

Most likelihood scores, whatever they're called, lean heavily on the same three facts a fundraiser would look at by hand: how recently someone gave, how often, and how much. That's RFM, which our [RFM guide](/guides/rfm-analysis-for-nonprofits.html) covers. A machine learning model can weigh these more finely and add other signals, like email engagement or a change in giving pattern, but recency and frequency usually do most of the work.

That's worth knowing for two reasons. First, a simple RFM segment you build yourself often ranks donors nearly as well as a paid score. Second, if the score mostly restates recency, it will rank your last-month donors highly. You already knew to thank them.

## What's inside a capacity score

Capacity scores come from wealth screening: matching your donors' names and addresses against outside databases. They estimate what a person could give, typically as a range. They're useful for spotting a modest donor who may be capable of much more.

Watch for three problems:

- **Bad matches.** A common name at a shared address can pick up someone else's wealth. Check the details behind any high rating before you act on it.
- **Household confusion.** Property and business data often belong to a household, while your record is one person.
- **Privacy.** Screening sends your donor list to a third party. Check what your [donor privacy policy](/guides/donor-privacy-policy.html) says before you do it, and delete the results you don't use.

## How to test a score against your own results

You don't have to take a vendor's word for it. If your system kept last year's scores, or you can export this year's, check them against what donors actually did.

1. Export every donor with their score as of a past date, say January 1 last year, and whether they gave in the 12 months after.
2. Sort by score and split the list into five equal groups, highest to lowest.
3. For each group, work out the share who gave.

A worked example with 2,000 donors, 400 per group:

| Score group | Donors | Gave in next 12 months | Response rate |
|---|---|---|---|
| Top 20% | 400 | 248 | 62% |
| Next 20% | 400 | 164 | 41% |
| Middle 20% | 400 | 112 | 28% |
| Next 20% | 400 | 60 | 15% |
| Bottom 20% | 400 | 28 | 7% |
| All donors | 2,000 | 612 | 30.6% |

The top group gave at 62%, about twice the overall rate of 30.6%. That ratio is called lift, and here it's 2.0. Each group also gives less than the one above it. That's what a useful score looks like.

A score that isn't helping looks flat. The top group might give at 35% against an average of 30%, or the middle groups might be out of order. If that's what you find, your time is better spent on a simple segment such as "gave in each of the last three years."

Then run the same table for your own RFM segments. If they do about as well, you've learned what the score is really measuring.

## When to ignore the score

- **For your top 50 donors.** You know more than the model does. Someone who gave $5,000 after a site visit is a relationship, not a score.
- **For new donors.** With one gift on record, there's too little history for a likelihood score to mean much. Every first-time donor needs the same good welcome regardless of score.
- **When the reason is missing.** If the software can't tell you why someone scored high, check the gift history before you act.
- **When it conflicts with what staff know.** A board member's spouse with a low score is still a board member's spouse.

## Using a score well

Use the score to decide where to look first, not who to call. A good routine:

1. Pull the top 10% by likelihood, and filter out anyone already in a personal relationship with staff.
2. Read each record for 30 seconds. Look at recent gifts, notes and events.
3. Pick the 20 or 30 where the score and the record agree, and plan a call or note.
4. Record what happened, so next year you can run the test above on your own results.

## Doing it without buying a score

If your software doesn't include scores, or you don't trust the ones it has, a spreadsheet gets you most of the way. Score each donor 1 to 5 on recency, frequency and amount, add them up, and sort. Our [major gift prospects guide](/guides/find-major-gift-prospects.html) walks through a version of this.

Quietsense can build these segments from a donor export and answer questions like "what share of last year's top group gave again?" from your own history. It works on your computer, so the donor list isn't uploaded to anyone.
