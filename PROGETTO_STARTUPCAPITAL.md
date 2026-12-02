# Startup Capital - logica del sito (leggere prima di lavorare)

Sito: startupcapital.ipermark.com (repo startupcapital, clone di mistraltemplate1). NON e' il sito crypto.

## Idea
Community aperta per startupper, tutta la gestione su blockchain pubblica. Il blog attrae founder e collaboratori; le startup pubblicano progetti e ruoli; chi contribuisce registra il lavoro.
- **Founder**: pubblica progetto e ruoli (admin > Startup).
- **Contributori**: lavorano ai progetti; ogni contributo ha un hash registrato su chain pubblica (data certa, nessun dato personale).
- **Crediti di contributo**: misurano il lavoro svolto. NON si comprano, NON si vendono, NON si trasferiscono, nessun prezzo.

## Paletti legali (decisi dopo ricerca, 02/12/2026) - NON ROMPERE
- In Italia e' "prodotto finanziario" cio' che ha insieme: impiego di capitale + aspettativa di rendimento finanziario + rischio sul capitale (TUF art. 1 c.1 lett. u; Consob). Se manca anche uno solo dei tre, non e' prodotto finanziario. Offrire al pubblico un prodotto finanziario senza prospetto e' vietato (Consob ha vietato diverse offerte cripto).
- MiCA: un'offerta al pubblico di cripto-attivita' richiede white paper notificato, salvo eccezioni (es. gratuita, utility su servizio gia' esistente, soglie di persone/importi). Un token con valore economico o scambiabile va valutato con un legale.
- Quindi sul sito: NIENTE vendita di percentuali/quote, NIENTE rendimenti, NIENTE pagamenti, NIENTE token negoziabili, NIENTE parole tipo "investi" o "compra una quota".
- Quote reali = societa' reale (SRL), accordi fuori dal sito con professionista. La blockchain qui fa solo da registro di prova (hash), mai da titolo di proprieta'.
- Prima di qualsiasi token trasferibile o raccolta di denaro: parere di un avvocato (diritto dei mercati finanziari/cripto).

## Stato (02/12/2026)
- FATTO: tema blu (personalizza_clone.py), home nuova IT+EN, Chi siamo, Partecipa/Join, Startup (admin con stato, sito, ruoli aperti + layout `_layouts/startup.html`), White paper v0.1, Registro (`/registro/`, `/en/registry/`), 3 articoli, via i segnaposto Servizi.
- REGISTRO: `python automation/registra.py add prove/<file>.txt "Titolo" --versione X` timbra su Bitcoin (OpenTimestamps via libreria, il client `ots` non parte su Windows/Python 3.14) e aggiunge la voce a `_data/registro.json`. Dopo alcune ore: `python automation/registra.py aggiorna` per la conferma. I file in `prove/` sono testo puro e non si modificano mai (nuova versione = nuova voce).
- DA FARE (serve Mirco): `gestore_nome` / `gestore_dati` in `_config.yml` (il white paper rimanda a Chi siamo), `email` (il modulo contatti usa gia' il worker contatti-form), prima startup vera, parere legale prima di denaro/token.
- Ricavi (da valutare col legale): servizi a pagamento ai founder (pitch deck, sito, consulenza), contenuti. Non commissioni su quote.
