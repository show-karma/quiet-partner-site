---
title: Coding qualitative feedback into themes you can trust
description: How to build a codebook, apply it consistently, check it with a second reader, and avoid the shortcuts that make qualitative findings unreliable.
section: Surveys and programs
---
Coding is the step that turns comments, interview notes or focus group transcripts into something you can count and compare. It's how you get from "people said a lot of things" to "a third of parents mentioned transportation, mostly at the east side site."

Our guide to [analyzing open-ended survey responses](/guides/analyze-open-ended-survey-responses.html) covers the quick version. This one goes a level deeper, for when the findings matter: a board decision, a funder evaluation, a program redesign. The aim is that someone else could repeat your coding and get roughly the same result.

## Inductive or deductive?

There are two ways to come up with codes.

- **Deductive:** start with codes you already care about. If your program has four goals, code for each goal. Fast, and useful for reporting against a logic model, but you can miss what people are actually telling you.
- **Inductive:** read the data first and let the codes come from it. Slower, but this is where surprises turn up.

Most program evaluations do both: a few codes for the questions you must answer, plus room for themes you didn't expect.

## Build a codebook

A codebook is a table that says exactly when each code applies. It's the single biggest difference between coding that holds up and coding that doesn't.

| Code | Definition | Include | Exclude | Example |
|---|---|---|---|---|
| TRANSPORT | Getting to or from the program | Bus routes, cost of gas, needing a ride, distance | Parking at the site (use SITE) | "I can only come when my sister can drive me." |
| STAFF+ | Positive comment about staff or volunteers | Named or general praise, feeling welcomed | Praise of the program content (use CONTENT+) | "Ms. Rivera always remembers my kids' names." |
| STAFF- | Negative comment about staff or volunteers | Rudeness, feeling judged, inconsistency | Complaints about rules (use RULES) | "Some of the volunteers act like we should be grateful." |
| TIME | Schedule, hours, wait times | Days offered, start times, waiting in line | | "By the time I get off work it's closed." |

The Include and Exclude columns do most of the work. They settle the arguments you'd otherwise have with yourself forty times: is a complaint about parking "transport" or "site"?

Keep the codebook to 10 to 20 codes. Allow multiple codes per comment.

## Apply the codes

In a spreadsheet, one row per comment, one column per code, 1 where it applies. Or, if you prefer, one column listing codes separated by commas, which you can split later.

A few habits that keep coding consistent:

- **Code in one or two long sittings,** not twenty short ones. Your judgment drifts over time.
- **Re-read the codebook** at the start of each session.
- **When you change a definition, go back.** If you split TIME into TIME-HOURS and TIME-WAIT halfway through, recode the first half.
- **Keep a memo column** for comments that were hard to code and why. These often point to a missing code.

## Check it with a second reader

For anything high-stakes, have a second person code a sample independently. 40 to 60 comments is usually enough.

Then compare. The simplest measure is percent agreement: for each code, the share of comments where both coders made the same call. If you agree on less than about 80% for a code, the definition is probably unclear. Talk through the disagreements, tighten the Include/Exclude columns, and recode.

Researchers often use a statistic called Cohen's kappa, which adjusts for agreement that would happen by chance. For most nonprofit evaluations, percent agreement plus a conversation about the disagreements is enough. If a funder or academic partner asks for kappa, any statistics package or an online calculator will do it from your two columns.

## Count, compare, quote

Once coded:

1. **Count each code** and divide by the number of people who commented.
2. **Break it down** by site, program, demographic group or rating. Pivot tables make this quick.
3. **Cross codes with tone or ratings.** "TIME" comments from people who rated the program 1 or 2 out of 5 are the ones that explain dissatisfaction.
4. **Pull two or three verbatim quotes per major theme,** chosen to be typical rather than dramatic.

## Shortcuts that weaken findings

- **Counting mentions instead of people.** If one person mentions transport four times, that's one person. Code per respondent per theme.
- **Ignoring the silent majority.** If 140 of 600 people wrote a comment, your percentages describe the 140. Say so.
- **Cherry-picking quotes** that support a decision already made.
- **Letting AI do all of it unchecked.** AI tools are good at proposing codes and doing a first pass. They're also inconsistent across a long file and sometimes misread sarcasm or mixed comments. Use the AI's first pass as a second coder, then compare against your own coding on a sample, just as you would with a colleague.

## Privacy

Qualitative data is often more sensitive than numbers. People write about health, immigration, family conflict, money. Before uploading comments to ChatGPT, Claude or another cloud tool, read a sample and decide whether that's appropriate. If not, remove identifying details first, or use a tool that keeps the file on your computer. Quietsense reads survey exports locally and shows comments word for word, so you can code with AI help without sending anyone's words to a server.
