---
layout: single
title: "Come provare che un documento esiste, senza mostrarlo"
date: 2026-12-02
permalink: /blog/guide/registro-con-hash-come-funziona/
excerpt: "Cos'è un hash, cosa prova una blockchain pubblica e cosa invece non può provare."
categories:
  - Guide
ref: registro-con-hash-come-funziona
---

Quando consegni un lavoro, a volte vuoi poter dire dopo: "questo file esisteva già il giorno X". Un registro con hash lo permette senza pubblicare il file.

## Cos'è un hash
Un hash è un'impronta: un codice di poche decine di caratteri calcolato dal contenuto di un file. Se cambi anche una virgola, il codice cambia completamente. Dal codice non si può ricostruire il file.

## Cosa si registra
Si registra solo l'impronta, ancorata a una blockchain pubblica, che dà una **data certa**. Il file resta con te. Nessun nome, nessun contenuto.

## Come si verifica
Chi ha il file ne ricalcola l'impronta e controlla se è nel registro e con quale data. Se coincide, il file è identico a quello registrato.

## Cosa prova e cosa no
- **Prova:** quel file esisteva in quella data.
- **Non prova:** che il contenuto sia vero, che tu ne sia l'autore o che tu ne abbia i diritti.
- Un registro non sostituisce un contratto: per gli accordi economici serve un professionista.

## Un accorgimento
L'impronta di un testo molto breve o prevedibile può essere indovinata provando le possibilità. Per questo conviene aggiungere al documento un codice casuale lungo prima di calcolare l'impronta, e conservarlo con il file.
