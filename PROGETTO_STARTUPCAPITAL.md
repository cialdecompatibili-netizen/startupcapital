# Startup Capital - logica del sito (leggere prima di lavorare)

Sito: startupcapital.ipermark.com (repo startupcapital, clone di mistraltemplate1). NON e' il sito crypto.

## Idea
Marketplace per startupper, stile "venture capital" aperto a tutti. Tre tipi di utente:
1. **Chi cerca lavoro** in una startup.
2. **Chi vuole comprare una parte** (una percentuale) di una startup: l'investitore.
3. **Chi vuole lavorare in cambio di una percentuale** (equity/sweat equity) invece che di uno stipendio.
Le startup si pubblicano con la quota in vendita e/o i ruoli aperti.

## Menu
- Voce **Investi** (IT `/investi/`, EN `/en/invest/`): pagina con il bottone per acquistare una percentuale di una startup.
- Il resto del menu resta quello del template (Home, Servizi, Blog, Shop, Chi siamo, Contatti).

## Da fare (ordine)
1. Pagina Investi con i 3 percorsi (investire, lavorare, lavorare per una percentuale). FATTO: bozza.
2. Collezione `_startup` (una pagina per startup: nome, settore, percentuale in vendita, prezzo, ruoli aperti) con admin, come `_servizi` in `admin/js/collezioni.js` (nuova voce nell'oggetto C + `collections:` in `_config.yml` + layout lista).
3. Bottone "Investi" su ogni scheda startup (per ora porta ai contatti; pagamento reale da decidere con Mirco).
4. Sezione offerte di lavoro / lavoro per percentuale.

## Regole
- Percentuali, prezzi e valutazioni: solo segnaposto finche' Mirco non conferma. Niente cifre inventate.
- Testi legali (rischio, normativa sulle quote) da definire con Mirco: non inventarli.
