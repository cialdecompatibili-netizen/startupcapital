---
layout: single
title: "Demo: simulated share market"
description: "Try a simulated startup share market with fake credits: buy, sell, work to earn shares. No money."
author_profile: false
ref: demo
lang: en
locale: en
tr: tradotto
permalink: /en/demo/
---

This is a **simulation**. You get 1000 fake credits and four example startups: you can buy and sell fake shares, or **work** (do a task) to earn them. Every operation goes into a hash-chain registry, like on a blockchain.

It helps us see whether the idea works and gather opinions. If you like it, [tell us what you would change]({{ '/en/contact/' | relative_url }}) or read how to [publish a startup]({{ '/en/join/' | relative_url }}).

{% include demo-app.html l="en" %}

## What is real and what is not
- **Real:** the mechanism (price rising with demand, shares earned by working, a registry that cannot be altered without it showing).
- **Fake:** the credits, the shares, the example startups. No money, no company, no rights.
- The contract to try it on a test network is in the [repository](https://github.com/cialdecompatibili-netizen/startupcapital/blob/main/contracts/StartupCapitalDemo.sol) (not yet tested).
