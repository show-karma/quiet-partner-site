---
title: "\"AI that runs on your own computer,\" explained in plain English"
description: What it means for an AI model to run locally, why it keeps data private, what kind of computer you need, and how to check whether yours is up to it.
section: AI basics
---
Most people's picture of AI is a website: you type into ChatGPT or Claude, and somewhere far away a huge computer works out an answer. So when a product says its AI "runs on your computer," it's fair to wonder what that means and whether it's really true.

Here's a plain explanation, without jargon.

## What an AI model actually is

An AI model like the ones behind ChatGPT is, at heart, a very large file of numbers. Those numbers were produced by training on huge amounts of text, and they encode patterns in language. When you ask a question, software uses that file to work out, word by word, a likely response.

The biggest models are hundreds of gigabytes or more and need racks of specialized chips. That's why ChatGPT, Claude and Gemini run in data centers.

But models come in many sizes. Smaller ones, a few gigabytes, can run on an ordinary laptop. Companies like Google, Microsoft, Meta and Mistral release smaller models that anyone can download. They're not as broadly knowledgeable as the giant ones, but they're surprisingly capable at focused tasks.

## What "running locally" means

When an AI app runs locally:

1. You download the model file once, like installing any large program.
2. When you ask a question, the app runs the model on your own computer's processor and memory.
3. Your files are read from your own disk.
4. The answer is produced on your machine.

At no point does your question or your file need to travel over the internet. You can test this yourself: turn off your Wi-Fi and ask a question. If it still works, the AI is running locally.

## Why that matters for privacy

With a cloud AI tool, privacy depends on trust: what the provider does with your data, how long it keeps it, who else can access it, what its settings and contracts say. Those can be fine, but they're promises.

With local AI, the data simply isn't sent. There's nothing for the provider to store, train on or lose in a breach. For a nonprofit holding donor gift histories, client case notes or survey responses with personal details, that removes the hardest question.

One caveat: the app around the model may still use the internet for other things, such as checking for updates, verifying a license, or sending crash reports. A trustworthy local app tells you exactly what it sends and lets you confirm that your data isn't part of it.

## What you give up

Smaller models are less capable than the largest cloud models in some ways:

- **General knowledge** is thinner. Don't ask a small local model about obscure history.
- **Long, polished writing** is weaker. A grant narrative from scratch is better done with a big cloud model (using non-sensitive inputs).
- **Speed** depends on your computer. An answer might take a few seconds on a recent laptop, longer on an older one.

What they do well is the kind of work where your files are the point: counting and comparing records, sorting comments into themes, finding duplicates, pulling facts out of a document. Well-designed local tools calculate answers from your data directly rather than relying on what the model "remembers," which helps accuracy a lot.

## Can your office computer run it?

For most small models, here's a rough guide:

| | Minimum | Comfortable |
|---|---|---|
| Memory (RAM) | 8 GB | 16 GB or more |
| Free disk space | 5 GB | 10 GB or more |
| Age | About 5 years or newer | 3 years or newer |
| Operating system | Recent Windows 10 or 11, or macOS | Windows 11, or a Mac with Apple silicon (M1 or later) |

To check your memory:

- **Windows:** Settings, System, About. Look for "Installed RAM."
- **Mac:** Apple menu, About This Mac. Look for "Memory."

A few notes:

- **Macs with Apple silicon** (M1, M2, M3, M4 and later) are particularly good at running local models, because the processor and memory are designed in a way that suits them.
- **Windows PCs with a dedicated graphics card** (NVIDIA or AMD) run models faster. Many office laptops don't have one, and that's fine; the model runs on the main processor, just more slowly.
- **Chromebooks and tablets** generally can't run local models in a useful way.
- **Very old machines with 4 GB of memory** will struggle. If that's what you have, local AI may not be practical yet.

If your organization is replacing computers anyway, 16 GB of memory is a good target. It costs little extra and makes local AI comfortable.

## How Quietsense uses this

Quietsense is a desktop app for Windows and Mac that runs its AI model on your computer. It needs 8 GB of memory, and on machines with 12 GB or more it uses a larger, more accurate model. The model is a one-time download of 2.5 to 5 GB. After setup, you can ask questions about your donor, program and survey files with the Wi-Fi off. The app only goes online for license checks and updates, and those never include your data.
