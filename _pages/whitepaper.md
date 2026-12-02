---
layout: single
title: "White paper"
permalink: /whitepaper/
ref: whitepaper
author_profile: false
toc: true
toc_label: "Indice"
seo_description: "Il white paper di Startup Capital: come funzionano progetti, contributi e registro su blockchain pubblica."
---

**Versione 0.1 - 2 dicembre 2026.** Documento informativo del progetto. Non è un white paper ai sensi del regolamento europeo MiCA: Startup Capital non offre né vende cripto-attività, non raccoglie denaro e non propone investimenti.

## Sintesi
Startup Capital è una community aperta dove i founder pubblicano progetti e ruoli, chi ha competenze ci lavora, e ogni contributo viene registrato su una blockchain pubblica. Lo scopo è semplice: sapere con certezza chi ha fatto cosa e quando, senza dipendere da un intermediario.

## Il problema
- I founder da soli faticano a trovare persone competenti disposte a lavorare a un progetto ancora piccolo.
- Chi collabora spesso lo fa sulla parola e, se il progetto cresce, non ha nessuna prova di quello che ha consegnato e quando.
- Gli accordi verbali e le chat si perdono, si contestano o si riscrivono.

## La soluzione
Tre parti, tutte pubbliche e gratuite:
1. **Vetrina dei progetti.** Ogni startup ha una scheda con il progetto, il team e i ruoli aperti.
2. **Memo di progetto.** Ogni scheda segue una struttura fissa di una pagina: problema, soluzione, per chi, cosa serve, cosa è stato fatto. Si legge in cinque minuti.
3. **Registro dei contributi.** Ogni consegna (un documento, una versione, un accordo) riceve un'impronta digitale registrata su blockchain, con data certa.

## Come funziona il registro
- Di ogni file si calcola l'impronta (hash SHA-256) direttamente nel browser: il file non lascia il computer.
- L'impronta viene ancorata a una blockchain pubblica (si parte da OpenTimestamps su Bitcoin: gratuito e senza wallet).
- Sul registro finiscono solo impronte, date e identificativi del progetto. Mai nomi, email o contenuti.
- Chiunque può verificare: carica il file e il sito controlla se la sua impronta è registrata e con quale data.
- **Cosa prova:** che quel documento esisteva in quella data. **Cosa non prova:** che il contenuto sia vero, né chi ne sia il titolare di diritti.

## Crediti di contributo
Misurano il lavoro registrato di ciascuno. Sono un'unità di conto, non un prodotto finanziario:
- non si comprano e non si vendono;
- non sono trasferibili;
- non hanno prezzo né valore economico;
- non danno diritto a quote, dividendi o altro. Nessuna promessa di conversione in niente.

## Open call e coorti
Le startup entrano a cicli periodici, in gruppi piccoli, scelte in base al memo di progetto. Un gruppo piccolo permette di dare attenzione a ogni progetto. I materiali di metodo (guide, modelli di memo) sono pubblici nel blog.

## Governance e responsabilità
Il sito è gestito da un operatore indipendente, i cui dati identificativi sono riportati nella pagina Chi siamo. I progetti pubblicati restano responsabilità dei rispettivi founder. Startup Capital non garantisce l'esito di nessun progetto.

## Cosa non è
- Non è un'offerta di investimento e non raccoglie denaro.
- Non offre né vende cripto-attività o token.
- Non promette rendimenti, dividendi o quote di società.
- Non è una piattaforma di crowdfunding né un intermediario finanziario.
- Eventuali accordi economici tra founder e collaboratori si concludono fuori dal sito, con contratti e società reali e con l'assistenza di un professionista.

## Rischi
- **Tecnici:** i servizi di ancoraggio possono cambiare o interrompersi; le prove già registrate restano verificabili, ma i nuovi servizi potrebbero richiedere altri strumenti.
- **Privacy:** l'impronta di un documento breve o prevedibile può essere indovinata; per questo si registra l'impronta di documenti con un codice casuale aggiunto.
- **Giuridici:** la data certa di un documento non sostituisce un contratto. Se il progetto cambiasse natura (denaro, token, quote) servirebbe prima una valutazione legale.
- **Di progetto:** le startup falliscono spesso. Nessun contributo registrato garantisce un risultato.

## Roadmap
Senza date promesse: 1) questo documento (fatto); 2) pagina Registro con verifica nel browser (fatta); 3) prima open call; 4) revisione legale prima di ogni novità che coinvolga denaro o token.

## Versioni
Ogni versione di questo documento riceve un'impronta nel registro. La versione 0.1 è già registrata: nella pagina Registro (/registro/) puoi scaricare il testo esatto e verificarne l'impronta. La cronologia è nel repository pubblico del sito.
