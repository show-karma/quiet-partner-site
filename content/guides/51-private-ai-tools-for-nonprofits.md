---
title: "Private AI tools for nonprofits: the options that keep data on your computer"
description: A plain comparison of the AI tools a nonprofit can use without uploading donor or client records, from free open-source apps to Quietsense, with who each one suits.
section: AI basics
---
A lot of nonprofit staff reach the same point. ChatGPT or Claude is useful for writing, and someone asks, "Could it look at our donor list?" Then the second question: "Are we allowed to upload that?"

Often the honest answer is no, or not without a conversation with your board, your funders or your privacy policy. You can read why in our guide on [putting donor data into ChatGPT](/guides/donor-data-in-chatgpt.html). This guide is about the other route: AI that runs on your own computer, so the file never leaves it.

There are more choices than most people realize, and they suit very different people. Here they are, with what each is like to actually use.

## The short version

| Tool | Cost | Who it suits | What you'd do with it |
|---|---|---|---|
| LM Studio | Free, including for work | Comfortable with software, likes to tinker | Chat with open models; try different ones |
| Ollama | Free | Technical staff or a volunteer developer | Run models in the background for other apps |
| GPT4All | Free | Wants to ask questions about a folder of documents | Chat with PDFs and Word files on your drive |
| Jan | Free, open source | Wants a ChatGPT-style window that works offline | General chat without an account |
| Quietsense | One-week free trial, then paid | Fundraising and program staff with spreadsheets | Ask questions about donor, program and survey data |
| A cloud plan with stricter terms | Discounted for nonprofits | Organizations happy to upload once the contract is right | Everything ChatGPT or Claude does, under an organization agreement |

The first five run the AI model on your own machine. The last one doesn't, but it belongs on the list because it's what many organizations choose in the end, and you should compare against it.

## General-purpose local AI apps

These four are free and well regarded. They all do the same basic thing: download an open model (from Google, Meta, Microsoft, Mistral or others) and let you chat with it on your own computer.

**LM Studio.** The most polished of the group. You browse models from inside the app, download one, and chat. It shows you how much memory each model needs before you download it, which saves a lot of trial and error. Since mid-2025 it has been [free for use at work](https://lmstudio.ai/blog/free-for-work), not only for personal use. Good for someone curious who wants to see what local models can do.

**Ollama.** Started as a command-line tool for developers and now has a simple desktop app for Windows and Mac. Its real strength is running a model quietly in the background so that other software can use it. If a volunteer developer is building something for you, they'll probably reach for Ollama. One caution: Ollama also offers cloud-hosted models now. Those send your prompts to Ollama's servers, so if privacy is the point, stick to the models that download to your machine.

**GPT4All.** Made by Nomic. Its LocalDocs feature lets you point it at a folder of PDFs, Word files and text files and ask questions about them. That's handy for policies, past grant applications and board packets. It's less suited to spreadsheets, because finding text that matches a question is a different job from adding up a column of gifts.

**Jan.** Open source, and built to feel like ChatGPT with the network unplugged. Clean, simple and free. A reasonable choice for staff who mostly want help drafting and rewriting without an online account.

**What they have in common.** They're general tools. None of them knows what a gift date or a LYBUNT donor is. If you load a donor export and ask "who gave last year but not this year?", a general chat model will read some of the rows and make its best guess. On a file with a few thousand rows, that guess is often wrong, and it won't tell you so. That's a limit of how chat models handle tables, not of any one app.

## Quietsense: built for nonprofit data

Quietsense is our product, so weigh this section accordingly.

We built it for the gap above. It runs a local model on your computer like the tools above, but instead of asking the model to read your spreadsheet and guess, it has the model write a query, runs that query on the actual data, and shows you the result alongside how it got there. So "who gave $500 or more last year and nothing this year?" comes back as a real list with a count you can check.

It also handles the dull parts: importing messy CSV and Excel exports from donor systems and survey tools, finding duplicates, and cleaning up names and addresses, with your approval before anything changes.

What it isn't: a writing assistant for grant narratives, or a replacement for your donor database. It needs a Windows PC or Mac with at least 8 GB of memory and a one-time model download of 2.5 to 5 GB. There's a [one-week free trial](/#join), and [what it does](/what-it-does.html) has the full feature list. If you're weighing it against ChatGPT specifically, we wrote a [straight comparison](/guides/quietsense-vs-chatgpt-for-donor-data.html).

## The cloud option, done properly

Sometimes the right answer isn't local AI at all. ChatGPT Business, Claude Team and Gemini in Google Workspace all come with organization agreements that say your data isn't used for training, and all have nonprofit pricing. Our guide to [free and discounted AI tools](/guides/free-and-discounted-ai-tools-for-nonprofits.html) has the current offers.

This is a good fit if your privacy policy allows sharing data with service providers, your funders don't restrict it, and you mainly want help with writing. It's a poorer fit for client records in health, housing, immigration or domestic violence work, where the safest copy of the data is the one that never moves.

## How to choose

Ask three questions.

1. **What's in the file?** Names with gift amounts, case notes, or survey answers with personal details point toward local. Totals and de-identified data are fine in a cloud tool on an organization plan.
2. **Who will use it?** A development director with a spreadsheet and fifteen minutes needs something that works on the first try. A technical volunteer will enjoy LM Studio or Ollama.
3. **What's the job?** Drafting and rewriting: any of the general tools, local or cloud. Questions about documents: GPT4All. Counting, comparing and listing from donor or survey data: a tool that calculates rather than reads, such as Quietsense, or a spreadsheet and some patience.

Many organizations end up with two tools: a cloud assistant on an organization plan for writing, and a local tool for anything with names in it. That way nobody has to make a judgment call every time they open the donor file.

## Common questions

**Do I need a powerful computer?**

Not especially. A Windows laptop or Mac from the last four or five years with 8 GB of memory will run a small model. 16 GB is more comfortable. Our guide to [AI on your own computer](/guides/ai-on-your-own-computer.html) explains how to check yours.

**Are local models as good as ChatGPT?**

For open-ended writing and general knowledge, no. The largest cloud models are better. For focused tasks on a file you provide, a small model in well-designed software can be just as accurate, and in data questions more so, because the answer is calculated instead of remembered.

**How do I know a "local" app isn't sending my data anyway?**

Turn off your Wi-Fi and use it. If it still works, the AI is local. Then read what the app says it sends for updates, licensing and crash reports. Our [privacy page](/privacy.html) lists exactly what Quietsense sends, which is never your data.
