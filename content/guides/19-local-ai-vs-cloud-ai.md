---
title: "Local AI vs cloud AI: what nonprofits should know"
description: The practical difference between AI that runs on a vendor's servers and AI that runs on your own computer, with the trade-offs in privacy, quality, cost and hardware.
section: AI basics
---
When people say "AI" today they usually mean a cloud service: ChatGPT, Claude, Gemini, Copilot. You type into a browser or app, your words and files travel to the company's data center, a very large model running on specialized hardware produces an answer, and the answer comes back.

There's another option that has become practical in the last couple of years: a smaller AI model that runs entirely on your own computer. Nothing travels anywhere. For nonprofits holding sensitive donor or client information, the difference matters.

## How each one works

**Cloud AI.** The model lives on the provider's servers. Your computer is just a window into it. You get access to the largest, most capable models, and you need an internet connection. Everything you type or upload is sent to the provider.

**Local AI.** The model is downloaded once (typically a few gigabytes) and runs on your laptop or desktop. Your files are read from your own disk and the answers are produced on your machine. It works with the Wi-Fi off. Nothing is sent to anyone.

## The trade-offs

| | Cloud AI | Local AI |
|---|---|---|
| Where your data goes | Vendor's servers | Stays on your computer |
| Model size and general ability | Largest models; best at open-ended writing and reasoning | Smaller models; good at focused tasks |
| Internet needed | Always | Only to install and update |
| Hardware | Any device with a browser | A reasonably recent computer with enough memory |
| Cost | Monthly subscription per user | Usually a license or free open-source software |
| Speed | Fast, depends on connection and load | Depends on your computer; a few seconds to a minute |
| Privacy questions to answer | Training settings, retention, subprocessors, data agreements | Mostly none, as long as the app itself doesn't send data |

## What local AI is good at

Smaller models running on a laptop won't match the best cloud models at writing a polished grant narrative from scratch. But they're very capable at focused jobs, especially when the software around them is built for that job:

- Answering questions about a spreadsheet: totals, counts, who gave last year but not this year
- Sorting survey comments into themes
- Spotting duplicates and typos in a list
- Summarizing a document you already have
- Pulling specific facts out of a file

These are exactly the jobs where the files are most sensitive: donor exports, intake records, case notes, survey responses with personal details.

## What you need to run it

Requirements depend on the model and the software, but as a rough guide:

- **Memory (RAM):** 8 GB is the practical minimum for small models; 16 GB or more is comfortable. On a Mac with Apple silicon, the unified memory works well for this.
- **Disk space:** a few gigabytes per model.
- **Processor:** most computers from the last four or five years will work. A dedicated graphics card or Apple silicon makes it noticeably faster.

To check memory on Windows, open Settings, System, About, and look at "Installed RAM." On a Mac, Apple menu, About This Mac.

## Ways to run local AI

- **General-purpose tools** like LM Studio, Ollama or GPT4All let you download open models (from Google, Meta, Microsoft, Mistral and others) and chat with them. They're free, flexible, and aimed at technically comfortable users. You'll need to figure out which model to use and how to get your files into it. Our [comparison of private AI tools](/guides/private-ai-tools-for-nonprofits.html) goes through each one.
- **Purpose-built apps** wrap a local model in software designed for a specific job. Quietsense is one of these: it's built for nonprofit donor, program and survey data, handles importing messy exports, checks its own answers, and never sends your data anywhere.

## Common questions

**Is local AI really private?**

The model itself doesn't send anything. But the app around it might, for updates, licensing, crash reports or analytics. Check what any local app sends over the network. A good one will tell you exactly.

**Is it as accurate?**

For general knowledge and creative writing, the big cloud models are better. For answering questions about a file you give it, a well-designed local tool can be very accurate, partly because it can calculate answers from your data directly rather than "remembering" them.

**Will it slow down my computer?**

While it's answering, yes, it uses a lot of memory and processor. Between questions, a well-built app releases most of it.

**Can several staff use it?**

Each person runs it on their own computer, on files they have access to. There's no shared server to manage.

## A sensible way to use both

Most organizations end up using both:

- **Cloud AI** (on an organization plan) for writing, brainstorming, summarizing public documents and working with totals or de-identified data.
- **Local AI** for anything with names, contact details, gift histories, case notes or other personal information.

That split lets staff get the benefits of the big models without having to make a judgment call every time someone opens the donor file.
