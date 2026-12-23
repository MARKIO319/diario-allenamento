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
  if(plan===null)return originalPlan;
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
    record.copies={[p.id]:copy.profiles[0]};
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
  weekly=record.weekly||{};
  recovery=record.copies||{};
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
      record.copies ||= {};
      if(protect==='all'){
        record.copies.all=record.book;
        record.exports={};
      }else{
        check(protect===record.book.active);
        record.copies[protect]=active(record.book);
        delete record.exports[protect];
      }
    }
    record.book=next;
  });
  activate(result);
}
function save(finalAction=false){
  const suggest=finalAction&&state.day===(cycle.plan?all.length-1:2);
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
        if(suggest){
          const k=weekKey(pid,cid,snapshot.week);
          (record.weekly??={})[k]??='pending';
        }
      });
      revision=record.revision;
      if(suggest){
        const k=weekKey(pid,cid,snapshot.week);
        const isNew=!weekly[k]&&snapshot.week===state.week;
        weekly=record.weekly;
        weeklyNotice();
        if(isNew&&!$('plan').classList.contains('hidden'))$('weekly').scrollIntoView({block:'nearest'});
      }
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

function cycleTitle(c){return c.plan?.title||originalPlan.title;}
function profilePanel(){
  return `<section><h2>Profili e schede</h2>
    <label>Profilo locale<select id="profiles">${library.profiles.map((p,i)=>
      `<option value="${p.id}" ${p===profile?'selected':''}>${i+1} · ${esc(p.name)}</option>`).join('')}</select></label>
    <label>Nome sul dispositivo<input id="profileName" maxlength="48" value="${esc(profile.name)}"></label>
    <div class="row"><button id="rename">Rinomina</button><button id="create">Nuovo profilo vuoto</button></div>
    <p>Ogni profilo ha schede e storico separati. Chi usa il dispositivo può aprirli tutti.</p>
    ${cycle?`<label>Mesociclo<select id="cycles">${profile.cycles.map(c=>
      `<option value="${c.id}" ${c===cycle?'selected':''}>${esc(cycleTitle(c))} · ${c.id}</option>`).join('')}</select></label>`:'<p>Nessuna scheda in questo profilo.</p>'}
    <label>Aggiungi scheda JSON al profilo attivo<input type="file" id="sheet" accept=".json,application/json"></label></section>`;
}

