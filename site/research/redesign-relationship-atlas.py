"""Replace the crowded force map with stable historical columns and progressive links."""
from pathlib import Path
import re
B=Path(__file__).resolve().parents[1]
p=B/'research/scientist-relationships-template.html'
s=p.read_text(encoding='utf-8')
backup=B/'research/scientist-relationships-template-v1.html'
if not backup.exists(): backup.write_text(s,encoding='utf-8')
css="""
:root{color-scheme:dark;--bg:#101a28;--surface:#172639;--line:#34465c;--fg:#edf2f7;--muted:#b0bfd0;--gold:#e6bf7d;--cyan:#80d0e1}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 Aptos,'Segoe UI',sans-serif}a{color:var(--cyan);text-underline-offset:3px}button,select,input{font:inherit}button,select,input[type=search]{color:var(--fg);background:#1b2d43;border:1px solid #50657e;border-radius:5px;min-height:40px}button{padding:7px 12px;cursor:pointer}button:hover{border-color:var(--cyan)}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--gold);outline-offset:3px}[hidden]{display:none!important}
.wrap{max-width:1740px;margin:auto;padding:22px 28px 44px}.top{display:flex;justify-content:space-between;gap:20px;align-items:center}.back{font-size:13px}.exports{display:flex;gap:7px;flex-wrap:wrap}.exports button{min-height:34px;font-size:12px;padding:5px 9px}
.intro{margin:23px 0 10px}h1{font:normal clamp(1.9rem,3vw,2.7rem)/1.15 Constantia,Georgia,serif;letter-spacing:-.02em;margin:0 0 10px}h1 span{display:inline}.intro p{max-width:94ch;color:var(--muted);margin:0}.status{font-size:12px;color:var(--muted);margin:9px 0 18px}.status strong{color:var(--fg)}
.tabs{display:flex;gap:8px;border-bottom:1px solid var(--line);padding-bottom:8px;margin-bottom:15px}.tabs button{border-color:transparent;background:transparent;border-radius:0}.tabs button[aria-selected=true]{border-bottom:3px solid var(--gold);color:var(--gold)}
.workspace{display:flex;flex-direction:column;gap:15px}.filters,.stage,.inspector{width:100%;min-width:0}.filters h2{display:none}.filter-summary{cursor:pointer;font-size:14px;color:var(--cyan);display:list-item}.filter-content{display:grid;grid-template-columns:2fr 1.3fr 1fr 1.5fr auto;gap:13px;padding:16px;background:var(--surface);border:1px solid var(--line);border-radius:7px;margin-top:10px}.field span{display:block;font-size:12px;color:var(--muted);margin-bottom:5px}input[type=search],select{width:100%;padding:8px}.scope{align-self:center}.check{display:flex;gap:8px;align-items:center;min-height:31px;font-size:13px;cursor:pointer}.check input{accent-color:var(--cyan);width:16px;height:16px;margin:0;flex:none}.scope small{font-size:11px;color:var(--muted)}.types{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:3px 20px;border-top:1px solid var(--line);padding-top:10px}.swatch{width:20px;height:2px;display:inline-block;flex:none}.tour-list{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:7px;align-items:center}.tour-list h3{font-size:13px;margin:0 8px 0 0}.tour-list button{font-size:12px;min-height:34px;background:transparent}.reset{font-size:13px;align-self:center}
.stage-tools{display:flex;justify-content:space-between;gap:15px;align-items:center;flex-wrap:wrap;margin-bottom:12px}.mode-controls{display:flex;gap:5px;flex-wrap:wrap}.mode-controls button{font-size:13px;background:transparent}.mode-controls button[aria-pressed=true]{background:#e6bf7d;color:#101a28;border-color:#e6bf7d;font-weight:600}.view-count{font-size:12px;color:var(--muted)}.secondary-controls{display:flex;gap:16px;align-items:center;margin-bottom:10px;flex-wrap:wrap}.secondary-controls button{font-size:12px;min-height:33px;padding:4px 10px}.scroll-hint{font-size:12px;color:var(--muted);margin:0 0 8px}.network-shell{background:#122033;border:1px solid var(--line);border-radius:8px;position:relative;overflow:hidden}.map-scroll{overflow:auto;scrollbar-color:#6b829d #172639}.network-shell svg{display:block;width:100%;min-width:1230px;height:auto;touch-action:auto}.network-shell svg g[role=button]{cursor:pointer}.network-shell svg g[role=button]:focus-visible rect{stroke:#fff;stroke-width:3px}.map-note{font-size:12px;color:var(--muted);padding:10px 13px;border-top:1px solid var(--line);margin:0}.map-controls{display:none}.legend-note{font-size:12px;color:var(--muted);margin:10px 0 0}.map-tip{position:fixed;z-index:10;max-width:350px;padding:10px 13px;background:#07111f;border:1px solid #6d849e;border-radius:6px;box-shadow:0 6px 25px #0007;pointer-events:none;font-size:13px}.map-tip strong{display:block;color:var(--gold)}.map-tip span{display:block;color:var(--muted);font-size:12px}
.inspector{padding:21px 24px;background:var(--surface);border-top:2px solid var(--gold);border-radius:0 0 7px 7px}.inspector h2{font:normal 1.8rem/1.2 Constantia,Georgia,serif;margin:5px 0 10px}.inspector h3{font-size:14px;margin:20px 0 8px}.inspector p{max-width:110ch;margin:8px 0;font-size:14px}.tag{color:var(--gold);font-size:12px}.role,.limitations{color:var(--muted)}.limitations{font-size:12px!important}.book-links{display:flex;gap:7px 22px;flex-wrap:wrap}.book-links a{font-size:13px}.relationship-choices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 24px}.edge-choice{display:block;width:100%;background:transparent;border:0;border-top:1px solid var(--line);padding:10px 0;text-align:left;border-radius:0;min-height:0}.edge-choice span{display:block;color:var(--muted);font-size:12px}.evidence-source{border-top:1px solid var(--line);padding:10px 0;font-size:13px}.evidence-source small{display:block;color:var(--muted)}.back-person{font-size:12px;min-height:32px;padding:4px 9px}
.timeline{border-left:1px solid #52667e;margin:10px 0 0 15px;padding-left:25px;max-width:1000px}.event{position:relative;margin-bottom:24px}.event:before{content:"";position:absolute;left:-31px;top:9px;width:11px;height:11px;background:var(--gold);border:3px solid var(--bg);border-radius:50%}.date{font-size:12px;color:var(--gold)}.event button{border:0;background:transparent;padding:0;min-height:0;text-align:left;font-size:17px}.event .type-name{font-size:12px;display:block;color:var(--cyan)}.event p{margin:5px 0;color:var(--muted);font-size:13px}
.table-scroll{overflow-x:auto}.evidence-table{width:100%;min-width:650px;border-collapse:collapse;font-size:13px}.evidence-table th,.evidence-table td{border-bottom:1px solid var(--line);text-align:left;vertical-align:top;padding:12px}.evidence-table th{font-weight:500;color:var(--muted)}.evidence-table button{background:none;border:0;padding:0;min-height:0;color:var(--cyan);text-align:left}.evidence-table small{display:block;color:var(--muted)}.empty{padding:35px;color:var(--muted);border:1px dashed var(--line)}
.foot{display:grid;grid-template-columns:1fr 1fr;gap:35px;border-top:1px solid var(--line);margin-top:28px;padding-top:18px;color:var(--muted);font-size:12px}.foot h2{font-size:14px;color:var(--fg);margin:0 0 7px}.foot p{margin:0}.print-evidence{display:none}
@media(max-width:1000px){.filter-content{grid-template-columns:1fr 1fr}.field-search{grid-column:1/-1}.reset{justify-self:start}.scope{grid-column:1/-1}.relationship-choices{grid-template-columns:1fr 1fr}.scroll-hint:after{content:" Scroll horizontally to explore the five columns."}}
@media(max-width:600px){.wrap{padding:17px 16px 32px}.top{align-items:start}.exports{justify-content:flex-end;max-width:220px;gap:4px}.exports button{font-size:11px;padding:4px 6px}.intro{margin-top:24px}h1{font-size:2rem}.intro p{font-size:14px}.tabs{gap:0}.tabs button{flex:1;font-size:13px;padding:7px}.mode-controls button{font-size:12px;padding:6px 8px}.filter-content{padding:12px}.types{gap:3px 13px}.types .check{font-size:12px}.tour-list{display:block}.tour-list h3{margin-bottom:6px}.tour-list button{margin:3px 3px 3px 0}.inspector{padding:18px}.relationship-choices{grid-template-columns:1fr}.foot{grid-template-columns:1fr;gap:22px}.stage-tools{gap:9px}.secondary-controls{gap:12px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
@media print{:root{color-scheme:light}html,body{background:#fff!important;color:#111!important}body{font:10pt/1.45 Georgia,serif}.wrap{padding:0}.top,.tabs,.workspace,.status{display:none!important}.intro{margin:0 0 18px}.intro h1{font-size:25pt}.intro p{color:#333;font-size:11pt}.print-evidence{display:block}.print-evidence table{width:100%;border-collapse:collapse;font:9pt/1.4 Georgia,serif}.print-evidence th,.print-evidence td{border-bottom:1px solid #bbb;padding:7px;vertical-align:top;text-align:left}.print-evidence tr{break-inside:avoid}.print-evidence a{color:#111;word-break:break-all}.foot{display:block;color:#333}.foot h2{color:#111}@page{size:A4;margin:14mm}}
"""
s=re.sub(r'<style>.*?</style>',lambda _: '<style>'+css+'</style>',s,count=1,flags=re.S)
s=s.replace('<header class="intro"><h1>A relationship atlas<span>of the quantum revolution</span></h1><p>Follow the people, the papers and the arguments. Open any connection to see what the evidence establishes.</p></header>','<header class="intro"><h1>The quantum revolution: people and connections</h1><p>Five historical columns, one scientist at a time. Select a name to reveal its connections; open a line to read the evidence. “Between eras” and “All connections” reveal the wider network.</p></header>')
s=s.replace('<details id="filter-details" open>','<details id="filter-details">')
s=s.replace('<summary class="filter-summary">Search and filter</summary>','<summary class="filter-summary">Search and filter relationships</summary>')
s=s.replace('<div class="stage-tools"><label class="check"><input type="checkbox" id="focus"><span>Only this scientist’s connections</span></label><span class="view-count" id="view-count" aria-live="polite"></span></div>',
'''<div class="stage-tools"><div class="mode-controls" role="group" aria-label="Connections shown"><button data-mode="person" aria-pressed="true">One scientist</button><button data-mode="bridges" aria-pressed="false">Between eras</button><button data-mode="all" aria-pressed="false">All connections</button></div><span class="view-count" id="view-count" aria-live="polite"></span></div>
<div class="secondary-controls"><button id="clear-selection">Clear selection</button><label class="check"><input type="checkbox" id="focus"><span>Hide unrelated names</span></label></div><p class="scroll-hint">Columns group scientific eras, not lifespans. Each scientist appears once; the chronology tab gives the dates of individual connections.</p>''')
s=s.replace('<svg id="network" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Interactive scientist relationship network"></svg>',
'<div class="map-scroll" id="map-scroll" tabindex="0" role="region" aria-label="Scrollable five-column scientist map"><svg id="network" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="Scientist connections in five historical columns"></svg></div>')
s=s.replace('Select a name or line. Line colour identifies the relationship; arrows show evidence-supported directions. Positions organise the view and do not measure personal closeness.',
'One line joins a pair of people; it can contain several source records. Dashed lines mark citations, parallel work or theory–experiment links. Open a record to inspect its direction and evidence.')
s=s.replace('<script type="application/json" id="atlas-data">','<div id="map-tip" class="map-tip" role="tooltip" hidden></div>\n<script type="application/json" id="atlas-data">',1)
s=s.replace('const state={person:"",edge:null,focus:false,context:false,search:"",period:"all",types:new Set(types),view:"network",tour:null,scale:1};',
'''const ERAS=[
 {title:"Quantum beginnings",date:"1900–1919",ids:["planck","einstein","rutherford","bohr"]},
 {title:"Making quantum mechanics",date:"1920–1932",ids:["bose","de-broglie","heisenberg","born","jordan","schrodinger","pauli","dirac","carl-anderson"]},
 {title:"Fields, matter and parity",date:"1930–1959",ids:["fermi","philip-anderson","yang","mills","lee","wu"]},
 {title:"Symmetry and mass",date:"1960–1967",ids:["nambu","goldstone","englert","brout","higgs","salam","weinberg"]},
 {title:"Quarks and the strong force",date:"1964–1973",ids:["gell-mann","zweig","gross","wilczek","politzer"]}
];
const eraById=new Map(ERAS.flatMap((e,i)=>e.ids.map(id=>[id,i])));
const state={person:"einstein",edge:null,bundle:null,mode:"person",focus:false,context:false,search:"",period:"all",types:new Set(types),view:"network",tour:null,scale:1};''')
start=s.index('function getVisible(){')
end=s.index('function connected(id)',start)
s=s[:start]+'''function getVisible(){
 let ns=nodes.filter(n=>state.context||isQuantum(n));let ids=new Set(ns.map(n=>n.id));
 let es=edges.filter(e=>ids.has(e.source)&&ids.has(e.target)&&state.types.has(e.type)&&periodMatch(e));
 if(state.tour){const ts=new Set(state.tour);es=es.filter(e=>ts.has(e.source)&&ts.has(e.target));ns=ns.filter(n=>ts.has(n.id))}
 if(state.search){const q=fold(state.search);es=es.filter(e=>fold([nodeById.get(e.source)?.name,nodeById.get(e.target)?.name,e.label,e.description,e.type].join(" ")).includes(q));const hit=new Set(es.flatMap(e=>[e.source,e.target]));ns=ns.filter(n=>hit.has(n.id)||fold(n.name+" "+(n.role||"")).includes(q))}
 if(state.mode==="person")es=state.person?es.filter(e=>e.source===state.person||e.target===state.person):[];
 if(state.mode==="bridges")es=es.filter(e=>eraById.get(e.source)!==eraById.get(e.target));
 if(state.person&&state.focus){es=es.filter(e=>e.source===state.person||e.target===state.person);const hit=new Set(es.flatMap(e=>[e.source,e.target]).concat(state.person));ns=ns.filter(n=>hit.has(n.id))}
 ids=new Set(ns.map(n=>n.id));es=es.filter(e=>ids.has(e.source)&&ids.has(e.target));return{nodes:ns,edges:es};
}
function selectPerson(id){state.person=id;state.edge=null;state.bundle=null;state.tour=null;if(state.mode==="person")$("person").value=id;else $("person").value=id;render()}
function selectEdge(id){state.edge=id;state.bundle=null;const e=edges.find(x=>x.id===id);if(e&&!state.person){state.person=e.source;$("person").value=state.person}renderInspector();drawGraph()}
function selectBundle(list){state.bundle=list;state.edge=null;renderInspector();drawGraph()}
function setMode(mode){state.mode=mode;state.edge=null;state.bundle=null;state.tour=null;render()}
''' + s[end:]
s=s.replace('function renderInspector(){\n const e=', '''function renderInspector(){
 if(state.bundle){const records=state.bundle.map(id=>edges.find(e=>e.id===id)).filter(Boolean);if(records.length){$("inspector").innerHTML='<div class="tag">One connection · '+records.length+' documented records</div><h2>'+esc(labelPair(records[0]))+'</h2><p>These are separate claims. Select a record to read its exact description, dates, sources and limits.</p><div class="relationship-choices">'+records.map(e=>'<button class="edge-choice" data-edge="'+esc(e.id)+'">'+esc(e.label||e.description)+'<span>'+esc(dateText(e))+' · '+esc(typeInfo(e.type).label)+'</span></button>').join("")+'</div>';$("inspector").querySelectorAll("[data-edge]").forEach(b=>b.onclick=()=>selectEdge(b.dataset.edge));return}}
 const e=''',1)
