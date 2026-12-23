'use strict';
// Schema dei dati v1 condiviso con 0.3. Il contenitore di esportazione è separato.
function check(ok, message='Archivio danneggiato o incompleto') {
  if (!ok) throw Error(message);
}

function dictionary(x) {
  return x !== null && typeof x === 'object' && Object.getPrototypeOf(x) === Object.prototype;
}

function fields(x, keys) {
  check(dictionary(x) && Object.keys(x).length === keys.length &&
    keys.every(k => Object.hasOwn(x,k)));
}

function validate(x,plan=null) {
  const {all,weeks,id:program}=compilePlan(plan);
  check(x?.version === 1 && x.program === program, 'Versione o programma incompatibile');
  fields(x,Object.keys(fresh()));
  check(Number.isSafeInteger(x.updated) && x.updated >= 0 && x.updated <= 8640000000000000);
  check(Number.isInteger(x.week) && x.week >= 1 && x.week <= weeks &&
    Number.isInteger(x.day) && x.day >= 0 && x.day < all.length);
  check(x.open === '' || all[x.day].some(e => e.id === x.open));
  check(dictionary(x.sessions));
  for (const [id,s] of Object.entries(x.sessions)) {
    const [prefix,week,day]=id.split(':');
    check(prefix===program && id===program+':'+Number(week)+':'+Number(day) &&
      integer(+week,1,weeks) && integer(+day,0,all.length-1));
    fields(s,['date','completed','notes','sets']);
    for (const date of [s.date,s.completed]) {
      check(date === '' || (typeof date === 'string' && Number.isFinite(Date.parse(date)) &&
        new Date(date).toISOString() === date));
    }
    check(typeof s.notes === 'string' && dictionary(s.sets));
    let total = 0;
    for (const e of all[day]) {
      for (let i=0; i<e.s[week-1]; i++) {
        for (let j=0; j<Math.max(1,e.parts.length); j++) {
          const r = s.sets[e.id+':'+i+':'+j];
          fields(r,['kg','reps','done']);
          check(typeof r.kg === 'string' && typeof r.reps === 'string' && typeof r.done === 'boolean');
          if(e.load==='none')check(!r.kg);
          total++;
        }
      }
    }
    check(Object.keys(s.sets).length === total);
  }
  return x;
}

async function digest(data) {
  const bytes = new TextEncoder().encode(JSON.stringify(data));
  const hash = await crypto.subtle.digest('SHA-256',bytes);
  return Array.from(new Uint8Array(hash),v=>v.toString(16).padStart(2,'0')).join('');
}

// Schema 3. Gli ID interni di sessione e serie sono chiavi composte immutabili.
const integer=(v,min,max)=>Number.isSafeInteger(v)&&v>=min&&v<=max;
const validID=v=>typeof v==='string' && /^[a-zA-Z][a-zA-Z0-9_-]{0,63}$/.test(v);
const label=(v,n=80)=>typeof v==='string' && v.trim().length>0 && v.length<=n &&
  !/[\u0000-\u001f\u007f\u202a-\u202e\u2066-\u2069]/.test(v);
function unique(items,max,min=1){
  check(Array.isArray(items)&&items.length>=min&&items.length<=max,'Numero di elementi non valido');
  const ids=new Set();
  for(const item of items){
    check(validID(item?.id)&&!ids.has(item.id),'ID mancante, non valido o duplicato');
    ids.add(item.id);
  }
}

