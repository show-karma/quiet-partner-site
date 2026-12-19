---
title: Standardizing names, addresses and salutations in a donor list
description: Simple conventions for names, households, addresses and salutations that make a donor list easier to mail, merge and report on, plus spreadsheet fixes for each.
section: Data cleanup
---
Most donor databases don't have a data problem so much as a conventions problem. Five people have entered records over ten years, each with their own habits. One types "St.", another "Street." One puts the spouse in the first name field, another in a separate field. Nothing is exactly wrong, but nothing lines up, and every mailing becomes a cleanup project.

This guide covers simple conventions that fix most of it, and how to bring an existing list into line.

## Agree on the conventions first

Write down a short data entry guide. One page is enough. Here's a starting point most small organizations can adopt.

### Names

- **First name field:** the legal or preferred first name, one person only. "Robert," not "Bob and Linda."
- **Nickname or preferred name:** a separate field if your CRM has one. This is what goes in "Dear ___."
- **Last name:** as the person writes it, including particles like "van der" or "de la." Respect capitalization: McDonald, DeShawn, MacKenzie.
- **Titles and suffixes:** separate fields (Dr., Rev., Jr., III), not stuffed into the name.
- **Organizations:** a separate organization record or field, not entered as a person's last name.

### Households

Most CRMs have a way to link two people as a household and set a joint addressee ("Robert and Linda Chen") and joint salutation ("Robert and Linda"). Use it. Typing "Robert and Linda" into a first name field breaks duplicate matching, mail merges and gender-neutral salutations.

### Addresses

Follow USPS standards for US addresses. The short version:

- Abbreviate street types the USPS way: ST, AVE, RD, BLVD, DR, LN, CT. Mixed case is fine ("123 Oak St").
- Apartment or unit on the same line as the street, after it: "450 Main St Apt 3B."
- Two-letter state codes.
- ZIP codes stored as text, so leading zeros survive.
- No punctuation except the hyphen in ZIP+4.

### Salutations

Decide on a default (first name for most organizations, "Dr. Lastname" for those who prefer it) and record exceptions. A donor who has asked to be called "Mrs. Patterson" should never get "Dear Eleanor."

## Fixing an existing list

Work on a copy of the export. Make the changes in your CRM afterward, or they'll be back in the next export.

### Street types

Plain Find and Replace is risky here: replacing "Street" with "St" everywhere turns "Streeter Ave" into "Ster Ave." A safer formula for the most common cases:

`=TRIM(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(" "&A2&" "," Street "," St ")," Avenue "," Ave ")," Road "," Rd "))`

The spaces around each word mean "Streeter" is left alone. Extend the pattern for Drive, Lane, Court and Boulevard. Check the results before pasting over the original.

### Apartment numbers in their own column

If some records have the unit in Address 2 and some in Address 1, decide on one and combine: `=TRIM(B2&" "&C2)` where B is the street and C the unit. Check a sample, because Address 2 sometimes holds "c/o" lines or company names.

### Capitalization

`=PROPER(A2)` for names and street addresses, then fix the exceptions it creates: Mc and Mac names, "Po Box" (should be "PO Box"), Roman numerals in suffixes ("Iii" should be "III"), and directionals ("Ne" should be "NE").

### States

Spelled-out states and odd abbreviations ("Calif.", "Penn") can be mapped with a small lookup table: one column of what you have, one of the two-letter code, and `=XLOOKUP(E2, States!A:A, States!B:B, E2)`.

### Salutations from combined names

Records with "John and Mary Smith" in the name field need a person to look at them. Flag them:

`=OR(ISNUMBER(SEARCH(" and ",B2)),ISNUMBER(SEARCH("&",B2)))`

and fix them in the CRM by creating a household. It's slow, but it only needs doing once.

## A worked example

A historical society cleans its 4,200-record mailing list before the annual appeal:

| Fix | Records changed |
|---|---|
| Street types standardized | 1,610 |
| All-caps or all-lowercase names | 388 |
| ZIP codes with lost leading zero | 0 (they're in Oregon) |
| State names spelled out | 92 |
| Combined couple names flagged for review | 214 |
| Apartment numbers moved to the street line | 156 |

None of these changes would have stopped mail from arriving. But after cleanup, the duplicate check found 63 more matches than before, because "45 Elm Street" and "45 Elm St" finally looked the same. That's 63 fewer duplicate appeals and 63 donors whose giving history is now in one place.

## Let the mail house do the heavy lifting

For any sizeable mailing, your mail house or printer will run addresses through CASS certification (USPS address standardization) and NCOA (National Change of Address). That catches moves, bad ZIP codes and undeliverable addresses far better than spreadsheet work. Ask them to return the corrected file and a list of changes, and update your CRM from it.

Quietsense handles much of this automatically on your own computer: it flags all-caps names, ZIP codes missing zeros, filler values and likely duplicates, and lets you approve each change. The list of approved changes can be saved so you can make the same fixes in your CRM.
