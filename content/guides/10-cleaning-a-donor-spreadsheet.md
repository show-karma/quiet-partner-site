---
title: "Cleaning a donor spreadsheet: the common mistakes and how to fix them"
description: Ten problems that turn up in donor exports, with the Excel and Google Sheets formulas to find and fix each one.
section: Data cleanup
---
These ten problems turn up in most donor exports, and they cause duplicate mailings, returned letters and totals that don't add up. Work on a copy and keep the original untouched.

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

Filter for names starting with Mc, Mac, De, Van and La after converting, and fix those by hand. People notice when their name is wrong.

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

**How to fix it:** `=DATEVALUE(C2)` converts many text dates. For ambiguous day/month formats, check where the data came from. A CSV from a UK payment processor will be day first. Don't guess. A wrong guess moves the gift to a different month, and nothing will warn you.

## 7. Amounts stored as text

**What it looks like:** "$1,250.00" that won't sum. Amounts with "USD" attached. Negative amounts in parentheses.

**How to fix it:** `=VALUE(SUBSTITUTE(SUBSTITUTE(E2,"$",""),",",""))`. Check that the total of the cleaned column matches the total in your CRM or bank records before moving on.

## 8. Several people in one name field

**What it looks like:** "John and Mary Smith," "Mr. & Mrs. Robert Jones," "The Garcia Family."

**Why it matters:** It's fine for addressing an envelope, but it breaks duplicate matching and makes "Dear John and Mary Smith" salutations awkward.

**How to fix it:** Don't split these automatically. Most CRMs have separate fields for addressee and salutation, so the record can stay one household while the letter reads naturally. Flag them with `=OR(ISNUMBER(SEARCH(" and ",B2)),ISNUMBER(SEARCH("&",B2)))` and review by hand.

## 9. Duplicate records

This has [its own guide](/guides/find-duplicate-donors.html). In short, clean emails and names first (steps 1 to 4 above), then look for matching emails, then matching name plus ZIP code. Review each pair before merging, and be careful with couples who share an address.

## 10. Address inconsistencies

"Street," "St," "St." and "Str" for the same thing. Apartment numbers in a separate column for some records and appended for others. These matter mostly for duplicate matching and for postal discounts. For large mailings, your mail house will run addresses through the USPS standardization and change-of-address (NCOA) process, which fixes far more than you can by hand. Ask them for the updated file back.

## What order to do it in

1. Spaces and filler values (they interfere with everything else)
2. ZIP codes, dates and amounts (so sorting and totals work)
3. Names and emails
4. Duplicates
5. Addresses, if you're mailing

Write down what you changed. If you clean an export rather than the CRM itself, you'll need to make the same changes in the CRM, or the mess will be back in the next export.

Quietsense runs most of these checks for you on your own computer: capitals, typos, lost zeros, filler values and likely duplicates. It applies only the changes you approve, and you can save the list of changes so you can make them in your CRM too.