// JSON.parse da solo accetta proprietà ripetute, anche scritte con escape diversi.
async function readFile(file){
  check(file.size>0,'File vuoto');
  const raw=new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer());
  const obj=JSON.parse(raw),stack=[];
  for(const [token] of raw.matchAll(/"(?:[^"\\]|\\.)*"\s*:?|[{}]/g)){
    if(token==='{')stack.push(new Set());
    else if(token==='}')stack.pop();
    else if(token.endsWith(':')){
      const name=JSON.parse(token.slice(0,-1)),keys=stack.at(-1);
      check(!keys.has(name),'Campo JSON duplicato');
      keys.add(name);
    }
  }
  return obj;
}
async function envelope(scope,data){
  const body={format:'diario-meso',schema:3,scope,data};
  return {...body,sha256:await digest(body)};
}
async function unpack(x){
  if(x?.version===1)return {scope:'legacy',data:validate(x)};
  check(x?.format==='diario-meso','Formato backup non valido');
  if(x.schema===2){
    fields(x,['format','schema','data','sha256']);
    check(x.sha256===await digest(x.data),'Controllo di integrità fallito');
    return {scope:'legacy',data:validate(x.data)};
  }
  fields(x,['format','schema','scope','data','sha256']);
  const {schema,scope,data}=x;
  check(schema===3&&['profile','archive'].includes(scope),'Versione o ambito non valido');
  check(x.sha256===(await envelope(scope,data)).sha256,'Controllo di integrità fallito');
  return {scope,data:scope==='archive'?validateLibrary(data):validateProfile(data)};
}
function active(book){return book.profiles.find(p=>p.id===book.active);}
function describe(p){
  return p.name+' · '+p.cycles.length+' cicli\n'+p.cycles.map(c=>
    cycleTitle(c)+' ('+c.id+') · '+Object.keys(c.data.sessions).length+' sessioni').join('\n');
}
async function perform(task){
  const main=document.querySelector('main');
  if(main.inert)return;
  main.inert=true;
  try{
    await queue;
    await task();
  }catch(err){
    if($('profiles'))$('profiles').value=profile.id;
    if($('cycles'))$('cycles').value=profile.current;
    if(!$('message'))showTab('data');
    $('message').textContent='Operazione non riuscita. '+(err instanceof SyntaxError?'JSON non valido':err.message);
    $('message').scrollIntoView({block:'center'});
  }finally{main.inert=false;}
}
async function applyEdit(edit,protect){
  const pid=profile.id,cid=profile.current;
  await changeBook(edit,protect);
  if(protect||pid!==profile.id||cid!==profile.current)stopTimer();
  $('history').replaceChildren();
  render();
  showStatus();
  showTab('data');
  $('message').textContent='Operazione completata.';
}
function preview(scope,data){
  let title,edit,protect=false;
  if(scope==='sheet'){
    const plan=compilePlan(data);
    addCycle(structuredClone(profile),data);
    title='Aggiungi a '+profile.name+' · '+plan.title+' ('+plan.id+') · '+plan.weeks+' settimane\n'+
      data.days.map(d=>d.name+'\n'+d.exercises.map(e=>e.name+' · '+e.variant+' · '+e.difficulty+' · '+({none:'senza carico',optional:'kg facoltativi',kg:'kg'})[e.load]+' · recupero '+e.rest+' s · '+
        e.progression.map(s=>s.sets+'×'+s.target).join(', ')+(e.unit==='seconds'?' s':' rip.')).join('\n')).join('\n');
    edit=b=>addCycle(active(b),data);
  }else if(scope==='archive'){
    validateLibrary(data);
    title='Sostituisci TUTTI i '+library.profiles.length+' profili locali con questi '+data.profiles.length+' profili\n'+data.profiles.map(describe).join('\n');
    edit=()=>data;
    protect='all';
  }else{
    const p=scope==='legacy'?fromLegacy(data,'Profilo importato'):validateProfile(data);
    const exists=library.profiles.some(item=>item.id===p.id);
    check(!exists||profile.id===p.id,'ID già presente. Seleziona il profilo corrispondente prima di ripristinarlo.');
    if(exists){
      protect=p.id;
      title='Sostituisci solo il profilo attivo, inclusi tutti i suoi cicli\n'+describe(profile)+'\nCon\n'+describe(p);
      edit=b=>{b.profiles[b.profiles.findIndex(x=>x.id===p.id)]=p;};
    }else{
      title='Aggiungi come profilo separato\n'+describe(p);
      edit=b=>{b.profiles.push(p);b.active=p.id;};
    }
  }
  const box=$('preview');
  box.textContent=title+'\n';
  const ok=document.createElement('button'),cancel=document.createElement('button');
  ok.id='confirmImport';ok.className='primary';ok.textContent=protect?'Conferma sostituzione':'Conferma aggiunta';
  cancel.textContent='Annulla';
  cancel.onclick=()=>box.replaceChildren();
  ok.onclick=()=>perform(async()=>{
    if(protect&&!confirm('Sostituire '+(protect==='all'?'l’intero archivio':'il solo profilo attivo')+'? La copia di sicurezza sostituirà quella precedente dello stesso ambito.'))return;
    await applyEdit(edit,protect);
    $('message').scrollIntoView({block:'center'});
  });
  box.append(ok,cancel);
  box.scrollIntoView({block:'start'});
}
async function exportData(full){
  const scope=full?'archive':'profile',id=full?'all':profile.id;
  const data=structuredClone(full?validateLibrary(library):validateProfile(profile));
  const json=JSON.stringify(await envelope(scope,data));
  download(fileName(full?'archivio':'profilo'),json,'application/json');
  $('message').textContent='Esportazione avviata. Verifica il file salvato.';
  if(dirty)return;
  let record;
  try{record=await transact(r=>{
    r.exports[id]=Date.now();
    if(full)for(const k of Object.keys(r.weekly||{})){
      if(r.weekly[k]==='pending')r.weekly[k]='exported';
    }
  });}
  catch{
    $('message').textContent='Esportazione avviata. Data non salvata, verifica il file e riapri il diario.';
    return;
  }
  revision=record.revision;
  exportsByScope=record.exports;
  weekly=record.weekly||{};
  weeklyNotice();
  updateDates();
}
function updateDates(){
  const date=id=>exportsByScope[id]?new Date(exportsByScope[id]).toLocaleString('it-IT'):'mai';
  $('lastExport').textContent='Ultima esportazione avviata · Profilo '+date(profile.id)+' · Archivio '+date('all');
}
function bindBackup(){
  updateDates();
  $('profiles').onchange=e=>perform(()=>applyEdit(b=>{b.active=e.target.value;}));
  if(cycle)$('cycles').onchange=e=>perform(()=>applyEdit(b=>{active(b).current=e.target.value;}));
  $('rename').onclick=()=>perform(()=>applyEdit(b=>{active(b).name=$('profileName').value.trim();}));
  $('create').onclick=()=>perform(()=>applyEdit(b=>{
    const p=makeProfile('Profilo '+(b.profiles.length+1));
    b.profiles.push(p);b.active=p.id;
  }));
  $('export').onclick=()=>perform(()=>exportData(false));
  $('exportAll').onclick=()=>perform(()=>exportData(true));
  for(const [button,id,scope] of [['undo',profile.id,'profile'],['undoAll','all','archive']]){
    $(button).disabled=!recovery[id];
    $(button).onclick=()=>perform(()=>preview(scope,structuredClone(recovery[id])));
  }
  for(const id of ['sheet','import'])$(id).onchange=e=>perform(async()=>{
    const file=e.target.files[0];
    e.target.value='';
    $('preview').replaceChildren();
    $('message').textContent='';
    if(!file)return;
    if(id==='sheet')check(file.size<=4*1024*1024,'Scheda oltre 4 MiB');
    const x=await readFile(file);
    if(id==='sheet')preview('sheet',x);
    else{const {scope,data}=await unpack(x);preview(scope,data);}
  });
}