function compilePlan(plan){
  if(plan===null)return original;
  fields(plan,['format','schema','id','title','weeks','days']);
  check(plan.format==='diario-scheda'&&plan.schema===1,'Formato scheda non supportato');
  check(validID(plan.id)&&plan.id!=='meso1'&&label(plan.title)&&integer(plan.weeks,1,52),'Scheda non valida');
  unique(plan.days,14);
  const ids=new Set();
  let count=0;
  const all=plan.days.map(day=>{
    fields(day,['id','name','exercises']);
    check(label(day.name));
    unique(day.exercises,30);
    return day.exercises.map(e=>{
      fields(e,['id','name','variant','difficulty','unit','load','rest','instructions','progression']);
      check(!ids.has(e.id),'ID esercizio duplicato nella scheda');
      ids.add(e.id);
      check(label(e.name)&&label(e.variant)&&label(e.difficulty)&&label(e.instructions,800));
      check(['reps','seconds'].includes(e.unit)&&['none','optional','kg'].includes(e.load));
      check(integer(e.rest,0,3600),'Recupero non valido');
      check(Array.isArray(e.progression)&&e.progression.length===plan.weeks,'Progressione incompleta');
      const s=[],r=[];
      for(const step of e.progression){
        fields(step,['sets','target']);
        check(integer(step.sets,1,30)&&integer(step.target,1,e.unit==='seconds'?7200:1000),'Serie o obiettivo non validi');
        count+=step.sets;
        s.push(step.sets);
        r.push(String(step.target)+(e.unit==='seconds'?' s':''));
      }
      return {...e,n:e.name,how:e.instructions,t:e.rest,s,r,p:[],parts:[],custom:true};
    });
  });
  check(count<=10000,'Scheda troppo grande');
  return {id:plan.id,title:plan.title,weeks:plan.weeks,all,names:plan.days.map(d=>d.name)};
}

function validateProfile(p){
  fields(p,['id','name','current','cycles']);
  check(validID(p.id)&&p.id.startsWith('p-')&&label(p.name,48),'Profilo non valido');
  unique(p.cycles,100,0);
  check(p.cycles.length?p.cycles.some(c=>c.id===p.current):p.current===null,'Mesociclo attivo non valido');
  for(const c of p.cycles){
    fields(c,['id','plan','data']);
    check(c.id===(c.plan===null?'meso1':c.plan?.id),'ID scheda incoerente');
    validate(c.data,c.plan);
  }
  return p;
}
function validateLibrary(book){
  fields(book,['active','profiles']);
  unique(book.profiles,100);
  check(book.profiles.some(p=>p.id===book.active),'Profilo attivo non valido');
  for(const p of book.profiles)validateProfile(p);
  return book;
}
function makeProfile(name){
  return {id:'p-'+crypto.randomUUID(),name,cycles:[],current:null};
}
function addCycle(p,plan,data){
  const id=compilePlan(plan).id;
  check(!p.cycles.some(c=>c.id===id),'Scheda già presente in questo profilo');
  p.cycles.push({id,plan,data:data||{...fresh(),program:id}});
  p.current=id;
}
function fromLegacy(data,name='Profilo 1'){
  const p=makeProfile(name);
  addCycle(p,null,validate(data));
  return p;
}
function migrate(current,rev,raw,previous,last){
  if(rev!==undefined){
    check(integer(rev,1,Number.MAX_SAFE_INTEGER),'Revisione precedente non valida');
    validate(current);
  }else{
    const local=raw===null?undefined:validate(JSON.parse(raw));
    if(current!==undefined)validate(current);
    if(local&&(!current||local.updated>=current.updated))current=local;
  }
  const p=fromLegacy(current===undefined?fresh():current);
  const book={active:p.id,profiles:[p]};
  const record={book,revision:1,exports:{}};
  if(last!==undefined)record.exports[p.id]=last;
  if(previous!==undefined){
    const copy=structuredClone(book);
    copy.profiles[0].cycles[0].data=validate(previous);
    record.previous=copy.profiles[0];
  }
  return record;
}
function openDB(){
  return new Promise((resolve,reject)=>{
    const req=indexedDB.open('DiarioMeso',3);
    let failure;
    req.onupgradeneeded=event=>{
      const tx=req.transaction;
      function abort(err){failure=err;tx.abort();}
      try{
        const vault=req.result.createObjectStore('vault');
        const source=event.oldVersion?tx.objectStore('state').get(key):null;
        const safety=event.oldVersion===2?tx.objectStore('safety'):null;
        const prev=safety?.get('previous'),last=safety?.get('export'),rev=safety?.get('revision');
        const initializeStore=()=>{
          try{
            const raw=rev?.result===undefined?localStorage.getItem(key):null;
            const record=migrate(source?.result,rev?.result,raw,prev?.result,last?.result);
            vault.add(record,'root');
          }catch(err){abort(err);}
        };
        const pending=rev||source;
        if(pending)pending.onsuccess=initializeStore;
        else initializeStore();
      }catch(err){abort(err);}
    };
    req.onblocked=()=>{$('status').textContent='Aggiornamento in attesa. Chiudi le altre finestre del diario senza cancellare dati.';};
    req.onerror=()=>reject(failure||req.error);
    req.onsuccess=()=>{
      const connection=req.result;
      connection.onversionchange=()=>{
        connection.close();
        $('plan').inert=true;
        $('status').textContent='Archivio cambiato altrove. Esporta le modifiche e riapri.';
      };
      resolve(connection);
    };
  });
}

