---
title: How to find and merge duplicate donors
description: Spreadsheet formulas for finding duplicate donor records, how to tell a duplicate from a couple, and how to merge without losing gifts.
section: Data cleanup
---
Someone gives online as "Bob Smith" with a Gmail address, then sends a check as "Robert J. Smith" from the same house, and now you have two donors who each gave once. That house gets two appeals, your retention rate drops, and if Bob is a major donor you might not notice.

## Where duplicates come from

- **Online forms and payment processors** create a new record whenever the email or spelling doesn't match exactly.
- **Event check-in** and volunteer sign-ups often feed the same database with different conventions.
- **Data entry by hand**: "St." vs "Street," a missing middle initial, a typo in the email.
- **Married couples and households**, entered once as a couple and later as individuals.
- **Imports** from an old system or a spreadsheet that someone ran twice.

## Step 1: Catch the exact matches

In Excel or Google Sheets:

1. Make a copy of the export. Work on the copy.
2. Add a column that cleans the email: `=LOWER(TRIM(D2))`.
3. Sort by that column, then add a flag: `=IF(E2=E1,"DUP","")`.
4. Filter to "DUP" to see records sharing an email.

Do the same with a cleaned name plus ZIP code, which catches people who gave with different emails:

`=LOWER(TRIM(B2))&"|"&LOWER(TRIM(C2))&"|"&LEFT(F2,5)`

(first name, last name, ZIP). Sort and flag the same way.

On a typical list of a few thousand records, these two passes find most duplicates.

## Step 2: Find the near matches

These won't match exactly, so look for:

- **Nicknames.** Bob and Robert, Liz and Elizabeth, Bill and William, Peggy and Margaret. Build a key using last name, street number and ZIP, ignoring first name: `=LOWER(C2)&"|"&LEFT(G2,FIND(" ",G2&" ")-1)&"|"&LEFT(F2,5)` where G is the street address.
- **Typos in last names.** "Johnson" and "Jonhson" at the same address. Sorting by address, then reading down the list, is slow but works for a few thousand rows.
- **Email typos.** gmial.com, gmail.con, yaho.com. Search for these directly with Find.
- **Same phone number.** Strip everything but the digits and compare.

Excel has no built-in fuzzy matching, but Microsoft's free Fuzzy Lookup add-in and Power Query's fuzzy merge can help on larger lists. Both take some setup.

## Step 3: Decide which pairs are really the same person

Look at each pair before merging, and be careful with these:

- **Two people at the same address.** Spouses, parent and adult child, roommates. Same last name and address with different first names (not nicknames) are usually two people.
- **Jr. and Sr.** Same name, same address, different generations.
- **Shared work emails** like info@ or office@ used by several people.
- **Common names** in the same ZIP code. There may really be two Maria Garcias in your city.

If you'd be embarrassed to send one of them a receipt with the other's gift on it, don't merge.

## Step 4: Merge without losing history

If your CRM has a merge function, use it. It moves gifts, notes and soft credits to the surviving record. If you merge by hand in a spreadsheet it's easy to lose some of that.

Before you merge, decide which record survives. Generally keep the one with:

1. The most recent gift (its address and email are most likely current)
2. The longest history, if the most recent gift is a tie
3. Any "do not mail," "do not email" or "anonymous" flags from **either** record. If one of the two asked not to be contacted, the merged record should keep that.

Never change gift amounts or dates while merging. If two records show the same $100 gift on the same day, it may be a genuine duplicate entry, or two separate gifts. Check the payment record before deleting anything.

## An example

Take a made-up youth sports nonprofit with 3,120 donor records. After the two exact-match passes:

| Check | Pairs found |
|---|---|
| Same email | 74 |
| Same name and ZIP, different email | 51 |
| Same last name, street number and ZIP (nickname check) | 38 |
| Reviewed and confirmed as same person | 139 |
| Kept separate (couples, Jr./Sr., shared office emails) | 24 |

Merging 139 pairs brings the list down to about 2,980 donors. Retention for the past year goes from 38% to 43%, because some people who looked lapsed under one record had given under the other. Two donors at $600 each turn out to be one donor at $1,200.

## Keep it from happening again

- Turn on duplicate checking in your online donation form, if your CRM offers it.
- Agree on a few data entry rules: full first names in the first-name field, nicknames in a separate field, standard street abbreviations.
- Run the exact-match passes before every major mailing.

Quietsense does this without the formulas. It reads the list on your own computer, groups likely duplicates (nicknames and email typos included) and lets you merge one set at a time. It won't merge two people who share an address unless you say so, it never changes a gift, and you can undo any change.
