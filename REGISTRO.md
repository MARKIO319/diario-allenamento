# Diario Allenamento · Registro

## 1.0 · pubblicata

Confermati controllo generale su iPhone della 0.9, backup aggiornato e consenso al rilascio. PR #10 integrata con commit 2f76d37b5b03eb8885d31747a696c0840bb07672 e tag v1.0-published. [Deploy Pages riuscito](https://github.com/MARKIO319/diario-allenamento/actions/runs/51404974152). Questo aggiornamento del registro resta su registro/v1.0.

Sul sito pubblico in contesti Chromium temporanei con soli dati sintetici sono stati verificati versione 1.0, worker, 146 impronte incluse 113 risorse multimediali, migrazione DB 2 → 3, storico, profili, trasferimento, ripristino e recupero offline. Impostazioni separate, persistenza, sei manifest senza errori di installabilità e ritorno alla scelta predefinita in caso di errore. Chromium offline e WebKit Linux hanno rilevato tre avvii a 660 Hz e uno a 960 Hz in ciascun tema. Il passaggio 0.9 → 1.0 è stato provato in regressione locale. Il sito serviva già la 1.0 all’apertura del profilo di prova. Restano da controllare su iPhone la 1.0 e la gestione dell’icona Home. Non disinstallare.

### Prove precedenti al rilascio

