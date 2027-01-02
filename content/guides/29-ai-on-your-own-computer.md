---
title: "\"AI that runs on your own computer,\" explained in plain English"
description: What it means when an app says its AI runs on your computer, how to test the claim, and how to check whether your computer can do it.
section: AI basics
---
When a product says its AI "runs on your computer," it means the model is a file on your hard drive, and your own processor does the work. ChatGPT and Claude don't work that way. They run in a data center, and your files have to go there. You can test the claim by turning off your Wi-Fi and asking the app a question.

## What an AI model actually is

An AI model is a very large file of numbers. Those numbers were produced by training on huge amounts of text, and they encode patterns in language. When you ask a question, software uses that file to work out, word by word, a likely response.

The biggest models are hundreds of gigabytes or more and need racks of specialized chips. That's why ChatGPT, Claude and Gemini run in data centers.

Smaller models, a few gigabytes in size, can run on an ordinary laptop. Companies like Google, Microsoft, Meta and Mistral release smaller models that anyone can download. They know less than the giant ones, but they do narrow tasks well.

## What "running locally" means

When an AI app runs locally:

1. You download the model file once, like installing any large program.
2. When you ask a question, the app runs the model on your own computer's processor and memory.
3. Your files are read from your own disk.
4. The answer is produced on your machine.

If it still answers with the Wi-Fi off, the AI is running locally.

## What it means for privacy

With a cloud tool, you rely on the provider's settings and contract to control who sees your data and how long it's kept. With local AI the data isn't sent, so the provider has nothing to store, train on or lose in a breach.

The app around the model may still go online to check for updates, verify a license or send crash reports. Ask the maker what it sends. You should be able to confirm that your data isn't part of it.

## What you give up

- **General knowledge** is thinner. Don't ask a small local model about obscure history.
- **Long, polished writing** is weaker. A grant narrative from scratch is better done with a big cloud model (using non-sensitive inputs).
- **Speed** depends on your computer. An answer might take a few seconds on a recent laptop, longer on an older one.

They're better suited to counting and comparing records, sorting comments into themes, finding duplicates and pulling facts out of a document. For anything with numbers, look for a tool that calculates the answer from your data, because a model that reads rows and estimates will get it wrong.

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

If your organization is replacing computers anyway, 16 GB of memory is a good target.

## How Quietsense uses this

Quietsense is a desktop app for Windows and Mac that runs its AI model on your computer. It needs 8 GB of memory, and on machines with 12 GB or more it uses a larger, more accurate model. The model is a one-time download of 2.5 to 5 GB. After setup, you can ask questions about your donor, program and survey files with the Wi-Fi off. The app only goes online for license checks and updates, and those never include your data.
