---
title: Standardizing names, addresses and salutations in a donor list
description: A one-page set of data entry rules for a donor list, and the formulas to bring an existing list into line with them.
section: Data cleanup
---
When five people have entered records over ten years, one types "St." and another types "Street." One puts the spouse in the first name field and another uses a separate field. None of it is wrong, but the records don't match each other, so you end up cleaning the list again before every mailing. Agreeing on a few rules stops that.

## Agree on the rules first

Write down a short data entry guide. One page is enough. You could start with this one.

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

and fix them in the CRM by creating a household. It's slow, but you only do it once.

## An example

In this made-up example, a historical society cleans its 4,200-record mailing list before the annual appeal:

| Fix | Records changed |
|---|---|
| Street types standardized | 1,610 |
| All-caps or all-lowercase names | 388 |
| ZIP codes with lost leading zero | 0 (they're in Oregon) |
| State names spelled out | 92 |
| Combined couple names flagged for review | 214 |
| Apartment numbers moved to the street line | 156 |

The mail would have arrived without any of this. But after the cleanup, the duplicate check found 63 more matches than before, because "45 Elm Street" and "45 Elm St" now matched.

## Ask your mail house for the corrected file

For a large mailing, your mail house or printer will run addresses through CASS certification (USPS address standardization) and NCOA (National Change of Address). That catches moves, bad ZIP codes and undeliverable addresses far better than you can in a spreadsheet. Ask them to return the corrected file and a list of changes, and update your CRM from it.

Quietsense does some of this for you on your own computer. It flags all-caps names, ZIP codes missing zeros, filler values and likely duplicates, and lets you approve each change. The list of approved changes can be saved so you can make the same fixes in your CRM.
