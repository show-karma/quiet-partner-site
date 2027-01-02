---
title: Getting first-time donors to a second gift
description: How to work out how many first-time donors give again, and what to send them in the first 90 days.
section: Donor analysis
---
Only about one in five first-time donors in the US gives again the following year. Once someone has given twice, they're far more likely to keep giving, and Fundraising Effectiveness Project data shows retention rising with each gift after that. So if you can change only one thing this year, change what happens in the 90 days after a first gift.

## Measure it first

**Second-gift rate:** of donors whose first-ever gift was in a given period, what share made a second gift within 12 months?

From a gift export (donor ID, date, amount):

1. Find each donor's first gift date: a pivot with Donor ID in rows and Min of Date in values.
2. Find each donor's second gift date. In Excel 365: `=IFERROR(SMALL(FILTER(Gifts!B:B,Gifts!A:A=A2),2),"")`, where Gifts column A is donor ID and B is date.
3. Days to second gift: `=IF(C2="","",C2-B2)`.
4. Second-gift rate for donors who first gave in 2025: count of those with a second gift within 365 days, divided by count of all 2025 first-time donors.

Also look at how long the second gift took. If most second gifts come 11 to 12 months later, at the next year-end appeal, that's probably because nobody asked them sooner.

## An example

Say an arts education nonprofit had 412 first-time donors in 2025. Within 12 months of their first gift:

| Where the first gift came from | First-time donors | Made a second gift | Rate |
|---|---|---|---|
| Year-end mail appeal | 96 | 31 | 32% |
| Giving Tuesday email | 142 | 19 | 13% |
| Spring gala (gift on top of ticket) | 58 | 17 | 29% |
| Peer-to-peer (friend's fundraiser) | 116 | 9 | 8% |
| **All** | **412** | **76** | **18%** |

The overall 18% is close to the sector norm. Mail and gala donors did better than that, and Giving Tuesday and peer-to-peer donors did much worse. Many of them were giving because a friend asked, and may not know what the organization does. Write their welcome as if they'd never heard of you.

## A 90-day plan for new donors

### Day 1 to 2: a real thank-you

Have a person sign it, mention the gift and what it does, and don't ask for anything. For gifts over a threshold you set, a phone call from a board member or the ED.

### Week 2: welcome

An email or letter that introduces the organization. Who you are, one story, how to get involved, what they'll hear from you. For peer-to-peer and Giving Tuesday donors, don't skip this one.

### Week 4 to 6: show the impact

A short update on what their gift (or gifts like it) made possible. A photo, a name (with permission), a number. Still no ask.

### Week 6 to 8: invite

Something low-commitment: a tour, a volunteer shift, an online event, a survey asking why they gave.

### Day 60 to 90: the second ask

A specific, modest ask tied to something concrete. "Will you join 40 other neighbors in funding next month's summer reading kits?" Offer monthly giving as an option. Many organizations find their best monthly donors come from new donors asked early.

## Things that hurt second-gift rates

- **Slow or generic thank-yous.** A form receipt three weeks later isn't a thank-you.
- **Asking again immediately.** An appeal the week after the first gift, with no thank-you in between, puts people off.
- **Silence until next year.** A donor who hears nothing for eleven months may not remember giving.
- **Treating every new donor the same.** Someone who gave $500 by check and someone who gave $10 on a friend's birthday fundraiser need different follow-up.

## Track it every quarter

Once a quarter, pull the list of first-time donors from three to six months ago and check how many have given again. You'll spot a problem months before it reaches your annual retention number. In Quietsense, which reads the gift export on your own computer, you'd ask for "donors whose first gift was between April and June who haven't given a second time."
