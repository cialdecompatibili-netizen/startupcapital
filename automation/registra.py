import io, os, sys, json, hashlib, datetime, argparse, subprocess
from opentimestamps.core.timestamp import Timestamp, DetachedTimestampFile
from opentimestamps.core.op import OpSHA256, OpAppend
from opentimestamps.core.notary import PendingAttestation, BitcoinBlockHeaderAttestation
from opentimestamps.core.serialize import StreamSerializationContext, StreamDeserializationContext
from opentimestamps.calendar import RemoteCalendar

# GUIDA-SVILUPPO: REGISTRA UN DOCUMENTO NEL REGISTRO (impronta SHA-256 ancorata a Bitcoin con OpenTimestamps, senza il client ufficiale `ots`
# che su Windows con Python 3.14 non parte: qui si usa solo la libreria `opentimestamps`, pip install opentimestamps).
# Uso, dalla radice del sito:
#   python automation/registra.py add prove/nome.txt "Titolo leggibile" [--versione 0.1]   -> crea prove/nome.txt.ots e aggiunge la voce a _data/registro.json
#   python automation/registra.py aggiorna                                                  -> chiede ai calendari la conferma Bitcoin (di solito dopo qualche ora) e aggiorna lo stato
# Il file in prove/ deve essere TESTO PURO senza front matter (Jekyll altrimenti lo elabora e i byte cambiano) e non va piu' modificato:
# se cambia, e' un nuovo documento (nuova versione, nuova voce). .gitattributes ha `prove/* -text` per evitare conversioni a capo.
# La pagina /registro/ legge /registro.json (generato da _data/registro.json) e confronta l'impronta calcolata nel browser.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, '_data', 'registro.json')
CAL = ("https://alice.btc.calendar.opentimestamps.org", "https://bob.btc.calendar.opentimestamps.org", "https://finney.calendar.eternitywall.com")

def carica():
    if not os.path.exists(REG): return {"voci": []}
    return json.load(io.open(REG, encoding='utf-8'))
def salva(d):
    io.open(REG, 'w', encoding='utf-8', newline='\n').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def timbra(p):
    with open(p, 'rb') as fd:
        f = DetachedTimestampFile.from_fd(OpSHA256(), fd)
    nonce = f.timestamp.ops.add(OpAppend(os.urandom(16)))   # nonce casuale: i calendari non vedono l'impronta vera
    leaf = nonce.ops.add(OpSHA256()); ok = 0
    for u in CAL:
        try: leaf.merge(RemoteCalendar(u).submit(leaf.msg, timeout=25)); ok += 1
        except Exception as e: print('calendario non raggiunto', u, type(e).__name__)
    if not ok: sys.exit('nessun calendario ha risposto: riprova')
    with open(p + '.ots', 'wb') as out: f.serialize(StreamSerializationContext(out))
    return ok

def trova(ts, msg):
    if ts.msg == msg: return ts
    for t in ts.ops.values():
        r = trova(t, msg)
        if r: return r

def aggiorna_ots(p):
    with open(p, 'rb') as fd: f = DetachedTimestampFile.deserialize(StreamDeserializationContext(fd))
    for msg, att in list(f.timestamp.all_attestations()):
        if isinstance(att, PendingAttestation):
            try: trova(f.timestamp, msg).merge(RemoteCalendar(att.uri).get_timestamp(msg, timeout=25))
            except Exception: pass     # ancora non confermato: normale nelle prime ore
    with open(p, 'wb') as out: f.serialize(StreamSerializationContext(out))
    return any(isinstance(a, BitcoinBlockHeaderAttestation) for _, a in f.timestamp.all_attestations())

ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='c', required=True)
a1 = sp.add_parser('add'); a1.add_argument('file'); a1.add_argument('titolo'); a1.add_argument('--versione', default='')
sp.add_parser('aggiorna')
a = ap.parse_args()
d = carica()
if a.c == 'add':
    p = os.path.join(ROOT, a.file) if not os.path.isabs(a.file) else a.file
    h = sha(p)
    if any(v['hash'] == h for v in d['voci']): sys.exit('gia registrato: ' + h)
    n = timbra(p)
    nome = os.path.basename(p)
    d['voci'].append({"titolo": a.titolo, "versione": a.versione, "data": datetime.date.today().isoformat(), "hash": h,
                      "testo": "prove/" + nome, "ots": "prove/" + nome + ".ots", "stato": "in_attesa"})
    salva(d); print('registrato', nome, h, 'calendari:', n)
else:
    for v in d['voci']:
        if v['stato'] != 'confermato' and aggiorna_ots(os.path.join(ROOT, v['ots'])):
            v['stato'] = 'confermato'; print('confermato su Bitcoin:', v['titolo'])
        else: print(v['stato'], v['titolo'])
    salva(d)
