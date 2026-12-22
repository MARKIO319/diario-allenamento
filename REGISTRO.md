# Diario Allenamento · Registro

## 0.5 · sviluppo su dev/v0.5

Base v0.4-verified, commit 588af1478060853e1667465d01e9db75a8203d5f. In attesa di collaudo iPhone e nuova approvazione per merge e rilascio.

- ad55b9f · Scheda compatta, aree sicure e controlli da almeno 44 px. Il confronto usa l'ultima serie corrispondente completata con kg compilati. Le settimane senza carico vengono saltate. La copia resta manuale e preserva i valori già inseriti.
- c362bc9 · L'ultima spunta chiude l'esercizio e sposta il focus al successivo incompleto. In assenza di successivi il focus resta sul titolo appena chiuso. Nessun ritorno automatico a inizio giornata. Riapertura, correzioni e archiviazione restano manuali.
- 719460d · In Dati, suono facoltativo disattivato in origine. Preferenza locale separata dai backup. Web Audio avviato da gesto, tono breve generato offline solo in primo piano con contesto attivo. Nessuna sveglia di sistema. Scadenze recuperate con oltre 1,5 s di ritardo restano visive. Il timer conserva la scadenza durante la sospensione se il processo sopravvive. La chiusura lo termina.
- Nessuna modifica a schema, archivio, piano, durate, manifest e media. Cache aggiornata con `python tests/assets.py`.

### Verifiche in ambiente separato

Con Python e Playwright dalla radice, solo dati sintetici su loopback e percorso Pages. `python tests/regression.py` in Chromium verifica aggiornamenti 0.3 → 0.4 → 0.5, installabilità, 23 GIF offline, backup v1 e v2, errori e rollback, concorrenza e programma completo. Le prime riaperture intermittenti nel test sono state risolte aspettando esplicitamente il worker attivo e la rimozione della cache precedente.

`python tests/mobile.py` e `python tests/mobile.py webkit` verificano layout a 320, 375 e 430 px, interazioni touch, carichi e copia, focus, superserie, circuiti, riapertura, storico e timer. Il server viene spento dopo l'installazione. WebKit Linux ha dato un errore interno con l'emulazione offline di Playwright, quindi per quel motore si usa solo lo spegnimento del server. Il test audio anticipa la scadenza in memoria e osserva l'avvio dell'oscillatore. Volume, udibilità, sospensione e modalità silenziosa richiedono un iPhone.

### Collaudo fisico 0.5 ancora da eseguire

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
