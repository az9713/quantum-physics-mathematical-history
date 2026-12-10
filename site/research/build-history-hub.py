"""Make the existing documentary narratives easy to find; no new history claims."""
from pathlib import Path
from html import escape
import json,re
from urllib.parse import urlsplit
from bs4 import BeautifulSoup

B=Path(__file__).resolve().parents[1]
portraits=json.loads((B/'production/reviewed-lives.json').read_text(encoding='utf-8'))['portraits']
nodes=json.loads((B/'research/relationship-atlas-verified-edges.json').read_text(encoding='utf-8-sig'))['nodes']
names={x['id'].replace('-','_'):x['name'] for x in nodes}
def link(href,title):
    u=urlsplit(href);p=B/u.path
    assert p.is_file(),href
    if u.fragment:
        assert BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser').find(id=u.fragment),href
    return '<a href="'+escape(href,quote=True)+'">'+escape(title)+'</a>'
def card(title,description,href):
    return '<article class="story"><h3>'+link(href,title)+'</h3><p>'+escape(description)+'</p></article>'
stories=[
 ('Planck: family, music and political choices','Read the household story, the institutional dilemmas of 1933, and the wartime losses.','lives/planck.html#household'),
 ('Born: a school of physics, then exile','Follow Göttingen, dismissal and departure, and the work of building another life.','lives/born.html#gottingen'),
 ('Bohr and Heisenberg in 1941','Read the meeting through its different later accounts and the limits of the surviving evidence.','lives/heisenberg.html#copenhagen1941'),
 ('Einstein: marriage, children and friendship','The family narrative distinguishes documented events from disputed interpretations.','lives/einstein.html#mileva'),
 ('Wu: recognition and exclusion','Follow the experimental career and the public story beyond the famous parity experiment.','lives/wu.html#recognition'),
 ('Nambu: wartime service and rebuilding','Begin with wartime work, then follow the postwar moves and research community.','lives/nambu.html#war')
]
routes=[
 ('Collaboration and disagreement',[
  ('lives/grossmann.html#entwurf','Einstein and Grossmann: the 1912–14 collaboration'),
  ('lives/born.html#matrices','Born, Heisenberg and Jordan: a mechanics made with other people'),
  ('lives/bohr.html#conversation','Bohr: conversation, disagreement and revision'),
  ('lives/einstein.html#bern','Einstein: employment and conversation in Bern')]),
 ('War, migration and institutions',[
  ('lives/born.html#persecution','Born: dismissal and departure'),
  ('lives/bohr.html#occupation','Bohr: refuge, occupation and the 1941 visit'),
  ('lives/heisenberg.html#farmhall','Heisenberg at Farm Hall'),
  ('lives/planck.html#institution','Planck in 1933: people and an institution')]),
 ('Letters and archival documents',[
  ('lives/planck.html#birthday-letter','Planck’s handwritten acknowledgment to Georg Bredig'),
  ('chapters/ch03.html#letter-solovine','Einstein’s greeting to Maurice Solovine'),
  ('lives/grossmann.html#entwurf','The Einstein–Grossmann publication and its division of work'),
  ('prologue.html#huygens-title','A short classical prelude: Huygens’s original title page')]),
 ('Documentary passages inside the physics chapters',[
  ('chapters/ch11.html#paper-and-criticism','11.1 · A paper sent for criticism'),
  ('chapters/ch38.html#history','38.12 · The experiments, letter and research setting'),
  ('chapters/ch50.html#lineage','50.1 · Two questions, two experiments'),
  ('chapters/ch61.html#history','61.8 · Historical development and documentary boundaries')])
]
style='''<style>
:root{color-scheme:dark;--bg:#11161c;--panel:#1a232d;--fg:#e8edf3;--muted:#b0bdcb;--accent:#a9d8ef;--gold:#dec48e;--rule:#354451}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.8 Georgia,serif}main{max-width:1120px;margin:44px auto 80px;padding:0 28px}h1,h2,h3,nav,.eyebrow,label,input{font-family:system-ui,sans-serif}h1{font-size:clamp(2.5rem,6vw,4.6rem);line-height:1.08;letter-spacing:-.04em;max-width:900px}h2{font-size:1.55rem;margin:46px 0 20px;line-height:1.35}h3{font-size:1.05rem;line-height:1.45;margin:0 0 12px}a{color:var(--accent);text-underline-offset:4px}a:focus-visible,input:focus-visible{outline:3px solid var(--gold);outline-offset:4px}.eyebrow{font-size:.78rem;letter-spacing:.13em;text-transform:uppercase;color:var(--gold)}.lead{font-size:1.2rem;max-width:880px}nav{display:flex;flex-wrap:wrap;gap:12px 24px;padding:14px 0;border-block:1px solid var(--rule);font-size:.9rem}.stories,.routes{display:grid;grid-template-columns:1fr 1fr;gap:18px}.story,.route{padding:22px 25px;background:var(--panel);border:1px solid var(--rule);border-radius:5px}.story p{margin:0;color:var(--muted);font-size:.96rem}.route ul{padding-left:20px;margin:0}.route li{margin:10px 0}.portrait-list{columns:3;column-gap:34px;padding-left:22px}.portrait-list li{break-inside:avoid;margin:7px 0}.portrait-list small{display:block;font:12px/1.5 system-ui,sans-serif;color:var(--muted)}.scope{border-left:3px solid var(--gold);padding:12px 20px;margin-top:35px;color:var(--muted)}.search{display:flex;flex-wrap:wrap;align-items:center;gap:12px}input{font-size:16px;padding:11px 14px;max-width:100%;background:var(--panel);color:var(--fg);border:1px solid #657b8d;border-radius:4px}.footer{border-top:1px solid var(--rule);padding-top:18px;margin-top:40px;color:var(--muted);font-size:.88rem}[hidden]{display:none!important}@media(max-width:720px){main{padding:0 18px;margin-top:28px}.stories,.routes{grid-template-columns:1fr}.portrait-list{columns:1}body{font-size:17px}}@media print{body{background:#fff;color:#111;font-size:11pt}main{margin:0;padding:0;max-width:none}nav,.search{display:none}.stories,.routes{grid-template-columns:1fr}.story,.route{background:transparent;break-inside:avoid}.story p,.scope,.footer,.portrait-list small{color:#444}a{color:#111}.eyebrow{color:#444}.portrait-list{columns:2}h2,h3{break-after:avoid}}
</style>'''
out='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The people behind quantum physics · Historical reading routes</title>'+style+'</head><body><main>'
out+='<div class="eyebrow">The historical documentary route</div><h1>The people behind quantum physics</h1><p class="lead">Read the book through its people: families and friendships, collaboration and disagreement, war and migration, institutions and recognition.</p><nav>'+link('index.html','Book index')+link('plan.html','Chapter plan')+link('scientist-relationships.html','Documented relationships')+'<a href="#portraits">All life portraits</a></nav>'
out+='<section class="callout"><h2>Begin with the chronological documentary</h2><p class="lead">'+link('historical-narrative.html','Quantum physics was made in arguments, laboratories, and lives')+'</p><p>A continuous history from 1900 onward: the quantum revolution, collaboration and disagreement, war and exile, postwar symmetry and the discovery of quarks. Follow the cited documents into the individual lives.</p></section>'
out+='<p>The longer biographical narratives are collected in the life portraits. The routes below take you directly to those stories and to documentary passages within the physics chapters. Letters, recollections and archival records are identified in each portrait’s source notes.</p><h2>Six places to start</h2><div class="stories">'+''.join(card(*x) for x in stories)+'</div>'
out+='<h2>Follow a historical thread</h2><div class="routes">'+''.join('<section class="route"><h3>'+escape(title)+'</h3><ul>'+''.join('<li>'+link(href,label)+'</li>' for href,label in entries)+'</ul></section>' for title,entries in routes)+'</div>'
out+='<section id="portraits"><h2>All '+str(len(portraits))+' reviewed life portraits</h2><p>The collection includes all 31 scientists in the book’s quantum core and the supporting relativity portraits that have completed their bounded reviews.</p><div class="search"><label for="person-search">Find a scientist</label><input id="person-search" type="search" placeholder="Name" autocomplete="off"></div><ul class="portrait-list">'
for item in sorted(portraits,key=lambda x:names[x['id']].casefold()):
    name=names[item['id']]
    role='Supporting relativity portrait' if item['id'] in {'minkowski','grossmann','schwarzschild'} else 'Quantum core'
    out+='<li data-person="'+escape(name.casefold(),quote=True)+'">'+link(item['path'],name)+'<small>'+role+'</small></li>'
out+='</ul><p id="filter-status" aria-live="polite"></p></section><p class="scope">Read the source notes with the story. Contemporary documents and later recollections carry different evidential weight; disputed motives and gaps in the record remain explicit. A bounded historical review is not a claim that every archival source has been inspected.</p><p class="footer">'+link('index.html','Return to the chapter index')+' · '+link('bibliography.html','Original publications and documentary sources')+'</p></main>'
out+='''<script>(()=>{const input=document.getElementById('person-search'),items=[...document.querySelectorAll('[data-person]')],status=document.getElementById('filter-status');input.addEventListener('input',()=>{const q=input.value.trim().toLocaleLowerCase();let count=0;for(const item of items){item.hidden=!item.dataset.person.includes(q);if(!item.hidden)count++}status.textContent=q?count+' matching portraits':''})})();</script></body></html>'''
(B/'history.html').write_text(out,encoding='utf-8')
print(json.dumps({'portraits':len(portraits),'curated_entries':len(stories)+sum(len(x[1]) for x in routes),'all_targets_and_fragments_exist':True}))
