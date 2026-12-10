from pathlib import Path
B=Path(__file__).resolve().parents[1];p=B/'research/scientist-relationships-template.html'
s=p.read_text(encoding='utf-8')
start=s.index('function renderInspector(){');end=s.index('function renderLists(){',start)
s=s[:start]+'''function renderInspector(){
 if(state.bundle){const records=state.bundle.map(id=>edges.find(e=>e.id===id)).filter(Boolean);if(records.length){$("inspector").innerHTML='<div class="tag">One connection · '+records.length+' documented records</div><h2>'+esc(labelPair(records[0]))+'</h2><p>These are separate claims. Select a record to read its exact description, dates, sources and limits.</p><div class="relationship-choices">'+records.map(e=>'<button class="edge-choice" data-edge="'+esc(e.id)+'">'+esc(e.label||e.description)+'<span>'+esc(dateText(e))+' · '+esc(typeInfo(e.type).label)+'</span></button>').join("")+'</div>';$("inspector").querySelectorAll("[data-edge]").forEach(b=>b.onclick=()=>selectEdge(b.dataset.edge));return}}
 const e=edges.find(e=>e.id===state.edge);
 if(e){const info=typeInfo(e.type),direction=e.directed?nodeById.get(e.source)?.name+" → "+nodeById.get(e.target)?.name:"Undirected record: no direction of influence is asserted";
 $("inspector").innerHTML='<button class="back-person" id="back-person">Back to the scientist</button><div class="tag" style="margin-top:14px;color:'+info.color+'">'+esc(info.label)+' · '+esc(dateText(e))+'</div><h2>'+esc(labelPair(e))+'</h2><p>'+esc(e.description||e.label)+'</p><p class="limitations">'+esc(direction)+'</p><h3>Evidence</h3>'+e.evidence.map(source=>'<div class="evidence-source">'+(sourceLink(source)?'<a href="'+esc(sourceLink(source))+'" target="_blank" rel="noopener">'+esc(source.title||"Source record")+'</a>':esc(source.title||"Source record"))+'<small>'+esc([source.source_kind,source.locator].filter(Boolean).join(" · "))+'</small></div>').join("")+'<p class="limitations">'+esc(e.read_scope||"")+'</p><div class="book-links">'+chapterLinks(e.chapter_links)+'</div>';
 $("back-person").onclick=()=>{state.edge=null;renderInspector();drawGraph()};return}
 const n=nodeById.get(state.person);
 if(!n){$("inspector").innerHTML='<div class="tag">Explore the evidence</div><h2>Select a scientist or a line</h2><p>One scientist reveals a small set of connections. A line may contain several records; open them to distinguish friendship, coauthorship, correspondence and scientific links.</p><button id="start-einstein">Start with Einstein</button>';$("start-einstein").onclick=()=>selectPerson("einstein");return}
 const rel=connected(n.id),byPerson=new Map();rel.forEach(e=>{const other=e.source===n.id?e.target:e.source;if(!byPerson.has(other))byPerson.set(other,[]);byPerson.get(other).push(e)});
 const choices=[...byPerson.entries()].sort((a,b)=>nodeById.get(a[0]).name.localeCompare(nodeById.get(b[0]).name));
 $("inspector").innerHTML='<div class="tag">'+esc(isQuantum(n)?"Quantum scientist":n.group==="relativity"?"Relativity context":"Classical inheritance")+'</div><h2>'+esc(n.name)+'</h2><p class="role">'+esc(n.role)+'</p><div class="book-links">'+chapterLinks(n.chapter_links||[])+(n.portrait_link?'<a href="'+esc(sourceLink(n.portrait_link))+'">Read the full life portrait</a>':"")+'</div><h3>'+choices.length+' connections · '+rel.length+' source records</h3><div class="relationship-choices">'+choices.map(([id,list])=>'<button class="edge-choice" data-pair="'+esc(id)+'">'+esc(nodeById.get(id)?.name)+'<span>'+list.length+' record'+(list.length===1?"":"s")+' · '+esc([...new Set(list.map(e=>typeInfo(e.type).label))].join("; "))+'</span></button>').join("")+'</div>'+(choices.length?"":'<p class="limitations">No connections are shown under these filters. Choose another view or reset the filters.</p>');
 $("inspector").querySelectorAll("[data-pair]").forEach(b=>b.onclick=()=>{const list=byPerson.get(b.dataset.pair);list.length===1?selectEdge(list[0].id):selectBundle(list.map(e=>e.id))});
}
''' + s[end:]
old='function selectPerson(id){state.person=id;state.edge=null;state.bundle=null;state.tour=null;if(state.mode==="person")$("person").value=id;else $("person").value=id;render()}'
new='''function selectPerson(id){state.person=id;state.edge=null;state.bundle=null;state.tour=null;state.mode="person";$("person").value=id;render();if(id){const pos=positions.get(id),box=$("map-scroll");if(pos&&box.scrollWidth>box.clientWidth)box.scrollLeft=Math.max(0,pos.x*($("network").getBoundingClientRect().width/1500)-box.clientWidth/2)}}'''
assert old in s;s=s.replace(old,new)
s=s.replace('const W=1500,H=state.context?1090:855,offset=state.context?235:0','const W=1500,H=state.context?1015:780,offset=state.context?235:0')
s=s.replace('y:offset+135+j*82','y:offset+135+j*72')
s=s.replace('state.person="";state.edge=null;state.bundle=null;state.mode="person";state.focus=false;', 'state.person="";state.edge=null;state.bundle=null;state.tour=null;state.mode="person";state.focus=false;')
s=s.replace('if(e&&!state.person){state.person=e.source;', 'if(e&&(!state.person||(e.source!==state.person&&e.target!==state.person))){state.person=e.source;')
p.write_text(s,encoding='utf-8')
print("Polished grouped detail cards, compact columns, mobile selection reveal and explicit record directions.")
