---
layout: single
title: "Demo: mercato di quote simulato"
permalink: /demo/
ref: demo
author_profile: false
toc: false
seo_description: "Prova una simulazione di mercato di quote di startup con crediti finti: compra, vendi, lavora per ottenere quote. Nessun denaro."
---

Questa è una **simulazione**. Hai 1000 crediti finti e quattro startup di esempio: puoi comprare e vendere quote finte, oppure **lavorare** (fare un task) per ottenerne. Ogni operazione finisce in un registro a catena di hash, come in una blockchain.

Serve a capire se l'idea funziona e a raccogliere pareri. Se ti piace, [scrivici cosa cambieresti]({{ '/contatti/' | relative_url }}) o leggi come si [pubblica una startup]({{ '/partecipa/' | relative_url }}).

{% include demo-app.html l="it" %}

## Cosa è vero e cosa no
- **Vero:** il meccanismo (prezzo che sale con la domanda, quote guadagnate lavorando, registro che non si può modificare senza che si veda).
- **Finto:** i crediti, le quote, le startup d'esempio. Niente denaro, niente società, niente diritti.
- Il contratto per provarlo su una rete di test è nel [repository](https://github.com/cialdecompatibili-netizen/startupcapital/blob/main/contracts/StartupCapitalDemo.sol) (non ancora collaudato).