// Il nome non contiene dati del profilo. La sequenza resta locale.
const downloadCounts=new Map();
function fileName(kind,now=new Date()){
  const pad=n=>String(n).padStart(2,'0');
  const date=[now.getFullYear(),pad(now.getMonth()+1),pad(now.getDate())].join('-');
  const time=[now.getHours(),now.getMinutes(),now.getSeconds()].map(pad).join('-');
  const base='Diario-v'+$('appVersion').textContent+'-'+kind+'-'+date+'_'+time;
  let n=(downloadCounts.get(base)||0)+1;
  try{
    const key='diario.download.'+kind;
    const last=JSON.parse(localStorage.getItem(key));
    if(last?.base===base&&Number.isSafeInteger(last.n))n=Math.max(n,last.n+1);
    localStorage.setItem(key,JSON.stringify({base,n}));
  }catch{}
  downloadCounts.set(base,n);
  return base+(n>1?'-'+n:'')+(kind==='serie'?'.csv':'.json');
}

// Le due giornate addome del piano incorporato non sono allenamenti principali.
function weekKey(p,c,w){return p+':'+c+':'+w;}
let weekly={};
function weeklyNotice(){
  const box=$('weekly');
  box.replaceChildren();
  if(!cycle)return;
  const key=weekKey(profile.id,cycle.id,state.week);
  if(weekly[key]!=='pending')return;
  const days=cycle.plan?all.length:3;
  const done=Array.from({length:days},(_,i)=>state.sessions[sid(state.week,i)])
    .filter(s=>s&&(s.completed||Object.values(s.sets).every(r=>r.done))).length;
  const last=exportsByScope.all?new Date(exportsByScope.all).toLocaleString('it-IT'):'mai';
  box.innerHTML=`<section><h2>Backup · settimana ${state.week}</h2>
    <p>Giornate completate o archiviate: ${done} su ${days}. Salva una copia di tutti i profili.</p>
    <p>Ultima esportazione completa avviata · ${last}</p>
    <div class="row"><button class="primary" id="weeklyExport">Esporta archivio completo</button>
    <button id="later">Più tardi</button></div><small>Puoi esportare anche da Dati.</small></section>`;
  $('weeklyExport').onclick=()=>{
    showTab('data');
    $('exportAll').click();
    $('message').scrollIntoView({block:'center'});
  };
  $('later').onclick=()=>perform(async()=>{
    const result=await transact(r=>{(r.weekly??={})[key]='dismissed';});
    revision=result.revision;
    weekly=result.weekly;
    weeklyNotice();
  });
}
