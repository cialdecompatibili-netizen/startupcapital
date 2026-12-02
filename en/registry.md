---
layout: single
title: "Registry"
description: "Check whether a file has been registered on a public blockchain: the fingerprint is calculated in your browser."
author_profile: false
ref: registro
lang: en
locale: en
tr: tradotto
permalink: /en/registry/
---

Here you can check whether a file has been registered. The file is not uploaded anywhere: the fingerprint (SHA-256) is calculated in your browser and compared with the public list below.

{% include registro-app.html l="en" %}

## How the proof works
Each entry has a proof file (OpenTimestamps format) anchored to Bitcoin. At first the proof is "pending": confirmation on the blockchain usually takes a few hours. What it proves and what it does not: read [the guide]({{ '/en/blog/guides/how-a-hash-registry-works/' | relative_url }}). The project is explained in the [white paper]({{ '/en/whitepaper/' | relative_url }}).
