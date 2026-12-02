---
layout: single
title: "Registro"
permalink: /registro/
ref: registro
author_profile: false
toc: false
seo_description: "Verifica se un file è stato registrato su blockchain pubblica: l'impronta si calcola nel tuo browser."
---

Qui puoi verificare se un file è stato registrato. Il file non viene caricato da nessuna parte: l'impronta (SHA-256) si calcola nel tuo browser e si confronta con l'elenco pubblico qui sotto.

{% include registro-app.html l="it" %}

## Come funziona la prova
Ogni voce ha un file di prova (formato OpenTimestamps) ancorato a Bitcoin. All'inizio la prova è «in attesa»: la conferma sulla blockchain richiede di solito alcune ore. Cosa prova e cosa no: leggi [la guida]({{ '/blog/guide/registro-con-hash-come-funziona/' | relative_url }}). Il progetto è spiegato nel [white paper]({{ '/whitepaper/' | relative_url }}).
