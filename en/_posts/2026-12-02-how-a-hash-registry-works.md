---
layout: single
title: "How to prove a document exists, without showing it"
date: 2026-12-02
permalink: /en/blog/guides/how-a-hash-registry-works/
excerpt: "What a hash is, what a public blockchain proves and what it cannot prove."
categories:
  - Guides
ref: registro-con-hash-come-funziona
tr: tradotto
tr_hash: 1r15og2
---

When you deliver work, you sometimes want to be able to say later: "this file already existed on day X". A hash registry allows that without publishing the file.

## What a hash is
A hash is a fingerprint: a code of a few dozen characters computed from a file's content. Change a single comma and the code changes completely. You cannot rebuild the file from the code.

## What gets recorded
Only the fingerprint is recorded, anchored to a public blockchain, which gives a **certain date**. The file stays with you. No names, no content.

## How to verify
Whoever has the file recomputes its fingerprint and checks whether it is in the registry and with which date. If it matches, the file is identical to the registered one.

## What it proves and what it does not
- **Proves:** that file existed on that date.
- **Does not prove:** that the content is true, that you are the author or that you hold the rights.
- A registry does not replace a contract: for financial agreements you need a professional.

## One precaution
The fingerprint of a very short or predictable text can be guessed by trying possibilities. So add a long random code to the document before computing the fingerprint, and keep it with the file.
