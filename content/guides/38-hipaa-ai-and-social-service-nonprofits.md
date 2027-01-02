---
title: HIPAA, AI and social service nonprofits
description: How to tell whether HIPAA covers your nonprofit, and what you can and can't put into ChatGPT, Claude and other AI tools either way.
section: Privacy and compliance
---
HIPAA covers fewer nonprofits than people think. A food bank that records dietary restrictions usually isn't covered, and a clinic that bills Medicaid is. If you are covered, you can't put client health information into an AI tool without a signed agreement from the vendor. If you aren't, state law, your grant contracts or your own intake forms may still rule it out.

This is a general overview, not legal advice. If you provide health care or bill insurance, talk to a healthcare attorney or compliance professional.

## Does HIPAA apply to you?

HIPAA's privacy and security rules apply to **covered entities** and their **business associates**.

- **Covered entities** are health plans, healthcare clearinghouses, and healthcare providers who conduct certain transactions electronically, most commonly billing insurance (including Medicaid).
- **Business associates** are organizations that handle protected health information on behalf of a covered entity, under a contract.

So, roughly:

| Your organization | HIPAA likely applies? |
|---|---|
| Community health center or FQHC that bills Medicaid | Yes, as a covered entity |
| Behavioral health provider that bills insurance | Yes |
| Nonprofit contracted by a hospital to provide care coordination with patient data | Likely, as a business associate |
| Food bank recording dietary needs | Usually no |
| Homeless shelter noting health conditions, not billing insurance | Usually no |
| Youth program with medication forms | Usually no |

If you're a "usually no," other rules may still apply. They're covered further down.

## If HIPAA applies

Protected health information (PHI) can be shared with a vendor only under a **business associate agreement (BAA)** that meets HIPAA's requirements. That applies to AI services like any other vendor.

- **Consumer AI plans** (free and personal ChatGPT, Claude, Gemini accounts) are not covered by a BAA. PHI must not go into them.
- **Some business, enterprise and developer offerings** from OpenAI, Anthropic, Google and Microsoft can be covered by a BAA, usually with specific configuration requirements and often only on enterprise contracts. Which products and features are eligible changes over time, so get the current list in writing from the vendor.
- **The minimum necessary standard** still applies. Even with a BAA, only share the PHI needed for the task.

In practice, most small covered entities don't have an enterprise AI contract with a BAA. Until you have one, keep PHI out of cloud AI.

## If HIPAA doesn't apply

Health-related information about your clients is still sensitive, and other obligations often cover it:

- **State privacy and health information laws,** some of which are broader than HIPAA.
- **42 CFR Part 2,** if you run or are connected to a federally assisted substance use disorder program. It's stricter than HIPAA in several ways.
- **Grant and contract terms.** Government contracts often specify how client data is handled and may require it to stay in certain systems.
- **Your own privacy promises** to clients, on intake forms and consent documents.
- **Professional ethics** for social workers, counselors and case managers.

And once client information is uploaded to an AI service, you can't fully control where it goes.

## Common situations

**"Can I paste case notes into ChatGPT to summarize them?"**
Not into a personal or standard plan. Case notes are among the most sensitive records a nonprofit holds. If HIPAA applies, only under a BAA. If it doesn't, still only if your policies, contracts and client consent clearly allow it, which they rarely do.

**"Can I use AI to analyze our client intake data?"**
Remove identifying details first (names, addresses, dates of birth, case numbers, free-text notes), or work with totals. Or use a tool that runs on your own computer so the data isn't uploaded.

**"Can I use AI to write a grant report about our health outcomes?"**
Yes, with totals. "68% of clients reduced emergency room visits" contains no PHI. Do the counting in-house, then give the AI the numbers.

**"A staff member already uploaded client information to their personal ChatGPT."**
Have them delete the conversation, turn off training in settings, and tell you what was shared. If HIPAA applies, involve your privacy officer, because it may be a reportable breach. Then fix the cause: give staff an approved way to do what they were trying to do.

## Safer ways to work

1. **Keep client records in the systems built for them** (your case management or EHR system).
2. **Use cloud AI only with de-identified or summary data,** and on organization accounts.
3. **Write a short policy** that names client and health information explicitly as off-limits for cloud AI. Our [AI policy template](/guides/nonprofit-ai-policy.html) has a section for this.
4. **For analysis of client data, use local tools.** A spreadsheet works. An AI model that runs on your own computer also keeps the data in-house. Quietsense runs on Windows and Mac and reads exports from your own disk; nothing is uploaded. If you're a covered entity, your own HIPAA security obligations still apply to the computer it runs on, as they do to any device holding PHI.
