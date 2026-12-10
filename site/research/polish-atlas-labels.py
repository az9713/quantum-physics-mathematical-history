from pathlib import Path
B=Path(__file__).resolve().parents[1];p=B/'research/scientist-relationships-template.html';s=p.read_text(encoding='utf-8')
a=s.index('function chapterLinks(list){');b=s.index('function periodMatch(e){',a)
s=s[:a]+'''function chapterLinks(list){return (list||[]).map(a=>{const u=sourceLink(a);if(!u)return"";const m=u.match(/chapters\\\\/ch(\\\\d+)(?:-s(\\\\d+))?\\\\.html/);const label=typeof a==="string"?(m?"Chapter "+Number(m[1])+(m[2]?" · Supplement "+Number(m[2]):""):(a.includes("lives/")?"Linked life portrait":"Read in the textbook")):(a.title||a.label||"Read in the textbook");return '<a href="'+esc(u)+'">'+esc(label)+'</a>'}).join("")}
''' + s[b:]
a=s.index('const tourTerms=');b=s.index('function download(',a)
s=s[:a]+'''const tourPeople={beginnings:["planck","einstein","bose","bohr","de-broglie"],mechanics:["bohr","heisenberg","born","jordan","pauli","schrodinger","dirac","de-broglie"],mass:["nambu","goldstone","philip-anderson","englert","brout","higgs","weinberg","salam"],strong:["gell-mann","zweig","yang","mills","gross","wilczek","politzer"]};
function runTour(key){reset();state.tour=tourPeople[key].filter(id=>nodeById.has(id));state.person="";state.mode="all";state.focus=false;$("person").value="";render()}
''' + s[b:]
p.write_text(s,encoding='utf-8')
