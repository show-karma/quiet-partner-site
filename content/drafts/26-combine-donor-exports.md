---
title: Combining donor exports from your CRM, payment processor and spreadsheets
description: How to bring gifts from several systems into one clean file for analysis, match donors across them, and avoid double counting.
section: Data cleanup
---
Small nonprofits rarely have all their giving in one place. Checks are in the CRM. Online gifts are in Stripe, PayPal or a giving platform. Event revenue is in a ticketing tool. Grants are in the accounting system. A board member keeps a spreadsheet of major donor pledges. To answer simple questions like "how much did our top 50 donors give last year?" you need all of it in one file.

Here's how to combine them without double counting or losing anyone.

## Step 1: List every source and what's in it

Before exporting anything, write down each system and what it holds:

| Source | What it records | Also in the CRM? |
|---|---|---|
| CRM (e.g. Little Green Light, Bloomerang) | Checks, some online gifts, donor records | n/a |
| Online giving platform | Online one-time and recurring gifts | Some synced, some not |
| PayPal | Gifts through the PayPal button on the old site | No |
| Event ticketing | Gala tickets and sponsorships | Sponsorships only |
| Spreadsheet | Major donor pledges and DAF gifts | Partly |

The last column is the most important. Any source that partly syncs to the CRM is a double counting risk.

## Step 2: Export with the same columns

From each source, export gifts for the same period with at least:

- Gift date
- Amount
- Donor name
- Email
- Address (or at least ZIP code)
- A transaction or gift ID
- Payment method or source

Then line the columns up. Make one master sheet with the same column headings, and paste each source underneath the last, adding a **Source** column so you know where each row came from.

Watch for:

- **Different date formats.** A UK-based processor may export day/month. Convert everything to real Excel dates.
- **Fees.** Some processors export gross amounts, some net of fees. Use gross for fundraising analysis, and be consistent.
- **Refunds and chargebacks,** which may appear as negative rows or a status column. Remove refunded gifts.
- **Recurring gifts,** which appear as one row per charge. That's correct; keep them.

## Step 3: Remove gifts that appear twice

If your giving platform syncs to the CRM, the same gift may appear in both exports. Match on transaction ID if the CRM stores it. If not, match on date, amount and email:

`=COUNTIFS(Date:Date,B2,Amount:Amount,C2,Email:Email,E2)`

Any row where this is 2 or more is a likely duplicate. Check a handful by hand, then keep the CRM version (it's usually better linked to the donor record) and delete the other.

Be careful with genuine repeats: a donor who gives $25 twice on the same day through two different campaigns. Rare, but it happens. A matching transaction ID is the only certain test.

## Step 4: Give every donor one ID

This is the harder part. The same person may be "Bob Smith, bob@gmail.com" in PayPal and "Robert J. Smith, 45 Elm St" in the CRM.

1. Start with the CRM donor IDs. Every row that came from the CRM already has one.
2. For other sources, look up the CRM ID by email: `=XLOOKUP(LOWER(TRIM(E2)), LOWER(TRIM(CRM!E:E)), CRM!A:A, "")`.
3. For rows still without an ID, try last name plus ZIP code.
4. For what's left, review by hand. Some will be genuinely new donors who were never entered in the CRM. Give them new IDs and add them to the CRM afterward.

Our guide to [finding duplicate donors](/guides/find-duplicate-donors.html) covers the matching rules in more detail.

## Step 5: Decide what counts

Not everything that came in is a "gift" for fundraising analysis. Decide, write down, and apply consistently:

- **Event tickets:** usually excluded, or only the portion above fair market value
- **Sponsorships:** often counted separately from individual giving
- **Grants:** usually reported separately from individual donors
- **Pledges:** count when paid, not when promised, for cash analysis
- **In-kind gifts:** usually excluded from dollar totals
- **DAF and employer matching gifts:** credit to the individual who recommended them (a "soft credit") for relationship purposes, but don't count the dollars twice

Add a **Type** column so you can filter rather than delete.

## Step 6: Check against the books

Before trusting the combined file, compare its total for the year against your accounting system's contribution revenue. They won't match exactly (timing, pledges, in-kind), but you should be able to explain the difference. If the combined file is much higher, you probably still have duplicates. If it's much lower, you've missed a source.

## A worked example

A small museum combines four sources for calendar 2026:

| Source | Rows | Amount |
|---|---|---|
| CRM | 1,812 | $286,400 |
| Online giving platform | 1,140 | $71,250 |
| PayPal | 96 | $6,820 |
| Major gifts spreadsheet | 18 | $52,000 |
| **Raw total** | **3,066** | **$416,470** |
| Duplicates removed (platform gifts already synced to CRM) | −904 | −$55,980 |
| Major gifts already in CRM | −11 | −$31,000 |
| **Combined** | **2,151** | **$329,490** |

The accountant's contribution revenue for the year is $334,200. The $4,710 difference turns out to be a December stock gift recorded in the books but not yet in the CRM. Close enough to trust, and now they know to add the stock gift.

Without removing duplicates, the museum would have overstated giving by more than a quarter.

## Make it easier next year

- Turn on sync between your giving platform and CRM, if it's available, and make sure transaction IDs come across.
- Retire old donation buttons (that PayPal button on a page nobody remembers).
- Enter major gifts in the CRM, not a side spreadsheet.

Quietsense can import several exports in whatever layout they come in, line up the columns, and answer questions across all of them on your own computer, so you can check the combined totals without sending the files anywhere.
