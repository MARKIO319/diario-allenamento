# Diario Allenamento · Registro 0.4

## Stato e decisioni

- Baseline 0.3 collaudata su iPhone prima di questo lavoro. Tag v0.3-verified su 58d3fc0, HTML identico alla produzione alla verifica. Pages da main, radice. Sviluppo su dev/v0.4.
- 901fa21 · La 0.3 accettava strutture incomplete e annunciava l'importazione prima del commit. IndexedDB DiarioMeso passa da 1 a 2 aggiungendo safety. La migrazione conserva le due fonti in migration, usa il timestamp più recente (localStorage a parità) e lascia localStorage intatto. Da quel momento conta solo IndexedDB. Revisione per impedire sovrascritture da altre finestre. Se una fonte è incompatibile, l'avvio si ferma senza inizializzare un diario vuoto.
- JSON v1 originale leggibile. Le esportazioni usano contenitore schema 2 e SHA-256 sui dati serializzati, per rilevare corruzioni accidentali. Nessuna autenticazione. Verifiche su programma, campi, date ISO, tipi e serie previste per giornata. Senza digest nella 0.3 le modifiche formalmente valide non sono rilevabili. Ultima esportazione indica l'avvio del download. Solo File può confermarne il salvataggio.
- Una transazione conserva lo stato precedente e applica il nuovo. La UI cambia dopo il commit. Il recupero scambia le due copie. La copia locale è una sola e si perde insieme ai dati del sito. Conservare sempre backup esterni privati.
- 485a67c · Cache per scope e contenuto, installazione solo dopo verifica degli asset, attivazione alla chiusura dei client. La 0.3 già installata non mostra il nuovo avviso. Riaprendo troppo presto può comparire ancora la versione precedente.
- 72919ee · Blocco comandi durante apertura, stato salvataggio in coda, regressioni. Nessuna modifica a programma, GIF, manifest o logica timer.
- Pendenti collaudo fisico e approvazione esplicita prima di merge e pubblicazione. Versioni successive fuori ambito.

## Test ripetibili

Dalla radice con Git e tag disponibili, Python 3, Playwright Python e chromium nel PATH. Nessuna dipendenza runtime esterna. Dopo ogni modifica agli asset eseguire `python tests/assets.py` e includere sw.js aggiornato. Eseguire `python tests/regression.py`. Il server temporaneo usa il percorso Pages su loopback, con profilo isolato e soli dati sintetici.

Superati in Chromium Linux accesso dalla radice e da index.html, manifest e criteri di installabilità, passaggio 0.3 → 0.4, persistenza dopo ricarica, offline con decodifica 23 GIF, avvio manuale e automatico timer, kg e avanzamento, export e import nelle due versioni, file invalidi, errore prima della copia e abort dopo le scritture, recupero, conflitto tra schede, tutte le settimane e giornate, avvio pulito, solo localStorage, versione incompatibile e aggiornamento corrotto. Nessuna installazione fisica simulata come prova iOS.

## Collaudo iPhone da eseguire

1. Usare un'origine HTTPS di prova separata, stesso percorso e stesso indirizzo tra versioni. Non disinstallare il diario reale, non cancellare dati Safari, non fornire file personali. Prima di ogni futuro rilascio verificare in File un export privato della 0.3 reale e conservarlo fuori dal sito.
2. Installare il tag 0.3 di prova via Safari e Aggiungi alla schermata Home. Aprire online dall'icona, inserire kg, ripetizioni, note accentate e serie fittizie, archiviare una giornata, esportare in File e riaprire.
3. Servire la 0.4 sulla stessa origine di prova. Tornare online nell'app, attendere il salvataggio, chiudere tutte le finestre e riaprire dall'icona. Controllare versione, settimana, storico, serie e note. Se resta la 0.3 attendere e ripetere senza rimuovere l'app.
4. Attendere la conferma offline. In modalità aereo riavviare, aprire GIF e circuiti, cambiare settimana, verificare valori precedenti e timer manuale, automatico e ultima sottoserie, blocco schermo e scadenza. Registrare una modifica e verificare dopo riavvio del telefono.
5. Esportare 0.4, verificare file e orario dopo riapertura. Provare annullamento, JSON troncato e versione futura. Verificare dati invariati. Importare 0.3, riaprire, recuperare copia precedente, importare 0.4 e confrontare lo storico.
6. In caso di anomalia fermarsi e annotare versione iOS, passaggi e messaggio senza dati privati. Il tag recupera il codice. La 0.3 non apre IndexedDB 2 e può ripartire da dati obsoleti. Evitare downgrade sul dispositivo migrato, preservare le copie e correggere in avanti.
