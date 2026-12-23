'use strict';
// Derivazioni di sola lettura. Nessuna imputazione dai target programmati.
function measure(value,unit){
  const text=value.trim().replace(',','.');
  if(!/^\d+(?:\.\d{1,3})?$/.test(text))return null;
  const n=Number(text);
  if(!Number.isSafeInteger(Math.trunc(n))||n>1e9||(unit==='rip.'&&!Number.isInteger(n)))return null;
  return n;
}
function tracks(c){
  const plan=compilePlan(c.plan);
  return plan.all.flatMap((day,d)=>day.flatMap(e=>
    (e.parts.length?e.parts:[e.n]).map((name,j)=>{
      const timed=e.custom?e.unit==='seconds':['plank','side','tavolo'].includes(e.id);
      return {e,d,j,name,day:plan.names[d],unit:timed?'s':'rip.',
        signature:JSON.stringify([e.id,j,name,e.variant,e.difficulty,e.load,e.unit,e.how])};
    })));
}
function seriesAt(c,t,w){
  const s=c.data.sessions[[c.id,w,t.d].join(':')];
  if(!s)return [];
  const rows=[];
  for(let i=0;i<t.e.s[w-1];i++){
    const r=s.sets[[t.e.id,i,t.j].join(':')];
    if(r.done||r.kg.trim()||r.reps.trim())rows.push({i,w,r,kg:measure(r.kg,'kg'),actual:measure(r.reps,t.unit)});
  }
  return rows;
}
function overview(c,lo,hi){
  let closed=0,done=0,started=0;
  for(const [id,s] of Object.entries(c.data.sessions)){
    const week=+id.split(':')[1];
    if(week<lo||week>hi)continue;
    const rows=Object.values(s.sets);
    if(s.completed)closed++;
    else if(rows.some(r=>r.done||r.kg.trim()||r.reps.trim()))started++;
    done+=rows.filter(r=>r.done).length;
  }
  return {closed,started,done};
}
function weeklyPoints(c,t,lo,hi,field){
  return Array.from({length:hi-lo+1},(_,i)=>{
    const w=lo+i,rows=seriesAt(c,t,w);
    const values=rows.filter(x=>x.r.done&&x[field]!==null).map(x=>x[field]);
    return {w,rows,value:values.length?Math.max(...values):null};
  });
}
function statistics(){
  const root=$('stats'),list=tracks(cycle);
  const opts=Array.from({length:weeks},(_,i)=>`<option>${i+1}</option>`).join('');
  root.innerHTML=`<h2>Progressi</h2>
    <p class="muted">${esc(profile.name)} · ${esc(cycleTitle(cycle))} · ${cycle.id}</p>
    <div class="row"><label>Da settimana <select id="fromWeek">${opts}</select></label>
    <label>A settimana <select id="toWeek">${opts}</select></label></div>
    <div id="totals"></div>
    <label>Movimento<select id="movement">${list.map((t,i)=>
      `<option value="${i}">${esc(t.name)} · ${esc(t.day)}${t.e.custom?' · '+esc(t.e.variant)+' · '+t.e.id:''}</option>`).join('')}</select></label>
    <p id="variant"></p>
    <div class="row"><label>Misura<select id="metric"></select></label>
    <label>Confronta con<select id="versus"></select></label></div>
    <div id="results" aria-live="polite"></div>`;
  $('toWeek').value=weeks;
  const first=list.findIndex(t=>Object.keys(state.sessions).some(k=>seriesAt(cycle,t,+k.split(':')[1]).length));
  $('movement').selectedIndex=Math.max(0,first);
  let t,peers;
  function choose(){
    t=list[+$('movement').value];
    $('variant').textContent=t.e.custom?t.name+' · '+t.day+' · '+t.e.variant+' · '+t.e.difficulty:(t.name.length>25?t.name:'');
    peers=[];
    for(const c of profile.cycles){
      if(c===cycle||!cycle.plan||!c.plan)continue;
      const match=tracks(c).find(other=>other.signature===t.signature);
      if(match)peers.push({c,match});
    }
    $('versus').innerHTML='<option value="">Inizio e fine</option>'+peers.map(({c},i)=>
      `<option value="${i}">${esc(cycleTitle(c))} · ${c.id}</option>`).join('');
    $('metric').innerHTML=(t.e.load==='none'?'':'<option value="kg">Carico · kg</option>')+
      `<option value="actual">${t.unit==='s'?'Tenuta · s':'Ripetizioni'}</option><option value="sets">Serie fatte</option>`;
    if(t.e.load==='optional'||t.unit==='s'||!weeklyPoints(cycle,t,1,weeks,'kg').some(p=>p.value!==null))$('metric').value='actual';
    draw();
  }
  function draw(){
    const lo=+$('fromWeek').value,hi=+$('toWeek').value;
    const {closed,started,done}=overview(cycle,lo,hi);
    $('totals').innerHTML=[[closed,'Archiviate'],[started,'In corso'],[done,'Serie fatte']].map(([n,label])=>
      `<div><strong>${n}</strong>${label}</div>`).join('');
    const metric=$('metric').value,unit=metric==='kg'?'kg':metric==='sets'?'serie':t.unit;
    const fmt=n=>n.toLocaleString('it-IT',{maximumFractionDigits:3});
    const points=(c,track)=>weeklyPoints(c,track,lo,hi,metric==='sets'?'actual':metric).map(p=>{
      if(metric==='sets')p.value=p.rows.filter(x=>x.r.done).length||null;
      return p;
    });
    const a=points(cycle,t),peer=peers[$('versus').value];
    const b=peer?points(peer.c,peer.match):[];
    const valid=a.filter(p=>p.value!==null);
    const max=Math.max(...a.concat(b).map(p=>p.value??0));
    const diff=(x,y)=>(x>y?'+':'')+fmt(Math.round((x-y)*1000)/1000)+' '+unit;
    const bar=(v,label)=>`<div class="plot"><span>${label}</span><span class="rail"><i style="width:${max&&v!==null?100*v/max:0}%"></i></span><b>${v===null?'—':fmt(v)+' '+unit}</b></div>`;
    let summary='Nessuna misura disponibile in questo periodo.';
    if(peer)summary='A · '+cycle.id+' rispetto a B · '+peer.c.id+' nelle stesse settimane. Differenza A − B.';
    if(peer&&!valid.some(p=>b[p.w-lo].value!==null))summary+=' Nessuna settimana con misure in entrambi i cicli.';
    else if(!peer&&valid.length===1)summary='Per il confronto serve una seconda settimana con dati.';
    else if(!peer&&valid.length>1)summary='S'+valid[0].w+' → S'+valid.at(-1).w+' · '+diff(valid.at(-1).value,valid[0].value);
    const rows=a.flatMap(p=>p.rows);
    $('results').innerHTML=`<h3>${metric==='sets'?'Serie completate':'Massimo per serie completata'} · ${unit}</h3>
      <p class="delta">${esc(summary)}</p>
      ${a.map((p,i)=>{
        const q=b[i];
        if(p.value===null&&q?.value==null)return '';
        return bar(p.value,'S'+p.w+(q?' A':''))+(q?bar(q.value,'S'+p.w+' B')+
          (p.value===null||q.value===null?'<small>Confronto non disponibile</small>':'<small>'+diff(p.value,q.value)+'</small>'):'');
      }).join('')}
      <p><small>Solo valori numerici registrati nelle serie spuntate. Le settimane senza misure sono omesse. Ogni sottoserie conta separatamente. I confronti tra cicli richiedono lo stesso esercizio e la stessa variante.</small></p>
      ${rows.length?`<details><summary>Registro del ciclo attivo · ${rows.length} serie</summary>
        <table><caption>${esc(t.name)} · valori inseriti</caption><thead><tr><th>Sett.</th><th>Serie</th><th>kg</th><th>${t.unit}</th><th>Fatta</th></tr></thead>
        <tbody>${rows.map(({w,i,r})=>`<tr><td>${w}</td><td>${i+1}</td><td>${esc(r.kg.trim()||'—')}</td><td>${esc(r.reps.trim()||'—')}</td><td>${r.done?'Sì':'No'}</td></tr>`).join('')}</tbody></table></details>`:''}`;
  }
  $('movement').onchange=choose;
  $('metric').onchange=$('versus').onchange=draw;
  $('fromWeek').onchange=()=>{if(+$('fromWeek').value>+$('toWeek').value)$('toWeek').value=$('fromWeek').value;draw();};
  $('toWeek').onchange=()=>{if(+$('toWeek').value<+$('fromWeek').value)$('fromWeek').value=$('toWeek').value;draw();};
  choose();
}