[PR #10](https://github.com/MARKIO319/diario-allenamento/pull/10) da v0.9-published (8d4b1e8). Confermate visibilità della 0.9 ed esportazione del backup completo. Restano da verificare i singoli controlli fisici.

- Impostazioni raccoglie tema, testo, icona, animazioni e audio. Dati mantiene profili, programmi, importazione e backup. Chiavi delle preferenze esistenti conservate. La sola nuova chiave locale è `diario.icon`. Nessuna modifica a DB 3, backup 3, programma, logica del timer, statistiche o media.
- [Sei icone](docs/icone.png) con Attuale predefinita. I cinque SVG originali in icons generano PNG da 180, 192 e 512 px e manifest statici tramite `python tools/icons.py`. Per aggiornare le impronte eseguire `python tests/assets.py`. Nessuna dipendenza nuova nell’app. [Impostazioni chiare](docs/movimento.png) e [scure](docs/calisthenics.png) su dati sintetici.
- Scegliendo un’icona cambiano intestazione, apple-touch-icon e manifest. ID e scope restano ./ e avvio ./index.html. Chromium ha rilevato il manifest previsto senza errori di installabilità per ciascuna scelta. Nessuna prova fisica di installazione. La Home può conservare l’icona precedente. [Indicazioni Apple](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html) e [aggiornamenti dei manifest](https://web.dev/articles/manifest-updates).
- Worker 1789aaa94cd4f2a4, 146 hash SHA-256 verificati, 113 media invariati. Payload in cache 6.063.934 byte (+605.638 rispetto alla 0.9, escluso overhead del browser). Chromium ha aggiornato dalla 0.3 attraverso le versioni intermedie fino alla 1.0 con stato conservato e rifiuto di una build corrotta.
- Chromium e WebKit Linux, origine temporanea, dati artificiali, rete locale spenta dopo installazione del worker. Sei scelte persistenti, ritorno all’icona iniziale con preferenza invalida o manifest inaccessibile. Temi, testo, movimento ridotto, grafici, avvisi settimanali, nomi dei download, errori e target di tocco a 320/375/430 px. Contrasto minimo del testo campionato 6,10:1. Nessuna certificazione di accessibilità.
- Su entrambi i motori verificati migrazione DB 1 e 2 con rollback e riapertura, isolamento profili e cicli, import, collisioni, trasferimento backup, ripristino e recupero. Tutti i 113 media decodificati offline. Trigger manuale e automatico del timer, modalità silenziosa, stop e ripartenza. WebKit isolato ha registrato per ciascun tema tre avvii a 660 Hz e uno a 960 Hz. Nessun ascolto fisico.
- Prove dalla radice con Python e Playwright. Eseguire gli script in tests con estensione .py denominati regression (Chromium), tones (WebKit), icons, progress, mobile, themes, locking, migration, profiles e benchmark. Gli ultimi otto accettano l’argomento webkit per il secondo motore.
- 728 sessioni sintetiche, mediana di sette prove, 0.9 → 1.0. Apertura storico e 12 filtri in ms su Chromium 33,8 → 29,7 e 134,4 → 142,5. WebKit 37 → 29 e 145 → 178. Ripetendo su WebKit in ordine inverso le misure 0.9 → 1.0 sono 23 → 26 e 101 → 97. Differenze variabili, nessuna conclusione sulla velocità fisica. Sempre 496 nodi e nessuna immagine caricata nelle schede chiuse.

Prima del rilascio servono backup aggiornato e consenso esplicito. Dopo un eventuale rilascio verificare su iPhone profilo e storico, scelta icona e audio in Impostazioni, riapertura offline con un media e timer, esportazione completa in Dati. Non disinstallare né cancellare i dati del sito. Verificare l’aggiunta a Home solo su un dispositivo di prova senza dati reali.

## 0.9 · pubblicata

[PR #9 integrata](https://github.com/MARKIO319/diario-allenamento/pull/9) con commit 8d4b1e8deb24846c089af7136d0f60951fa6340a e tag v0.9-published. [Deploy Pages completato](https://github.com/MARKIO319/diario-allenamento/actions/runs/51375354862). Nessuna modifica successiva ai file di produzione. La nota di rilascio è sul solo branch registro/v0.9.

Confermati dall’utente il backup della 0.8 e la verifica su iPhone di grafici, storico, manubri nelle alzate a Y, esportazione e nome del backup. I dati erano ancora presenti dopo la pulizia di Safari in quella prova. Non è una garanzia di conservazione. Evitare di cancellare dati del sito o disinstallare l’app.

Prova sulla 0.9 pubblicata in contesti temporanei con dati sintetici. Chromium ha verificato pagina e worker 44e1c3a99cde2cb2, 121 hash offline, installabilità, migrazione da DB 2 a 3, persistenza di tema e testo grande, riapertura dello storico, profili e cicli isolati, backup legacy e correnti, trasferimento e recupero dopo scrittura interrotta. WebKit Linux isolato prima del merge e sul sito pubblico dopo il deploy, e Chromium offline dopo il deploy, hanno rilevato tre avvii a 660 Hz e uno finale a 960 Hz per ciascun tema. L’anomalia precedente non si è ripresentata e la causa rimane indeterminata. Controllo software senza ascolto fisico.

Restano la prova rapida iPhone 0.9 e la verifica del nuovo backup in File.

### Sviluppo 0.9

Base [0.8 pubblicata](https://github.com/MARKIO319/diario-allenamento/actions/runs/51323835915) sul commit 1239fdeb74a91c430527bddbfb641fdced075c64, tag v0.8-published.

### Interfaccia e prestazioni

- 4e48ec5 introduce **Dati → Aspetto** con tema automatico, chiaro e scuro e testo più grande. Lettura locale prima degli stili, aggiornamento immediato anche al cambio di tema di sistema in automatico. Le preferenze valgono sul dispositivo, come il modello, e non entrano nei backup. Se l’archiviazione locale è bloccata l’app indica la durata temporanea della scelta. [Chiaro](tema-chiaro-09.png) · [Scuro](tema-scuro-09.png), esempi sintetici a 375 px.
- Etichette, numeri e sottolineatura della scheda attiva accompagnano i colori. Comandi da almeno 44 px, aree sicure, grafici e input adattati. Le animazioni partono su richiesta. Attivare Riduci movimento riporta una dimostrazione in corso alla posa iniziale. È sempre possibile riprodurla esplicitamente.
- 823324d carica lo storico a blocchi di 24, mantiene accessibili tutte le sessioni, calcola i riepiloghi settimanali in una sola scansione per apertura e rimanda il dettaglio tabellare all’espansione. Il cambio dei filtri usa l’indice della vista corrente. Toccare di nuovo la scheda già attiva conserva filtri e anteprime.
- Le schede esercizio chiuse non assegnano più URL alle immagini all’avvio. Per l’uso offline il worker continua a installare tutti i media. Limite di 8 operazioni simultanee con verifica SHA-256 prima di ogni scrittura. In caso di errore si attende la fine delle operazioni in corso e si scarta la cache candidata. La nuova cache è identificata sia dal manifest delle risorse sia dal codice del worker. Il controllo di disponibilità legge le chiavi senza aprire simultaneamente 121 risposte.
- Nessuna modifica al piano, ai media, al timer, al codice di archivio, ai formati di backup, al database, all’icona o all’identità della PWA. Nessuna dipendenza esterna. Cache di 121 risorse per 5.458.296 byte, incremento di 6.189 byte.

### Misure riproducibili

Eseguire dalla radice `python tests/benchmark.py` e `python tests/benchmark.py webkit` con il tag v0.8-published presente. Mediane di 7 prove dopo riscaldamento, browser Linux a 375 × 812, worker disabilitato, ciclo sintetico di 52 settimane con 14 giornate, 728 sessioni e 8.736 serie. Tempi di JavaScript e layout sincrono, esclusi avvio, download e disegno finale dello schermo. Valori soggetti alla variabilità della macchina.

| Operazione | Chromium 0.8 → 0.9 | WebKit 0.8 → 0.9 |
| --- | ---: | ---: |
| Apertura Storico | 60,9 → 21,5 ms | 217 → 27 ms |
| 12 cambi di filtro | 137,2 → 92,9 ms | 351 → 143 ms |
| Elementi nello storico dopo i filtri | 5.499 → 496 | 5.499 → 496 |
| Immagini con sorgente nei pannelli chiusi all’avvio | 5 → 0 | 5 → 0 |

La prova verifica anche le 312 righe della tabella espansa, tutte le 728 sessioni, l’apertura dell’ultima riga e l’assenza di modifiche durante la consultazione. Il conteggio degli elementi indica il lavoro evitato nella pagina. Non misura la RAM fisica. Su una connessione lenta la preparazione offline può richiedere tempo. Attendere la conferma nell’app.

### Verifiche su dati sintetici

Eseguire dalla radice con Python e Playwright. Per i test a due motori usare il nome dello script e ripetere con argomento `webkit`. Nessuna prova su iPhone fisico.

- `tests/themes.py` superato in Chromium e WebKit con server spento dopo il primo avvio. Tema di sistema e manuale, riapertura, dimensioni normali e maggiorate a 320, 375 e 430 px, Riduci movimento, grafici, serie, timer, errori di importazione e dimensioni dei comandi. Minimo contrasto del testo campionato 6,10 a 1. Le finestre di conferma native e i selettori di file dipendono dal sistema operativo. Queste verifiche non certificano l’intera accessibilità.
- `tests/progress.py`, `tests/locking.py`, `tests/migration.py`, `tests/profiles.py` superati su entrambi i motori. Statistiche, avviso settimanale, nomi dei download 0.9, migrazioni, collisioni, trasferimento, isolamento e ripristino con errori indotti.
- `tests/mobile.py` ha decodificato 113 media offline su ciascun motore. Chromium superato. Nella prima prova WebKit in parallelo con altri processi il conteggio dei toni non coincideva con il valore previsto. La prova completa ripetuta da sola è passata. Anche `python tests/tones.py` su WebKit isolato ha rilevato, in ogni tema, tre avvii a 660 Hz e quello finale a 960 Hz. La causa iniziale non è dimostrata. Il timer esistente salta gli avvisi in ritardo di oltre 350 ms. Il controllo riguarda gli oscillatori software, senza verifica acustica su iPhone.
- `tests/regression.py` superato in Chromium dalla 0.3 attraverso la 0.8 fino alla 0.9, confronto dello stato, cache candidata corrotta rimossa, riapertura offline della build valida. Controllati i 121 hash, UTF-8 e diff del piano e del timer.

### Controllo rapido dopo un eventuale rilascio

1. Riaprire da Home, verificare versione e storico. In Dati provare il tema scuro, poi la scelta preferita, e controllare la persistenza alla riapertura.
2. Verificare in modalità aereo un esercizio e il timer. Esportare l’archivio completo e verificare in File il JSON della nuova versione. Non disinstallare.

## 0.8 · sviluppo su dev/v0.8

Punto di partenza [0.7 pubblicata](https://github.com/MARKIO319/diario-allenamento/actions/runs/51319509984), commit d783b29e6ea465ca2792db7ff643f6ed923b0967, tag v0.7-published. L’utente ha confermato l’esportazione dell’archivio completo 0.7. Nessun altro controllo fisico della 0.7 è dato per acquisito. Conferma generale ricevuta sulla 0.6.3. La [PR #8](https://github.com/MARKIO319/diario-allenamento/pull/8) è in bozza. La 0.8 richiede una nuova autorizzazione prima del rilascio.

### Funzioni e decisioni

- 086dc57 aggiunge il suggerimento locale dopo l’ultima spunta della giornata finale o la sua archiviazione esplicita. Per la scheda originale vale il Giorno 3, per quelle importate l’ultimo giorno. L’avviso riporta le giornate completate o archiviate anche quando ne mancano. Nessuna archiviazione automatica, scadenza esterna o avviso retroattivo alla prima apertura.
- La chiave locale profilo, ciclo e settimana identifica un singolo suggerimento. Finché resta in sospeso è visibile tornando in quella settimana. **Più tardi** lo chiude per la settimana, lasciando l’esportazione manuale in Dati. Avviare un’esportazione completa copre i suggerimenti in sospeso di tutti i profili inclusi. Il file va verificato in File. Le indicazioni di avvio non attestano il salvataggio.
- Schema backup 3 e IndexedDB 3 invariati. Le indicazioni settimanali sono metadati locali opzionali della radice, esclusi dai backup. I nomi file includono versione visualizzata, tipo, data e ora locali al secondo. In caso di ripetizione nello stesso secondo viene aggiunto un contatore. I nomi dei profili rimangono esclusi dai nomi file.
- 8af3e82 introduce [Progressi in Storico](progressi-08.png), anteprima sintetica a 375 px. Le settimane sono quelle del ciclo attivo scelto in Dati. Il riepilogo conta sessioni archiviate, sessioni aperte con serie o valori inseriti e serie spuntate comprese le sottoserie. Il grafico riporta il massimo settimanale per singola serie spuntata oppure il numero di serie fatte. Il registro mostra anche le righe parziali. Nessuna stima dal programma, somma di kg e tempi o aggregazione tra profili.
- Sono ammessi decimali con punto o virgola fino a tre cifre, ripetizioni intere. I valori testuali restano nella tabella. Una settimana mancante non diventa zero. Il confronto nel ciclo usa ultima meno prima misura disponibile nell’intervallo. Tra cicli importati il confronto abbina le stesse settimane e richiede la stessa firma di esercizio, variante, difficoltà, unità, carico e istruzioni. I dati non permettono di verificare se i kg siano stati inseriti sempre per singolo manubrio oppure totali.
- 93072f6 corregge soltanto le [alzate a Y sulla panca a 60°](alzate-y-08.jpg). Due manubri originali della palestra ancorati alle prese chiuse, camera posteriore più centrata per evitare l’occlusione di un peso. GIF 2D già corretta. Stesso rig e licenze documentati in [Atlante](ATLANTE.md). Verificati panca, traiettorie e 66 prese su 33 pose con `tests/y_pose.py` passando le due directory di pose generate prima e dopo. Controllati visivamente i tre fotogrammi iniziali e i 96 fotogrammi dei cicli WebP, 352 × 440, 88 ms ciascuno. La vista posteriore privilegia la leggibilità dei due pesi e mostra meno il profilo della panca. Nessuna validazione professionale implicita.
- Cache verificata con 121 hash e 5.452.107 byte, 9 byte in più della 0.7. Dei 113 media cambiano solo sei WebP. Piano, timer, icone, identità e ambito PWA invariati. Nessuna dipendenza runtime aggiunta.

### Verifiche e limiti

- `python tests/progress.py` e `python tests/progress.py webkit` superati senza server dopo il primo avvio. Verificati vuoti, valori non numerici, decimali, massimo, conteggio, filtri, confronto fra cicli, esclusione delle varianti diverse, sottoserie, persistenza e isolamento. Verificati anche avviso, rinvio, nomi e contenuto dei download JSON e nome del CSV.
- `python tests/regression.py` superato su Chromium con passaggi dalla 0.3 fino alla 0.8, confronto dello stato 0.7, worker, cache, recupero dopo errore, concorrenza, 21 giornate e 14 circuiti.
- `tests/mobile.py` superato su entrambi i motori con server spento. Decodificati tutti i 113 media. Percentile 95 nella prova locale di 20,5 ms su Chromium e 301 ms su WebKit. Verificati anche associazioni, navigazione e timer 3-2-1.
- `tests/locking.py`, `tests/migration.py` e `tests/profiles.py` superati su entrambi i motori. Confermati blocchi e revisioni concorrenti, migrazione da DB 1 e 2, isolamento, importazione legacy, trasferimento, copie di sicurezza e recupero da interruzione.

Le prove automatiche usano soltanto archivi sintetici su origini isolate. La misurazione su WebKit Linux non sostituisce l’uso fisico di Safari. I suggerimenti non si trasferiscono tra dispositivi. L’app non può verificare l’esistenza di un file omonimo già presente in File.

### Controllo rapido dopo un eventuale rilascio

1. Riaprire da Home e controllare versione, storico e un movimento in modalità aereo, comprese le alzate a Y.
2. Alla conclusione della settimana avviare il backup completo dal suggerimento, oppure subito da Dati. Verificare nome e presenza del JSON in File. Non cancellare dati o disinstallare l’app.

## 0.7 · sviluppo su dev/v0.7

Produzione [0.6.3](https://github.com/MARKIO319/diario-allenamento/actions/runs/51313868784) su 0a810eae4bfae429b30617fe0262f9f7502f33ea, checkpoint v0.6.3-published. Collaudo fisico della 0.6.3 ancora da confermare. La [PR #7](https://github.com/MARKIO319/diario-allenamento/pull/7) resta in bozza.

- 7d82cb9 introduce l’archivio locale a profili, ID stabili e migrazione con test di interruzione.
- 14883f8 collega Dati, schede, backup e cache. [Anteprima a 375 px](anteprima-07.png) e [icona originale](apple-touch-icon.png). Stessi URL, ambito e identità del manifest. Nessuna nuova dipendenza dell’app.
- 51fb965 separa le copie per profilo e archivio e verifica conflitti e trasferimenti. [Formato, limiti e istruzioni di recupero](SCHEDE.md).

### Migrazione e rischi

IndexedDB DiarioMeso 3 aggiunge vault nella transazione di upgrade. State e safety originali, se presenti, e la chiave localStorage restano intatti. Con una revisione valida si usa IndexedDB. Altrimenti si applica la priorità temporale della 0.4, con precedenza locale a parità. Il profilo iniziale riceve la scheda incorporata, tutti i record, il riferimento all’ultima esportazione e l’eventuale copia precedente. Aperture successive usano la radice già creata. Una migrazione interrotta annulla l’upgrade. Una finestra rimasta aperta può bloccarlo. Attendere il salvataggio, chiudere le altre finestre e riprovare senza cancellare dati. Se viene segnalata memoria temporanea esportare le modifiche prima di riaprire.

Le modifiche controllano la revisione nella transazione. La copia prima della sostituzione e il nuovo archivio sono scritti insieme. Il database conserva l’intera radice e le copie locali, quindi archivi molto estesi richiedono più spazio e tempo di scrittura. I test non misurano la quota di uno specifico iPhone. Il tag precedente recupera il codice. Dopo l’upgrade non effettuare downgrade del database o dell’app. Per eventuali problemi usare una correzione compatibile con schema 3 e conservare i file esportati.

### Evidenze riproducibili

Dalla radice, con tag Git presenti, Python, Playwright, Chromium e WebKit Linux. Eseguire i test su origine di prova isolata, solo dati sintetici. Aggiungere l’argomento `webkit` per il secondo motore nei test che lo supportano.

- `python tests/migration.py` e `python tests/locking.py` superati su entrambi i motori. DB 1 e 2, annullamento forzato, riapertura, sorgente intatta, profilo vuoto, attesa di chiusura, rifiuto di scritture obsolete e backup con checksum valido ma contenuto incoerente.
- `python tests/profiles.py` superato su entrambi con server spento dopo l’avvio. Schede e profili separati, input malformati, ID in conflitto, escape, tenute, kg facoltativi, storico, due contesti per il trasferimento, backup legacy e schema 3, errore di scrittura con copia già presente, ripristino per ambito e round-trip. Chromium con profilo persistente nuovo non segnala errori di installabilità.
- `python tests/regression.py` superato in Chromium. Aggiornamento effettivo del worker dalla 0.3 attraverso 0.4, 0.5 e le 0.6 fino alla 0.7, incluso confronto dello stato prima e dopo l’ultimo passaggio, avvio da localStorage, concorrenza e cache corrotta. Cache 120 risorse, 5.452.098 byte, incremento 158.012 byte dalla 0.6.3. Hash verificati. Piano incorporato, codice timer, mappa e file multimediali invariati.
- `python tests/mobile.py` superato su Chromium e WebKit con viewport mobile e server spento. Tutti i 113 media decodificati offline, quattro modalità, fallback, navigazione e timer. Percentile 95 di decodifica nel singolo ambiente di test pari a 9,2 ms in Chromium e 327 ms in WebKit. Le misure non stimano la velocità su iPhone.

### Collaudo fisico da eseguire solo dopo autorizzazione e rilascio

1. Conservare un backup precedente in File. Aggiornare online da Home, attendere la conferma offline e riaprire. Controllare versione, icona, scheda, storico, note e carichi. iOS può conservare la vecchia icona. Non disinstallare né cancellare i dati.
2. In Dati rinominare localmente il profilo, crearne uno vuoto e verificare l’assenza di storico. Tornare al primo e controllare che tutto sia invariato.
3. Su un profilo di prova importare una scheda sintetica, controllare l’anteprima e il passaggio fra cicli. In modalità aereo riaprire, verificare persistenza, timer e dimostrazioni.
4. Esportare separatamente profilo e archivio. Verificare i file privatamente. Provare sostituzione e recupero soltanto in un ambiente isolato con dati sintetici.

## 0.6.3 · sviluppo su dev/v0.6.3

Checkpoint v0.6.2-published sul merge bd8d1d1cb783b019b249cf0cd93b35b878c13070. [PR #5 integrata](https://github.com/MARKIO319/diario-allenamento/pull/5) e [deploy 0.6.2](https://github.com/MARKIO319/diario-allenamento/actions/runs/51186382948). Dopo la prova l’utente ha richiesto di ripristinare l’aspetto del curl in palestra e mantenere la selezione soltanto in Dati. Nessuna attestazione di collaudo completo della 0.6.2.

- 592bbd9 ripristina i quattro WebP del curl in piedi Uomo e Donna dal tag v0.6.1-verified. [Confronto prima e dopo](confronto-063.jpg) con rematore e plank. 8344781 salva la prima tranche in palestra e gli strumenti di rendering.
- Dati → Dimostrazioni governa l’intera scheda. La chiave meso.demo.model resta invariata. Le chiavi per singolo movimento sono ignorate e rimangono intatte. In assenza o errore del file scelto si prova Base 3D, poi Schema 2D, poi le sole istruzioni. La preferenza resta invariata. Nessuna selezione nelle schede.
- Completati i render della palestra con 4156ac7 e a4c78fb (Uomo), 0a8cb47 (Donna) e 4b8628f (Base 3D). [Tavola delle quattro modalità](atlante-063.jpg) · [Licenze, metodo e limiti](ATLANTE.md) · [Inventario e domande per la trainer](INVENTARIO.md). Sedici movimenti con quattro modalità. Le sette varianti incerte conservano lo schema. Crunch L e Tavolo isometrico restano senza immagini.
- Verificati da Git i file del curl originale e l’invarianza di programmazione, timer, 23 GIF, archivio e manifest installabile. Controllati UTF-8 e diff, pacchetto CC0 e 119 impronte SHA-256. Ispezionati partenza, flessione, estremo e ritorno delle sequenze rigenerate. Corretto il contrasto del disco e liberata la vista degli appoggi a terra. Verificati tutti i fotogrammi codificati. Le immagini restano dimostrazioni da valutare con la trainer.
- [PR #6](https://github.com/MARKIO319/diario-allenamento/pull/6) in bozza. Prove con soli dati sintetici dalla radice e da index.html, su viewport mobile. Superati tests/regression.py (Chromium), tests/mobile.py e tests/mobile.py webkit (Linux). Aggiornamenti dalla 0.3 fino alla 0.6.3 inclusa la 0.6.2 pubblicata. Verificate preferenze precedenti, 113 media offline a server spento, associazione delle schede, errori di caricamento simulati, timer, backup e ripristino, recupero, scritture concorrenti e aggiornamento corrotto. Provato anche un catalogo parziale in Chromium rimuovendo progressivamente le voci del rematore dalla sola memoria della pagina di test.
- Cache di 5.294.086 byte, in calo di 2.632.320 byte (33,2%). Durante il cambio le due cache possono occupare 13.220.492 byte più metadati. Prova locale Chromium a freddo con scheda pronta in 1,26 s e cache completa in 2,71 s. Aggiornamento in 2,49 s nella regressione. Attesa offline di img.decode() al 95° percentile di 5 ms in Chromium e 331 ms in WebKit. La decodifica su WebKit e la minore cadenza delle nuove animazioni richiedono verifica sul telefono. Nessuna prova fisica della 0.6.3 e nessun rilascio.

### Collaudo iPhone dopo eventuale autorizzazione

1. Esportare prima un backup in File. Aggiornare dall’icona senza disinstallare. Controllare versione, storico, carichi e preferenza globale.
2. In Dati → Dimostrazioni alternare Uomo e Donna. Controllare Giorno 3 → Superserie bicipiti e Giorno 2 → Rematore panca 32°. Verificare che nella scheda non ci siano selettori e che dopo la riapertura resti la scelta generale.
3. Dopo la conferma offline provare in modalità aereo Base 3D, Schema 2D, dead bug e plank. Verificare lo schema della French press e le sole istruzioni per Crunch L e Tavolo isometrico.
4. Controllare ritardi e fluidità, timer manuale e automatico, con e senza suono, ed esportare il nuovo backup locale.

## 0.6.2 · registro storico prima del rilascio

Base 4f508045c2b31b068b390c4cd31c722a04b50ad8, tag v0.6.1-verified. [PR #4 integrata](https://github.com/MARKIO319/diario-allenamento/pull/4) e [deploy 0.6.1](https://github.com/MARKIO319/diario-allenamento/actions/runs/51180822886). L’utente ha confermato bip con audio attivo e silenzio con audio spento, funzionamento di backup e ripristino e valutazione positiva del pilot con richiesta di uniformare i modelli. Nessuna attestazione di altri test fisici.

[Confronto visivo](confronto-062.jpg) · [Inventario per movimento](INVENTARIO.md) · [Riproducibilità e licenze](ATLANTE.md)

- ec11a47 introduce il rendering su mesh articolate, 697cf98 e cceec1d aggiornano i gruppi di esercizi, 77b49bd collega selettori, catalogo e cache. Successivamente la cadenza è passata da 32 a 64 fotogrammi per ripetizione a durata invariata. Controllati anche ritorno e passaggio fra cicli. Il rematore a 32° segue ora lo stesso stile degli altri modelli e dispone di uno schema originale. [Scheda tecnica della pressa](https://www.panattasport.com/it/freeweight-one/leg-press-45/).
- 16 movimenti su 25 hanno tutte e quattro le modalità. Per 7 resta lo schema e per 2 solo il testo. Ogni dubbio è esplicitato nell’inventario. Nessuna modifica a programmazione, timer, identificativi, archivio o formato dei backup.
- Verifica automatica in Chromium Linux dalla 0.3 fino alla 0.6.2, incluse 0.6 e 0.6.1 effettive da tag. Testate migrazione, preferenza precedente, backup, ripristino, errori di scrittura, recupero, concorrenza, cache corrotta, installabilità, 21 giornate e 14 circuiti. Solo dati sintetici. In Chromium e WebKit Linux, viewport mobile e server spento, verificate tutte le card, superserie, scelta globale e locale, fallback simulato, riapertura, timer e decodifica di 113 media. Verificati tutti i fotogrammi compressi e gli hash delle 119 risorse.
- Corpi delle risorse da 2.769.115 a 7.926.406 byte. Le due cache possono coesistere per 10.695.521 byte più metadati durante l’aggiornamento. In una prova locale Chromium a freddo la scheda era pronta in 0,99 s e le risorse in 2,03 s. Nella regressione l’aggiornamento ha richiesto 3,21 s. Attesa di img.decode() al 95° percentile nelle prove offline di 6,8 ms in Chromium e 103 ms in WebKit, massimo 42,5 e 349 ms rispettivamente. Sono misure locali del primo fotogramma, senza garanzia sulla fluidità su iPhone.
- Resta da verificare la validità tecnica con la trainer. Il test su iPhone di questa versione è pendente. Nessuna pubblicazione autorizzata.

### Collaudo iPhone dopo eventuale via libera

1. Esportare il backup e conservare il file. Aggiornare dall’icona senza rimuovere l’app. Controllare versione, storico, carichi e scelta precedente.
2. Impostare Donna in Dati. In Giorno 2, Rematore panca 32°, provare Uomo, Base 3D e Schema 2D. Riaprire e verificare la scelta locale. Tornare a Predefinito e controllare che ritorni Donna.
3. Dopo la conferma offline attivare modalità aereo. Verificare le due superserie del Giorno 3, dead bug, tenute, schemi residui e riproduzione. Controllare eventuali scatti o rallentamenti.
4. Verificare il recupero con e senza audio. Esportare un nuovo backup locale.

## 0.6.1 · registro storico prima del rilascio

Checkpoint v0.6-published su 773bf100f376c2e74d44447c030550f80bdc9966. [PR #3](https://github.com/MARKIO319/diario-allenamento/pull/3) integrata e 0.6 pubblicata. Confermati dall’utente il funzionamento e le sette GIF conservate per le varianti dubbie. Nessuna conferma specifica di backup 0.6 o di collaudo fisico completo.

- [Curl in piedi, confronto, licenze e procedura di rendering](CURL061.md). Due adulti sintetici. Scelta globale da Dati o dalla card, predefinita su Standard per conservare l’esperienza precedente. Chiave locale meso.demo.model indipendente dal diario. Se il browser blocca la memorizzazione, la scelta dura per la sola apertura. Nessuna estensione ad altri movimenti fino alla valutazione del pilot.
- Timer calcolato dalla scadenza. Avvisi da 130 ms a 660 Hz a 3, 2 e 1 secondo e finale da 650 ms a 960 Hz con guadagno di picco da 0,06 a 0,15. La barra scompare allo zero anche senza audio. Stop, nuovo avvio e passaggio in background interrompono il tono. Scarto degli avvisi in ritardo oltre 350 ms. Il ritorno in primo piano riallinea la barra senza recuperare avvisi. Durate, pulsanti, ultima sottoserie e chiave audio invariati.
- Restano da valutare resa visiva e presa con la trainer, volume reale e comportamento iOS. Il silenzioso, le restrizioni Web Audio e la sospensione possono impedire gli avvisi. Nessuna sveglia di sistema.

### Verifiche automatiche 0.6.1

- Superati python tests/regression.py in Chromium e python tests/mobile.py sia in Chromium sia con argomento webkit (Linux). Dati sintetici, apertura dalla radice e da index.html su viewport mobile, server spento per le prove offline. Aggiornamento 0.3 → 0.4 → 0.5 → 0.6 → 0.6.1, persistenza, backup legacy e attuali, rollback e recupero, concorrenza, 21 giornate e 14 circuiti. Archivio, piano, manifest installabile, 23 GIF e 28 WebP precedenti invariati.
- Selezione, riapertura, decodifica dei nuovi file, schema, ritorno alla posa e fallback con evento di errore simulato. Il test attende la chiusura effettiva della card prima di verificare il salvataggio. Timer manuale e automatico, quattro avvii di oscillatore in tempo reale su un conto breve, verifica deterministica di sequenza, guadagno, durata, stop, riavvio, ritardo, sospensione simulata e muto.
- 432 × 540 px. Uomo 10.388 byte posa e 107.214 ciclo. Donna 10.262 e 102.966. Ispezionati gli estremi, la flessione e il ritorno. Zero vertici rilevati dentro i dischi nelle 42 pose campionate. Resa più anatomica del modello standard, ancora meno fotografica del rematore.
- Verificati SHA-256 di 61 file. Cache 2.769.115 byte (+233.514, circa 9,2%). Durante il cambio le due cache possono richiedere 5.304.716 byte più metadati. Nell’ultima prova locale circa 2,9 s dal comando di aggiornamento alla verifica della nuova cache. Attesa di img.decode() sui quattro file già in cache entro 8 ms in entrambi i browser. Misura singola del primo fotogramma disponibile, non del costo di riproduzione o della velocità su iPhone.

### Collaudo iPhone dopo eventuale autorizzazione al rilascio

1. Prima di aggiornare esportare un backup in File. Riaprire dall’icona online, verificare versione, storico e progressi senza cancellare dati.
2. Da Dati scegliere Uomo, aprire la superserie bicipiti e riprodurre. Passare a Donna nella card, chiudere e riaprire. Verificare scelta, ritorno alla posa e schema. Il secondo curl e il rematore restano invariati.
3. Dopo la conferma offline, in modalità aereo ripetere con entrambe le varianti. Con audio attivo provare recupero manuale e da ultima sottoserie, tre bip e finale ben distinto. Verificare stop, riavvio e rientro da sospensione senza raffica.
4. Disattivare l’audio e verificare la scomparsa della barra allo zero. Esportare il nuovo backup solo sul dispositivo.

### 0.7 · solo roadmap

Profili anonimi rinominabili e mesocicli offline. Migrazione non distruttiva dello storico, nuovo profilo vuoto, ID stabili, separazione di storico e backup per profilo. Import con validazione e anteprima, compatibilità legacy e nessun cloud implicito. Per il futuro piano da concordare, considerare calisthenics e bici, corpo libero con progressioni, varianti, difficoltà, ripetizioni, tenute in secondi e carico facoltativo. Alimentazione da discutere separatamente, fuori dall’app. Nessuna scheda o menu generati.

## 0.6 · registro storico prima del rilascio

Base v0.5-verified su 5acf58a. Solo dev/v0.6 e [PR #3](https://github.com/MARKIO319/diario-allenamento/pull/3). Stile del pilot approvato. Validazione tecnica, prova fisica iPhone e approvazione al rilascio ancora pendenti.

[Anteprima delle 15 dimostrazioni](anteprima.jpg) · [Inventario completo con fonti, licenze e pesi](INVENTARIO.md) · [Pilot iniziale](PILOT.md)

- Ai tre modelli iniziali sono seguiti plank, manubri e superserie bicipiti (a1548fa), macchine e pushdown (9ca750d), affondi, Y e crunch (a8ddf4d). Il catalogo 42e9ece associa gli ID originali a 13 cicli e 2 tenute. Tutte le 23 GIF sono invariate. Il rematore resta il riferimento esistente. Sette schemi sono in attesa di dettagli. Crunch L e Tavolo isometrico restano senza immagini.
- Posa iniziale ferma, riproduzione facoltativa, ritorno alla posa e schema alternativo. Con Riduci movimento anche gli schemi animati senza modello attendono un gesto. Corretto il CSS che rendeva visibile il segnaposto nascosto.
- Verificati abbinamenti, decodifica e comandi sulle card da index.html, a server spento, in Chromium e WebKit Linux con viewport mobile. Incluse entrambe le parti delle due superserie, hip condiviso e i due casi privi di media. Ripetuti test di input, navigazione e timer.
- La regressione Chromium copre 0.3 → 0.4 → 0.5 → 0.6, persistenza, backup v1 e v2, scritture interrotte e recupero. I corpi delle risorse passano da 28 file e 1.409.109 byte a 57 e 2.535.601 byte (+79,9%). Durante l’aggiornamento le due cache possono occupare insieme 3.944.710 byte oltre ai metadati. Hash dei 57 file verificati. Nessuna modifica allo schema, al programma o alle durate.
- I fotogrammi campionati includono partenza, intermedio, estremo e ritorno. La verifica visiva riguarda la coerenza della rappresentazione. Mani, macchine e appoggi sono semplificati. I riferimenti tecnici descrivono movimenti generali, senza certificare l'esatta macchina o la tecnica personale. La pendenza della Y e del curl inclinato segue la scheda. La ripetizione di affondo rappresenta un lato e non fissa il conteggio. Il crunch mostra il disco al petto. Il tempo dei cicli è illustrativo.

### Collaudo iPhone e revisione trainer

1. Su una copia di prova isolata con dati sintetici verificare aggiornamento, storico, settimana e carichi dopo la riapertura. Conservare privatamente il backup della versione precedente.
2. Provare Riproduci, Torna alla posa e Mostra schema, con e senza Riduci movimento. Controllare i due plank statici e la leggibilità dei nomi.
3. Confrontare con la trainer appoggi, traiettorie, presa e attrezzi. Controllare in particolare le due macchine per le anche, il perno del leg curl, la corda, le panche e il disco. Risolvere i dubbi elencati nell’inventario prima di sostituire altri schemi.
4. Dopo la conferma offline riaprire in modalità aereo, controllare le superserie e l’hip thrust nelle due giornate, timer e salvataggio. Esportare e verificare il file privato.

### Riproducibilità

Usare i comandi del pilot per le prime tre scene. Per le altre dalla radice, in Bash con Blender e Pillow in ambiente di sviluppo, eseguire i comandi seguenti. Generare il catalogo completo dopo tutte le scene. I due provini JPG sono esclusi dalla cache. Nessuna libreria aggiunta all'app.

```sh
mkdir -p /tmp/frames
ids="plank curlstand curlincline laterali rdl curlleg pushdown abductor adductor affondi y crunch"
blender -b -t 2 --python-exit-code 1 -P tools/series.py -- all $ids
python tools/encode.py $ids
python tools/catalog.py
python tools/proof.py
python tests/assets.py
python tests/regression.py
python tests/mobile.py
python tests/mobile.py webkit
```

## 0.5 · pubblicata e collaudata

[PR #2](https://github.com/MARKIO319/diario-allenamento/pull/2) integrata su 5acf58a. [Deploy Pages riuscito](https://github.com/MARKIO319/diario-allenamento/actions/runs/51126214770). Conferma utente positiva dei cinque passaggi su iPhone, inclusi versione e conservazione dati, carichi precedenti, chiusura e apertura esercizi, suono timer, offline e nuovo backup. Nessuna attestazione separata di altri casi limite.

Base v0.4-verified, commit 588af1478060853e1667465d01e9db75a8203d5f.

- ad55b9f · Scheda compatta, aree sicure e controlli da almeno 44 px. Il confronto usa l'ultima serie corrispondente completata con kg compilati. Le settimane senza carico vengono saltate. La copia resta manuale e preserva i valori già inseriti.
- c362bc9 · L'ultima spunta chiude l'esercizio e sposta il focus al successivo incompleto. In assenza di successivi il focus resta sul titolo appena chiuso. Nessun ritorno automatico a inizio giornata. Riapertura, correzioni e archiviazione restano manuali.
- 719460d · In Dati, suono facoltativo disattivato in origine. Preferenza locale separata dai backup. Web Audio avviato da gesto, tono breve generato offline solo in primo piano con contesto attivo. Nessuna sveglia di sistema. Scadenze recuperate con oltre 1,5 s di ritardo restano visive. Il timer conserva la scadenza durante la sospensione se il processo sopravvive. La chiusura lo termina.
- Nessuna modifica a schema, archivio, piano, durate, manifest e media. Cache aggiornata con `python tests/assets.py`.

### Verifiche in ambiente separato

Con Python e Playwright dalla radice, solo dati sintetici su loopback e percorso Pages. `python tests/regression.py` in Chromium verifica aggiornamenti 0.3 → 0.4 → 0.5, installabilità, 23 GIF offline, backup v1 e v2, errori e rollback, concorrenza e programma completo. Le prime riaperture intermittenti nel test sono state risolte aspettando esplicitamente il worker attivo e la rimozione della cache precedente.

`python tests/mobile.py` e `python tests/mobile.py webkit` verificano layout a 320, 375 e 430 px, interazioni touch, carichi e copia, focus, superserie, circuiti, riapertura, storico e timer. Il server viene spento dopo l'installazione. WebKit Linux ha dato un errore interno con l'emulazione offline di Playwright, quindi per quel motore si usa solo lo spegnimento del server. Il test audio anticipa la scadenza in memoria e osserva l'avvio dell'oscillatore. Volume, udibilità, sospensione e modalità silenziosa richiedono un iPhone.

### Checklist storica 0.5

1. Prima di un aggiornamento autorizzato, salvare un backup 0.4 e verificarlo in File. Mantenere icona e dati. Usare dati fittizi in ambiente separato per le prove di modifica.
2. Verificare versione 0.5, storico e dati invariati. Controllare i bordi dello schermo e la leggibilità. Confrontare una serie con la settimana precedente e copiare lasciando un campo già compilato.
3. Completare una superserie, verificare il passaggio solo all'ultima spunta, riaprire e correggere. Terminare un circuito e controllare che giornata e archiviazione restino manuali.
4. Attivare il suono in Dati. Provare timer manuale e automatico in primo piano, poi disattivare e riprovare. Verificare ritorno dal blocco schermo e chiusura completa.
5. Dopo la conferma offline riaprire in modalità aereo, controllare GIF e persistenza, poi esportare un nuovo backup privato.

## 0.4 · pubblicata e collaudata

[PR #1](https://github.com/MARKIO319/diario-allenamento/pull/1) integrata. [Deploy Pages riuscito](https://github.com/MARKIO319/diario-allenamento/actions/runs/51121695742) su 588af14. HTML pubblico confrontato con main. Confermati tutti e sei i passaggi su iPhone reale, inclusi aggiornamento dalla 0.3, dati e storico invariati, offline con GIF, circuiti e timer, esportazione 0.4. Recovery e file corrotti verificati solo in automatico. Edge e WebKit su Windows non avevano confermato l'offline. Il tentativo di staging tramite tunnel è fallito per blocco di rete e il server è stato chiuso. Branch collaudo-iphone fermo alla 0.3.

### Stato e decisioni 0.4

- Baseline 0.3 collaudata su iPhone prima di questo lavoro. Tag v0.3-verified su 58d3fc0, HTML identico alla produzione alla verifica. Pages da main, radice. Sviluppo su dev/v0.4.
- 901fa21 · La 0.3 accettava strutture incomplete e annunciava l'importazione prima del commit. IndexedDB DiarioMeso passa da 1 a 2 aggiungendo safety. La migrazione conserva le due fonti in migration, usa il timestamp più recente (localStorage a parità) e lascia localStorage intatto. Da quel momento conta solo IndexedDB. Revisione per impedire sovrascritture da altre finestre. Se una fonte è incompatibile, l'avvio si ferma senza inizializzare un diario vuoto.
- JSON v1 originale leggibile. Le esportazioni usano contenitore schema 2 e SHA-256 sui dati serializzati, per rilevare corruzioni accidentali. Nessuna autenticazione. Verifiche su programma, campi, date ISO, tipi e serie previste per giornata. Senza digest nella 0.3 le modifiche formalmente valide non sono rilevabili. Ultima esportazione indica l'avvio del download. Solo File può confermarne il salvataggio.
- Una transazione conserva lo stato precedente e applica il nuovo. La UI cambia dopo il commit. Il recupero scambia le due copie. La copia locale è una sola e si perde insieme ai dati del sito. Conservare sempre backup esterni privati.
- 485a67c · Cache per scope e contenuto, installazione solo dopo verifica degli asset, attivazione alla chiusura dei client. La 0.3 già installata non mostra il nuovo avviso. Riaprendo troppo presto può comparire ancora la versione precedente.
- 72919ee · Blocco comandi durante apertura, stato salvataggio in coda, regressioni. Nessuna modifica a programma, GIF, manifest o logica timer.
### Test della 0.4 al tag verificato

Dalla radice con Git e tag disponibili, Python 3, Playwright Python e chromium nel PATH. Nessuna dipendenza runtime esterna. Dopo ogni modifica agli asset eseguire `python tests/assets.py` e includere sw.js aggiornato. Eseguire `python tests/regression.py`. Il server temporaneo usa il percorso Pages su loopback, con profilo isolato e soli dati sintetici.

Superati in Chromium Linux accesso dalla radice e da index.html, manifest e criteri di installabilità, passaggio 0.3 → 0.4, persistenza dopo ricarica, offline con decodifica 23 GIF, avvio manuale e automatico timer, kg e avanzamento, export e import nelle due versioni, file invalidi, errore prima della copia e abort dopo le scritture, recupero, conflitto tra schede, tutte le settimane e giornate, avvio pulito, solo localStorage, versione incompatibile e aggiornamento corrotto. Nessuna installazione fisica simulata come prova iOS.
