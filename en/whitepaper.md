---
layout: single
title: "White paper"
description: "The Startup Capital white paper: how projects, contributions and the public blockchain registry work."
author_profile: false
toc: true
toc_label: "Contents"
ref: whitepaper
lang: en
locale: en
tr: da_aggiornare
permalink: /en/whitepaper/
tr_hash: jxqkfw
---

**Version 0.1 - 2 December 2026.** Project information document. It is not a white paper under the EU MiCA regulation: Startup Capital does not offer or sell crypto-assets, does not collect money and does not propose investments.

## Summary
Startup Capital is an open community where founders publish projects and roles, people with skills work on them, and every contribution is recorded on a public blockchain. The goal is simple: know for certain who did what and when, without relying on an intermediary.

## The problem
- Solo founders struggle to find skilled people willing to work on a project that is still small.
- Contributors often work on a handshake and, if the project grows, have no proof of what they delivered and when.
- Verbal agreements and chats get lost, disputed or rewritten.

## The solution
Three parts, all public and free:
1. **Project showcase.** Each startup has a page with the project, the team and open roles.
2. **Project memo.** Each page follows a fixed one-page structure: problem, solution, for whom, what is needed, what has been done. Five minutes to read.
3. **Contribution registry.** Every delivery (a document, a version, an agreement) gets a digital fingerprint recorded on a blockchain with a certain date.

## How the registry works
- The fingerprint (SHA-256 hash) of each file is computed in the browser: the file never leaves the computer.
- The fingerprint is anchored to a public blockchain (starting with OpenTimestamps on Bitcoin: free, no wallet).
- Only fingerprints, dates and project identifiers go on the registry. Never names, emails or content.
- Anyone can verify: upload the file and the site checks whether its fingerprint is registered and with which date.
- **What it proves:** that the document existed on that date. **What it does not prove:** that the content is true, or who holds the rights to it.

## Contribution credits
They measure each person's recorded work. They are a unit of account, not a financial product:
- they cannot be bought or sold;
- they are not transferable;
- they have no price or economic value;
- they give no right to shares, dividends or anything else. No promise of conversion into anything.

## Open calls and cohorts
Startups join in periodic cycles, in small groups, chosen on the strength of the project memo. A small group allows attention for each project. Method materials (guides, memo templates) are public on the blog.

## Governance and responsibility
The site is run by an independent operator whose identification details are on the About us page. Published projects remain the responsibility of their founders. Startup Capital does not guarantee the outcome of any project.

## What it is not
- It is not an investment offer and does not collect money.
- It does not offer or sell crypto-assets or tokens.
- It does not promise returns, dividends or company shares.
- It is not a crowdfunding platform or a financial intermediary.
- Any financial agreement between founders and contributors is made outside the site, with real contracts and companies and with a professional's help.

## Risks
- **Technical:** anchoring services may change or stop; registered proofs stay verifiable, but new services might need other tools.
- **Privacy:** the fingerprint of a short or predictable document can be guessed; that is why documents are registered with a random code added.
- **Legal:** a document's certain date does not replace a contract. If the project changed nature (money, tokens, shares), a legal review would come first.
- **Project:** startups often fail. No recorded contribution guarantees a result.

## Roadmap
No promised dates: 1) this document (done); 2) a Registry page with in-browser verification (done); 3) first open call; 4) legal review before anything involving money or tokens.

## Versions
Each version of this document gets a fingerprint in the registry. Version 0.1 is already registered: on the Registry page (/en/registry/) you can download the exact text and verify its fingerprint. The history is in the site's public repository.
