---
title: "Private AI tools for nonprofits: the options that keep data on your computer"
description: Four free apps and one paid one (ours) that run AI on your own computer, what each is good for, and when a cloud tool is the better choice.
section: AI basics
---
If your privacy policy or your board says donor records can't be uploaded, you can still use AI on them. The model has to run on your own computer. Four free apps do that (LM Studio, Ollama, GPT4All and Jan), and so does Quietsense, which we make. The free ones are good for chatting and for reading documents. They're unreliable on a spreadsheet of gifts, which is why we built ours.

If you're not sure whether you can upload the file, start with our guide on [putting donor data into ChatGPT](/guides/donor-data-in-chatgpt.html).

## The short version

| Tool | Cost | Who it suits | What you'd do with it |
|---|---|---|---|
| LM Studio | Free, including for work | Comfortable with software, likes to tinker | Chat with open models; try different ones |
| Ollama | Free | Technical staff or a volunteer developer | Run models in the background for other apps |
| GPT4All | Free | Wants to ask questions about a folder of documents | Chat with PDFs and Word files on your drive |
| Jan | Free, open source | Wants a ChatGPT-style window that works offline | General chat without an account |
| Quietsense | One-week free trial, then paid | Fundraising and program staff with spreadsheets | Ask questions about donor, program and survey data |
| A cloud plan with stricter terms | Discounted for nonprofits | Organizations happy to upload once the contract is right | Everything ChatGPT or Claude does, under an organization agreement |

The first five run the AI model on your own machine. The last one doesn't, but many organizations end up choosing it, so compare against it.

## General-purpose local AI apps

All four are free, and they work in the same way. You download an open model (from Google, Meta, Microsoft, Mistral or others) and chat with it on your own computer.

**LM Studio.** The most polished of the group. You browse models from inside the app, download one, and chat. It shows you how much memory each model needs before you download it, so you don't waste time on one your computer can't run. Since mid-2025 it has been [free for use at work](https://lmstudio.ai/blog/free-for-work), not only for personal use. Good for someone curious who wants to see what local models can do.

**Ollama.** Started as a command-line tool for developers and now has a simple desktop app for Windows and Mac. It can run a model in the background for other software to use. If a volunteer developer is building something for you, they'll probably reach for Ollama. One caution: Ollama also offers cloud-hosted models now. Those send your prompts to Ollama's servers, so if privacy is the point, stick to the models that download to your machine.

**GPT4All.** Made by Nomic. Its LocalDocs feature lets you point it at a folder of PDFs, Word files and text files and ask questions about them. That's handy for policies, past grant applications and board packets. It's less suited to spreadsheets, because finding text that matches a question is a different job from adding up a column of gifts.

**Jan.** Open source, and built to feel like ChatGPT with the network unplugged. Choose it if you mostly want help drafting and rewriting without an online account.

**Where they fall down.** None of them knows what a gift date or a LYBUNT donor is. If you load a donor export and ask "who gave last year but not this year?", a general chat model will read some of the rows and make its best guess. On a file with a few thousand rows, that guess is often wrong, and it won't tell you so. All chat models have this problem with tables.

## Quietsense: built for nonprofit data

This one is ours, so bear that in mind. It runs a local model like the others, but the model doesn't read your spreadsheet. It writes a query, the app runs the query on the full data, and you see the result and how it got there. So "who gave last year but not yet this year?" comes back as a list of donors with a count you can check.

It also imports messy CSV and Excel exports from donor systems and survey tools, finds duplicates, and cleans up names and addresses, with your approval before anything changes.

It won't write a grant narrative, and it doesn't replace your donor database. It needs a Windows PC or Mac with at least 8 GB of memory and a one-time model download of 2.5 to 5 GB. There's a [one-week free trial](/#join), and [what it does](/what-it-does.html) has the full feature list. If you're weighing it against ChatGPT specifically, we wrote [a comparison](/guides/quietsense-vs-chatgpt-for-donor-data.html).

## When a cloud tool is fine

ChatGPT Business, Claude Team and Gemini in Google Workspace all come with organization agreements that say your data isn't used for training, and all have nonprofit pricing. Our guide to [free and discounted AI tools](/guides/free-and-discounted-ai-tools-for-nonprofits.html) has the current offers.

This is a good fit if your privacy policy allows sharing data with service providers, your funders don't restrict it, and you mainly want help with writing. It's a poorer fit for client records in health, housing, immigration or domestic violence work, where a leak could put someone in danger.

## How to choose

1. **What's in the file?** Names with gift amounts, case notes, or survey answers with personal details point toward local. Totals and de-identified data are fine in a cloud tool on an organization plan.
2. **Who will use it?** A development director with a spreadsheet and fifteen minutes needs something that works on the first try. A technical volunteer will enjoy LM Studio or Ollama.
3. **What's the job?** Drafting and rewriting: any of the general tools, local or cloud. Questions about documents: GPT4All. Counting, comparing and listing from donor or survey data: a tool that calculates rather than reads, such as Quietsense, or a spreadsheet and some patience.

Many organizations end up with two tools: a cloud assistant on an organization plan for writing, and a local tool for anything with names in it.

## Common questions

**Do I need a powerful computer?**

Not especially. A Windows laptop or Mac from the last four or five years with 8 GB of memory will run a small model. 16 GB is more comfortable. Our guide to [AI on your own computer](/guides/ai-on-your-own-computer.html) explains how to check yours.

**Are local models as good as ChatGPT?**

For open-ended writing and general knowledge, no. The largest cloud models are better. For focused tasks on a file you provide, a small model in well-designed software can be just as accurate, and in data questions more so, because the answer is calculated from the file.

**How do I know a "local" app isn't sending my data anyway?**

Turn off your Wi-Fi and use it. If it still works, the AI is local. Then read what the app says it sends for updates, licensing and crash reports. Our [privacy page](/privacy.html) lists exactly what Quietsense sends, which is never your data.
