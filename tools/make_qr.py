#!/usr/bin/env python3
"""Génère qr.html (planche imprimable de QR codes) à partir de data/talks.json.
Usage : pip install segno && python3 tools/make_qr.py [URL_DE_BASE]
Chaque QR ouvre programme.html#<id> (résumé, horaire, salle, travaux proches)."""
import json, sys, html, pathlib, segno
root = pathlib.Path(__file__).resolve().parent.parent
base = (sys.argv[1] if len(sys.argv) > 1 else 'https://sofyansbahi.github.io/cig2026/').rstrip('/') + '/'
talks = json.loads((root / 'data/talks.json').read_text(encoding='utf-8'))
DS = {'2026-12-18': 'Ven. 18 déc.', '2026-12-19': 'Sam. 19 déc.'}
def svg(url):
    return segno.make(url, error='m', micro=False).svg_inline(scale=4, border=2, dark='#0b2239', omitsize=True)
def card(url, big, small, extra=''):
    return f'<div class="c{extra}"><div class="q">{svg(url)}</div><b>{html.escape(big)}</b><small>{html.escape(small)}</small></div>'
gen = card(base + 'programme.html', 'Programme & abstract book', 'Scannez · fonctionne hors ligne', ' g') + \
      card(base + 'constellation.html', 'Constellation du CIG 2026', 'Explorez les travaux', ' g')
def key(t): return (t['type'] == 'poster', t['day'] or '', t['time'] or '', t['id'])
posters = [t for t in talks if t['type'] == 'poster']
orals = [t for t in talks if t['type'] == 'oral']
def tc(t):
    first = t['authors'].replace(' and ', ',').replace(' et ', ',').split(',')[0].strip(' .')
    ttl = t['title'].capitalize()
    return ttl if len(ttl) < 110 else ttl[:107].rsplit(' ', 1)[0] + '…'
def sect(title, lst, kind):
    out = f'<h2>{title}</h2><div class="grid">'
    for t in lst:
        first = t['authors'].replace(' and ', ',').replace(' et ', ',').split(',')[0].strip(' .')
        meta = f"{DS[t['day']]} {t['time'].replace('-', '–')} · {t['room']}" if t['day'] else 'Session posters'
        out += card(f"{base}programme.html#{t['id']}", first, meta + ' — ' + tc(t))
    return out + '</div>'
page = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>QR codes — CIG 2026</title>
<meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{font:13px/1.35 system-ui,sans-serif;margin:18px;color:#14212e}}h1{{font-size:20px}}h2{{margin:26px 0 8px;page-break-before:auto}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}}
.c{{border:1px solid #cbd5df;border-radius:10px;padding:10px;text-align:center;break-inside:avoid}}
.c.g{{max-width:260px}} .q svg{{width:150px;height:150px;display:block;margin:0 auto 6px}} .c.g .q svg{{width:200px;height:200px}}
.c b{{display:block;font-size:13px}} .c small{{display:block;color:#566a7d;margin-top:3px;font-size:11px}}
@media print{{body{{margin:8mm}}.grid{{grid-template-columns:repeat(3,1fr)}}h1,.no{{display:none}}}}</style></head><body>
<h1>QR codes du CIG 2026</h1><p class="no">Imprimez cette page (Ctrl+P). Les QR « programme » et « constellation » vont sur les badges / écrans ; chaque communication a son QR à placer sur le poster ou dans la salle. Base : {html.escape(base)}</p>
<h2>QR généraux</h2><div class="grid">{gen}</div>{sect('Posters', posters, 'p')}{sect('Communications orales', sorted(orals, key=key), 'o')}</body></html>'''
(root / 'qr.html').write_text(page, encoding='utf-8')
print('qr.html :', len(talks), 'communications + 2 QR généraux')