s=s.replace("+'<h3>'+rel.length+' visible connection'+(rel.length===1?\"\":\"s\")+'</h3>'+rel.map(e=>", "+'<h3>'+rel.length+' visible source record'+(rel.length===1?\"\":\"s\")+'</h3><div class=\"relationship-choices\">'+rel.map(e=>")
s=s.replace(").join(\"\")+(rel.length?\"\":'<p class=\"limitations\">No connection", ").join(\"\")+'</div>'+(rel.length?\"\":'<p class=\"limitations\">No connection")
# Replace old force simulation and draw routine.
start=s.index('function layout(W,H){')
end=s.index('function render(){',start)
s=s[:start]+'''function layout(W,H){
 positions=new Map();const offset=state.context?235:0;
 ERAS.forEach((era,i)=>era.ids.forEach((id,j)=>{positions.set(id,{x:(i+.5)*W/5,y:offset+135+j*82,era:i})}));
 const context=nodes.filter(n=>!isQuantum(n));context.forEach((n,i)=>positions.set(n.id,{x:150+(i%5)*300,y:84+Math.floor(i/5)*65,era:-1}));
}
function pairGroups(){const map=new Map();for(const e of visible.edges){const key=[e.source,e.target].sort().join("|");if(!map.has(key))map.set(key,[]);map.get(key).push(e)}return [...map.values()]}
function tipFor(records,event){const tip=$("map-tip");tip.innerHTML='<strong>'+esc(labelPair(records[0]))+'</strong><span>'+records.length+' source record'+(records.length===1?"":"s")+'</span>'+esc(records[0].label||records[0].description);tip.hidden=false;const box=event?.currentTarget?.getBoundingClientRect();tip.style.left=Math.max(8,Math.min(innerWidth-360,event?.clientX||box?.x||16))+"px";tip.style.top=Math.min(innerHeight-150,(event?.clientY||box?.y||40)+16)+"px"}
function drawGraph(){
 const svg=$("network");if(!svg)return;const W=1500,H=state.context?1090:855,offset=state.context?235:0;layout(W,H);
 svg.replaceChildren();svg.setAttribute("viewBox","0 0 "+W+" "+H);svg.removeAttribute("height");
 const desc=sv("desc");desc.textContent="Five stable historical columns. Default: only the selected scientist's connections. Links bundle separate source records. Names remain visible. Dates group scientific eras rather than lifespans.";svg.append(desc);
 svg.append(sv("rect",{width:W,height:H,fill:"#122033"}));
 const addText=(parent,text,attrs)=>{const t=sv("text",{"font-family":"Aptos,Segoe UI,sans-serif",...attrs});t.textContent=text;parent.append(t);return t};
 ERAS.forEach((era,i)=>{svg.append(sv("rect",{x:i*300,y:offset,width:300,height:H-offset,fill:i%2?"#142439":"#122033"}));if(i)svg.append(sv("line",{x1:i*300,y1:offset+18,x2:i*300,y2:H-20,stroke:"#34465c","stroke-dasharray":"3 8"}));addText(svg,era.date,{x:i*300+20,y:offset+31,fill:"#e6bf7d","font-size":17});addText(svg,era.title,{x:i*300+20,y:offset+61,fill:"#edf2f7","font-size":17,"font-weight":600})});
 if(state.context){addText(svg,"Earlier inheritance and relativity context",{x:20,y:29,fill:"#b9a5ee","font-size":18,"font-weight":600});svg.append(sv("line",{x1:20,y1:210,x2:W-20,y2:210,stroke:"#52677f"}))}
 const defs=sv("defs");types.forEach((t,i)=>{const m=sv("marker",{id:"arrow-"+i,viewBox:"0 0 10 10",refX:10,refY:5,markerWidth:6,markerHeight:6,orient:"auto"});m.append(sv("path",{d:"M0 0 L10 5 L0 10z",fill:typeInfo(t).color}));defs.append(m)});svg.append(defs);
 const g=sv("g",{id:"map-content"});svg.append(g);
 const groups=pairGroups(),neighbors=new Set(visible.edges.flatMap(e=>[e.source,e.target]));
 groups.forEach(records=>{const chosen=records.find(e=>e.id===state.edge)||records[0],a=positions.get(chosen.source),b=positions.get(chosen.target);if(!a||!b)return;const active=records.some(e=>e.id===state.edge)||(state.bundle&&records.some(e=>state.bundle.includes(e.id))),cats=new Set(records.map(e=>typeInfo(e.type).category)),info=typeInfo(chosen.type),color=cats.size===1||active?info.color:"#b1c0d2";let path;
 if(a.era===b.era){const side=a.era%2===0?1:-1,x=a.x+side*100;path="M"+x+","+a.y+" C"+(x+side*65)+","+a.y+" "+(x+side*65)+","+b.y+" "+x+","+b.y}
 else{const sign=b.x>a.x?1:-1,ax=a.x+sign*101,bx=b.x-sign*101,c=Math.max(70,Math.abs(bx-ax)*.45);path="M"+ax+","+a.y+" C"+(ax+sign*c)+","+a.y+" "+(bx-sign*c)+","+b.y+" "+bx+","+b.y}
 const pg=sv("g",{role:"button",tabindex:0,"aria-label":labelPair(chosen)+", "+records.length+" source records","data-edge":chosen.id,"data-bundle":records.map(e=>e.id).join(",")});const title=sv("title");title.textContent=labelPair(chosen)+" — "+records.length+" source record(s). "+records.map(e=>e.label).join("; ");pg.append(title);
 const scientific=records.every(e=>["citation","parallel"].includes(typeInfo(e.type).category)||e.type==="theory-experiment");const directed=state.edge===chosen.id&&chosen.directed===true;
 pg.append(sv("path",{d:path,fill:"none",stroke:color,"stroke-width":active?3.5:2.2,opacity:active?1:0.76,...(scientific?{"stroke-dasharray":"7 6"}:{}),...(directed?{"marker-end":"url(#arrow-"+types.indexOf(chosen.type)+")"}:{})}));pg.append(sv("path",{d:path,fill:"none",stroke:"transparent","stroke-width":15}));
 const activate=()=>{records.length===1?selectEdge(chosen.id):selectBundle(records.map(e=>e.id));$("map-tip").hidden=true};
 pg.onclick=activate;pg.onmouseenter=ev=>tipFor(records,ev);pg.onmousemove=ev=>tipFor(records,ev);pg.onmouseleave=()=>{$("map-tip").hidden=true};pg.onblur=()=>{$("map-tip").hidden=true};pg.onkeydown=ev=>{if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();activate();[...svg.querySelectorAll("g[data-edge]")].find(x=>x.dataset.edge===chosen.id)?.focus()}};g.append(pg);
 });
 for(const n of visible.nodes){const p=positions.get(n.id);if(!p)continue;const active=n.id===state.person,related=!state.person||state.mode!=="person"||neighbors.has(n.id)||active,color=isQuantum(n)?"#e6edf5":n.group==="relativity"?"#b9a5ee":"#e6bf7d";
 const ng=sv("g",{role:"button",tabindex:0,"aria-label":n.name+", "+n.role,"data-person":n.id});const title=sv("title");title.textContent=n.name+" — "+n.role;ng.append(title);
 ng.append(sv("rect",{x:p.x-102,y:p.y-20,width:204,height:40,rx:6,fill:active?"#25465b":"#122033",stroke:active?"#80d0e1":related?"#597088":"#2c4056","stroke-width":active?2:1}));
 ng.append(sv("circle",{cx:p.x-84,cy:p.y,r:4.5,fill:active?"#80d0e1":color}));const short=n.id==="de-broglie"?"de Broglie":n.short;
 addText(ng,short,{x:p.x-69,y:p.y+6,fill:related?"#edf2f7":"#9eafc2","font-size":17,"font-weight":active?650:450});
 ng.onclick=()=>selectPerson(n.id);ng.onkeydown=ev=>{if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();selectPerson(n.id);[...svg.querySelectorAll("g[data-person]")].find(x=>x.dataset.person===n.id)?.focus()}};g.append(ng);
 }
 if(!visible.nodes.length)addText(svg,"No matches. Reset the filters to restore the map.",{x:W/2,y:H/2,"text-anchor":"middle",fill:"#b1c0d2","font-size":18});
}
''' + s[end:]
# Replace render/reset; keep list/detail evidence features.
start=s.index('function render(){')
end=s.index('const tourTerms=',start)
s=s[:start]+'''function render(){
 visible=getVisible();if(state.edge&&!visible.edges.some(e=>e.id===state.edge))state.edge=null;
 if(state.bundle&&!state.bundle.some(id=>visible.edges.some(e=>e.id===id)))state.bundle=null;
 const links=pairGroups().length;$("view-count").textContent=visible.nodes.length+" scientists · "+links+" links · "+visible.edges.length+" source records";
 $("status").innerHTML="<strong>"+nodes.length+" scientists</strong> in the roster; <strong>"+edges.length+" documented relationship records</strong>. Every record retains its sources.";
 document.querySelectorAll("[data-mode]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.mode===state.mode)));
 $("view-note").textContent=state.mode==="person"?(state.person?"Only "+nodeById.get(state.person)?.name+"’s links are shown. Select another name to follow its connections.":"The map is quiet. Select a scientist to reveal their connections."):state.mode==="bridges"?"Only connections crossing the historical columns are shown. This is not a claim that other cross-era relationships did not exist.":"All filtered connections are shown. Choose “One scientist” for a quieter view.";
 renderLists();renderInspector();drawGraph();
}
function setView(v){state.view=v;for(const b of document.querySelectorAll("[data-view]")){b.setAttribute("aria-selected",String(b.dataset.view===v));$(b.getAttribute("aria-controls")).hidden=b.dataset.view!==v}if(v==="network")drawGraph()}
function reset(){Object.assign(state,{person:"einstein",edge:null,bundle:null,mode:"person",focus:false,context:false,search:"",period:"all",types:new Set(types),tour:null,scale:1});$("person").value="einstein";$("search").value="";$("period").value="all";$("focus").checked=false;$("context").checked=false;document.querySelectorAll("[data-type]").forEach(x=>x.checked=true);render()}
''' + s[end:]
s=s.replace('state.person="";state.focus=false;$("view-note").textContent=', 'state.person="";state.mode="all";state.focus=false;$("person").value="";$("view-note").textContent=')
s=s.replace('$("reset").onclick=reset;', '''document.querySelectorAll("[data-mode]").forEach(b=>b.onclick=()=>setMode(b.dataset.mode));
$("clear-selection").onclick=()=>{state.person="";state.edge=null;state.bundle=null;state.mode="person";state.focus=false;$("focus").checked=false;$("person").value="";render()};
$("reset").onclick=reset;''')
s=s.replace('if(innerWidth<761){state.person=nodes.find(n=>fold(n.id)==="einstein")?.id||"";state.focus=true;$("person").value=state.person;$("focus").checked=true;$("filter-details").open=false}',
'''$("person").value=state.person;
$("filter-details").open=false;
$("map-scroll").addEventListener("scroll",()=>{$("map-tip").hidden=true});
addEventListener("scroll",()=>{$("map-tip").hidden=true},{passive:true});
addEventListener("keydown",ev=>{if(ev.key==="Escape"){$("map-tip").hidden=true;state.edge=null;state.bundle=null;renderInspector();drawGraph()}});''')
s=s.replace('window.relationshipAtlas={data:DATA,state,getVisible,render,setView,selectPerson,selectEdge,reset};','window.relationshipAtlas={data:DATA,state,getVisible,render,setView,selectPerson,selectEdge,selectBundle,setMode,eraById,reset};')
p.write_text(s,encoding='utf-8')
print("Rebuilt atlas template: stable eras, progressive links, paired records, wide map, lower detail panel.")
