---
title: "Cleaning a donor spreadsheet: the common mistakes and how to fix them"
description: The problems that show up in almost every donor export, how to spot each one, and the Excel and Google Sheets fixes that work.
section: Data cleanup
---
A donor spreadsheet that has been typed into by many people over many years collects the same handful of problems. They're dull, but they cause real trouble: duplicate mailings, wrong salutations, ZIP codes that bounce, and reports that don't add up.

Here are the most common ones, how to find each one, and how to fix it. Always work on a copy of the export, and keep the original untouched.

## 1. Extra spaces

**What it looks like:** "Smith " and "Smith" sort and match as different values. Leading spaces push names to the top of a sorted list.

**How to find it:** `=LEN(A2)<>LEN(TRIM(A2))` returns TRUE where there are extra spaces.

**How to fix it:** In a new column, `=TRIM(A2)`, then copy and paste as values over the original. TRIM also collapses double spaces in the middle of a name. For non-breaking spaces copied from websites, which TRIM ignores, use `=TRIM(SUBSTITUTE(A2,CHAR(160)," "))`.

## 2. Names in all capitals or all lowercase

**What it looks like:** "MARGARET O'BRIEN," "john smith."

**How to fix it:** `=PROPER(A2)` handles most names. Check the results, because PROPER gets some wrong:

- "McDonald" becomes "Mcdonald"
- "van der Berg" becomes "Van Der Berg" (which the family may not use)
- "O'Brien" usually survives; "DeShawn" becomes "Deshawn"

Filter for names starting with Mc, Mac, De, Van and La after converting, and fix those by hand. It's a few minutes of work and it matters to the person.

## 3. ZIP codes that lost their leading zero

**What it looks like:** Massachusetts ZIP 02134 appears as 2134. This happens whenever Excel treats the column as numbers. It affects all of New England, New Jersey and Puerto Rico.

**How to find it:** Filter the ZIP column for values with four digits, or `=LEN(F2)=4`.

**How to fix it:** `=TEXT(F2,"00000")` for five-digit ZIPs. For ZIP+4 stored as numbers, `=TEXT(F2,"00000-0000")`. Then format the column as Text so it doesn't happen again. When opening CSVs, use Data, From Text/CSV and set the ZIP column to Text before loading.

## 4. Email typos

**What it looks like:** gmial.com, gmail.con, yahooo.com, hotmal.com, missing @, spaces inside the address.

**How to find it:** Filter the email column with "contains" for the common typos. Also flag addresses with no @ or more than one: `=LEN(D2)-LEN(SUBSTITUTE(D2,"@",""))<>1`.

**How to fix it:** Find and Replace for the common domain typos, one at a time, with "Match entire cell contents" off. Be careful with Replace All: check each pattern with Find first.

## 5. Filler values

**What it looks like:** "N/A," "none," "unknown," "-," "x," "no email," "test@test.com" in fields that should be blank.

**Why it matters:** Your mail merge prints "Dear N/A." Your CRM thinks those donors have an email address. Your counts of "donors with email" are inflated.

**How to fix it:** Filter each column for these values and clear them. Make a list of the filler words your team uses; it's usually the same ten.

## 6. Dates stored as text, or in mixed formats

**What it looks like:** Some dates are left-aligned (text), some right-aligned (real dates). "03/04/2024" might mean March 4 or April 3 depending on who typed it.

**How to find it:** `=ISNUMBER(C2)` is FALSE for dates stored as text.

**How to fix it:** `=DATEVALUE(C2)` converts many text dates. For ambiguous day/month formats, check where the data came from. A CSV from a UK payment processor will be day first. Don't guess on ambiguous dates; it silently moves gifts between months and sometimes years.

## 7. Amounts stored as text

**What it looks like:** "$1,250.00" that won't sum. Amounts with "USD" attached. Negative amounts in parentheses.

**How to fix it:** `=VALUE(SUBSTITUTE(SUBSTITUTE(E2,"$",""),",",""))`. Check that the total of the cleaned column matches the total in your CRM or bank records before moving on.

## 8. Several people in one name field

**What it looks like:** "John and Mary Smith," "Mr. & Mrs. Robert Jones," "The Garcia Family."

**Why it matters:** It's fine for addressing an envelope, but it breaks duplicate matching and makes "Dear John and Mary Smith" salutations awkward.

**How to fix it:** Don't split these automatically. Most CRMs have separate fields for addressee and salutation, so the record can stay one household while the letter reads naturally. Flag them with `=OR(ISNUMBER(SEARCH(" and ",B2)),ISNUMBER(SEARCH("&",B2)))` and review by hand.

## 9. Duplicate records

The biggest problem gets its own guide. In short: clean emails and names first (steps 1 to 4 above), then look for matching emails, then matching name plus ZIP code. Review each pair before merging, and be careful with couples who share an address.

## 10. Address inconsistencies

"Street," "St," "St." and "Str" for the same thing. Apartment numbers in a separate column for some records and appended for others. These matter mostly for duplicate matching and for postal discounts. For large mailings, your mail house will run addresses through the USPS standardization and change-of-address (NCOA) process, which fixes far more than you can by hand. Ask them for the updated file back.

## A sensible order

1. Spaces and filler values (they interfere with everything else)
2. ZIP codes, dates and amounts (so sorting and totals work)
3. Names and emails
4. Duplicates
5. Addresses, if you're mailing

Write down what you changed. If you clean an export rather than the CRM itself, you'll need to make the same changes in the CRM, or the mess will be back in the next export.

Quietsense does these checks automatically on your own computer: it finds the capitals, typos, lost zeros, filler values and likely duplicates, shows you every proposed change, and applies only the ones you approve. Every change can be undone, and you can save the list of changes to make in your CRM too.
