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

function validate(x) {
  check(x?.version === 1 && x.program === 'meso1', 'Versione o programma incompatibile');
  fields(x,Object.keys(fresh()));
  check(Number.isSafeInteger(x.updated) && x.updated >= 0 && x.updated <= 8640000000000000);
  check(Number.isInteger(x.week) && x.week >= 1 && x.week <= 7 &&
    Number.isInteger(x.day) && x.day >= 0 && x.day < all.length);
  check(x.open === '' || all[x.day].some(e => e.id === x.open));
  check(dictionary(x.sessions));
  for (const [id,s] of Object.entries(x.sessions)) {
    check(/^meso1:[1-7]:[0-4]$/.test(id));
    const [,week,day] = id.split(':');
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

async function unpack(file) {
  const x = JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer()));
  if (x?.version === 1) return validate(x);
  check(x?.format === 'diario-meso' && x.schema === 2,'Formato o versione incompatibile');
  fields(x,['format','schema','data','sha256']);
  validate(x.data);
  check(x.sha256 === await digest(x.data),'Controllo di integrità fallito');
  return x.data;
}

let revision = 0, dirty = false, lastExport, recovery;
function openDB() {
  return new Promise((resolve,reject)=>{
    const req = indexedDB.open('DiarioMeso',2);
    req.onupgradeneeded = event=>{
      if (!event.oldVersion) req.result.createObjectStore('state');
      req.result.createObjectStore('safety');
    };
    req.onblocked = ()=>{ $('status').textContent='Chiudi le altre finestre del diario e riapri.'; };
    req.onerror = ()=>reject(req.error);
    req.onsuccess = ()=>{
      req.result.onversionchange = ()=>{
        req.result.close();
        $('plan').inert = true;
        $('status').textContent='Archivio aggiornato altrove. Esporta e riapri.';
      };
      resolve(req.result);
    };
  });
}

// Tutte le operazioni dipendenti restano nella stessa transazione IndexedDB.
function transact(action) {
  return new Promise((resolve,reject)=>{
    const tx = db.transaction(['state','safety'],'readwrite');
    const store = tx.objectStore('state'), safety = tx.objectStore('safety');
    const current = store.get(key), rev = safety.get('revision');
    const exported = safety.get('export'), previous = safety.get('previous');
    let result, failure;
    previous.onsuccess = ()=>{
      try {
        result = action(store,safety,current.result,rev.result,exported.result,previous.result);
      } catch (error) {
        failure = error;
        tx.abort();
      }
    };
    tx.onabort = ()=>reject(failure || tx.error || Error('Scrittura annullata'));
    tx.oncomplete = ()=>resolve(result);
  });
}

async function initialize() {
  db = await openDB();
  const initial = await transact((store,safety,current,rev,date,previous)=>{
    if (rev !== undefined) {
      check(Number.isSafeInteger(rev) && rev > 0);
      return {data:validate(current),rev,date,previous};
    }
    // Conserva entrambe le fonti originali prima di scegliere quella più recente.
    const raw = localStorage.getItem(key);
    const local = raw === null ? undefined : validate(JSON.parse(raw));
    if (current !== undefined) validate(current);
    const data = local && (!current || local.updated >= current.updated) ? local : current || fresh();
    safety.add({current,local},'migration');
    safety.add(1,'revision');
    store.put(data,key);
    return {data,rev:1};
  });
  state = initial.data;
  revision = initial.rev;
  lastExport = initial.date;
  recovery = initial.previous;
  storage = 'Archivio locale';
}

async function persist(snapshot,restore=false) {
  const previous = await transact((store,safety,current,rev)=>{
    check(rev === revision,'Modifiche in un’altra finestra. Esporta e riapri.');
    validate(current);
    validate(snapshot);
    if (restore) safety.put(current,'previous');
    store.put(snapshot,key);
    safety.put(rev+1,'revision');
    return current;
  });
  revision++;
  if (restore) recovery = previous;
}

function save() {
  state.updated = Date.now();
  const snapshot = structuredClone(state);
  dirty = true;
  storage = 'Salvataggio…';
  showStatus();
  const operation = queue.then(async()=>{
    try {
      await persist(snapshot);
      if (queue !== operation) return;
      dirty = false;
      storage = 'Archivio locale · salvato';
    } catch {
      dirty = true;
      storage = 'memoria temporanea · esporta e riapri';
    }
    showStatus();
  });
  queue = operation;
}

async function exportBackup() {
  const data = validate(structuredClone(state));
  const backup = {format:'diario-meso',schema:2,data,sha256:await digest(data)};
  download('diario-meso-backup-'+new Date().toISOString().slice(0,10)+'.json',
    JSON.stringify(backup,null,2),'application/json');
  const date = Date.now();
  await transact((store,safety)=>{ safety.put(date,'export'); });
  lastExport = date;
  renderData();
  $('message').textContent='Verifica il salvataggio in File.';
}

async function restoreBackup(candidate) {
  validate(candidate);
  if (!confirm('Sostituire il diario? La copia locale precedente verrà sostituita con i dati attuali.')) return;
  const main = document.querySelector('main');
  main.inert = true;
  try {
    await queue;
    check(!dirty,'Modifiche non salvate. Esporta e riapri.');
    await persist(candidate,true);
    state = candidate;
    render();
    renderData();
    $('message').textContent='Ripristino completato. Copia precedente disponibile sul dispositivo.';
  } finally {
    main.inert = false;
  }
}

function bindBackup() {
  $('lastExport').textContent = 'Ultima esportazione JSON avviata su questo dispositivo: ' +
    (lastExport ? new Date(lastExport).toLocaleString('it-IT') : 'nessuna registrata');
  const report = err=>{ $('message').textContent='Operazione non riuscita: '+err.message; };
  $('export').onclick = ()=>exportBackup().catch(report);
  $('undo').disabled = !recovery;
  $('undo').onclick = ()=>restoreBackup(structuredClone(recovery)).catch(report);
  $('import').onchange = async event=>{
    const file = event.target.files[0];
    event.target.value = '';
    if (!file) return;
    try { await restoreBackup(await unpack(file)); }
    catch (err) { report(err); }
  };
}