let library,profile,cycle,revision,dirty=false,recovery,exportsByScope={};
function transact(action){
  return new Promise((resolve,reject)=>{
    const tx=db.transaction('vault',action?'readwrite':'readonly');
    const store=tx.objectStore('vault'),read=store.get('root');
    let result,failure;
    read.onsuccess=()=>{
      try{
        const record=read.result;
        check(integer(record?.revision,1,Number.MAX_SAFE_INTEGER),'Archivio non disponibile');
        if(action){
          check(record.revision===revision,'Modifiche in un’altra finestra. Esporta e riapri.');
          action(record,store);
          record.revision++;
          store.put(record,'root');
        }
        result=record;
      }catch(err){failure=err;tx.abort();}
    };
    tx.onabort=()=>reject(failure||tx.error||Error('Scrittura annullata'));
    tx.oncomplete=()=>resolve(result);
  });
}
function activate(record){
  library=validateLibrary(record.book);
  revision=record.revision;
  recovery=record.previous;
  exportsByScope=record.exports;
  profile=library.profiles.find(p=>p.id===library.active);
  cycle=profile.cycles.find(c=>c.id===profile.current);
  const view=cycle?compilePlan(cycle.plan):null;
  all=view?.all||[];
  names=view?.names||[];
  weeks=view?.weeks||0;
  state=cycle?.data||null;
  storage='Archivio locale';
}
async function initialize(){
  db=await openDB();
  activate(await transact());
}
async function changeBook(edit,protect=false){
  await queue;
  check(!dirty,'Scrittura sospesa. Esporta le modifiche e riapri.');
  const result=await transact(record=>{
    const book=structuredClone(record.book);
    const next=edit(book)||book;
    validateLibrary(next);
    if(protect){
      record.previous=protect==='all'?record.book:record.book.profiles.find(p=>p.id===protect);
      record.exports={...record.exports};
      if(protect==='all')record.exports={};
      else delete record.exports[protect];
    }
    record.book=next;
  });
  activate(result);
}
function save(){
  state.updated=Date.now();
  const snapshot=structuredClone(state),pid=profile.id,cid=cycle.id;
  dirty=true;
  storage='Salvataggio…';
  showStatus();
  const operation=queue.then(async()=>{
    try{
      const record=await transact(record=>{
        const p=record.book.profiles.find(p=>p.id===pid);
        const c=p?.cycles.find(c=>c.id===cid);
        check(c&&record.book.active===pid&&p.current===cid,'Selezione cambiata');
        c.data=validate(snapshot,c.plan);
      });
      revision=record.revision;
      if(queue===operation){
        dirty=false;
        storage='Archivio locale · salvato';
      }
    }catch(err){
      dirty=true;
      storage='memoria temporanea · '+err.message+' · esporta e riapri';
    }
    showStatus();
  });
  queue=operation;
}
