---
title: Getting first-time donors to a second gift
description: Why the second gift matters more than any other, how to measure your conversion rate, and a simple 90-day plan for new donors.
section: Donor analysis
---
Across the US nonprofit sector, only about one in five first-time donors gives again the following year. Donors who have given two or more times are far more likely to keep giving. Fundraising Effectiveness Project data shows retention climbing steadily with each additional gift.

That makes the second gift the single most important moment in a donor relationship. If a small nonprofit could change only one thing about its fundraising, improving how first-time donors are treated in their first few months would be a strong candidate.

## Measure it first

Before changing anything, find out where you stand.

**Second-gift rate:** of donors whose first-ever gift was in a given period, what share made a second gift within 12 months?

From a gift export (donor ID, date, amount):

1. Find each donor's first gift date: a pivot with Donor ID in rows and Min of Date in values.
2. Find each donor's second gift date. In Excel 365: `=IFERROR(SMALL(FILTER(Gifts!B:B,Gifts!A:A=A2),2),"")`, where Gifts column A is donor ID and B is date.
3. Days to second gift: `=IF(C2="","",C2-B2)`.
4. Second-gift rate for donors who first gave in 2025: count of those with a second gift within 365 days, divided by count of all 2025 first-time donors.

Also look at how long the second gift took. If most second gifts come 11 to 12 months later, at the next year-end appeal, your new donors are waiting to be asked once a year. There's room to do better.

## A worked example

A small arts education nonprofit acquired 412 first-time donors in 2025. Within 12 months of their first gift:

| Where the first gift came from | First-time donors | Made a second gift | Rate |
|---|---|---|---|
| Year-end mail appeal | 96 | 31 | 32% |
| Giving Tuesday email | 142 | 19 | 13% |
| Spring gala (gift on top of ticket) | 58 | 17 | 29% |
| Peer-to-peer (friend's fundraiser) | 116 | 9 | 8% |
| **All** | **412** | **76** | **18%** |

The overall 18% is close to the sector norm, but the sources differ a lot. Mail and event donors came back at decent rates. Giving Tuesday and peer-to-peer donors mostly didn't; many gave to a friend or a moment, not to the organization. Those two groups need a different welcome, one that introduces the organization as if they'd never heard of it, because many hadn't.

## A 90-day plan for new donors

None of this is complicated. It's mostly about doing it consistently.

### Day 1 to 2: a real thank-you

Fast, specific, signed by a person. Mention the gift and what it does. No ask. For gifts over a threshold you set, a phone call from a board member or the ED.

### Week 2: welcome

An email or letter that introduces the organization. Who you are, one story, how to get involved, what they'll hear from you. For peer-to-peer and Giving Tuesday donors, this is the most important message you send.

### Week 4 to 6: show the impact

A short update on what their gift (or gifts like it) made possible. A photo, a name (with permission), a number. Still no ask.

### Week 6 to 8: invite

Something low-commitment: a tour, a volunteer shift, an online event, a survey asking why they gave. People who engage beyond giving are much more likely to give again.

### Day 60 to 90: the second ask

A specific, modest ask tied to something concrete. "Will you join 40 other neighbors in funding next month's summer reading kits?" Offer monthly giving as an option. Many organizations find their best monthly donors come from new donors asked early.

## Things that hurt second-gift rates

- **Slow or generic thank-yous.** A form receipt three weeks later tells the donor their gift was processed, not appreciated.
- **Asking again immediately.** An appeal the week after the first gift, with no thank-you in between, feels transactional.
- **Silence until next year.** A donor who hears nothing for eleven months has forgotten why they gave.
- **Treating every new donor the same.** Someone who gave $500 by check and someone who gave $10 on a friend's birthday fundraiser need different follow-up.

## Track it every quarter

Once a quarter, pull the list of first-time donors from three to six months ago and check how many have given again. It's an early warning that shows up long before your annual retention number. Quietsense can answer this directly from your gift export on your own computer: "donors whose first gift was between April and June who haven't given a second time," with follow-ups like "by appeal" or "only those who gave $100 or more."
