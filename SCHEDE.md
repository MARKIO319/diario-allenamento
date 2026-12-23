# Schede e archivi locali · 0.7

In **Dati**, scegli il profilo e poi **Aggiungi scheda JSON**. Verifica titolo, ID, giorni, varianti, recuperi e progressioni. La conferma aggiunge un mesociclo vuoto al profilo selezionato e lo rende attivo. Annullare o uscire dall’anteprima non scrive la scheda. L’importazione non deduce le dimostrazioni dal nome di un esercizio.

## Contratto della scheda

File JSON UTF-8 fino a 4 MiB. Tutte le proprietà indicate sono obbligatorie. Proprietà extra o duplicate sono rifiutate. I valori numerici sono interi. Gli ID iniziano con una lettera ASCII e contengono al massimo 64 caratteri fra lettere ASCII, cifre, trattino e trattino basso. Le etichette sono testo semplice non vuoto di massimo 80 caratteri, senza controlli.

| Oggetto | Proprietà |
| --- | --- |
| Radice | `format` uguale a `diario-scheda`, `schema` uguale a 1, `id` univoco nel profilo (riservato `meso1`), `title`, `weeks` da 1 a 52, `days` da 1 a 14 giorni |
| Giorno | `id` univoco nella scheda, `name`, `exercises` da 1 a 30 esercizi |
| Esercizio | `id` univoco nella scheda per quella occorrenza e variante, `name`, `variant`, `difficulty`, `instructions` fino a 800 caratteri, `rest` da 0 a 3600 secondi, `unit`, `load`, `progression` |
| Progressione | Array di esattamente `weeks` oggetti in ordine, ciascuno con `sets` da 1 a 30 e `target` per serie da 1 a 1000 ripetizioni o da 1 a 7200 secondi |

Usare `unit` uguale a `reps` oppure `seconds` e `load` uguale a `none`, `optional` oppure `kg`. Il recupero zero disattiva il timer per quell’esercizio. Limite complessivo di 10.000 serie per scheda. La prima versione del formato rappresenta serie semplici. Le superserie e i circuiti della scheda integrata restano nel formato originale. [Il test sintetico](tests/profiles.py) costruisce un oggetto minimo senza prescrizioni personali.

Un profilo ha un UUID locale con prefisso `p-`. Per cambiare programma o riusare una scheda come nuovo ciclo occorre un nuovo ID di ciclo. Una scheda già aggiunta resta immutata. Le chiavi composte conservano le associazioni esistenti.

- Profilo → ciclo → sessione `ciclo:settimana:indiceGiorno`. Settimane da 1, giorni da 0 nell’ordine immutabile della scheda.
- Sessione → record `idEsercizio:indiceSerie:indiceSottoserie`, indici da 0. Il campo storico `reps` conserva anche le durate se l’unità è `seconds`.
- Massimo 100 profili, 100 cicli per profilo. Il nome locale è modificabile, fino a 48 caratteri. Il nome non è una chiave.

## Trasferimento e ripristino

**Esporta questo profilo** include il suo nome, la selezione, le schede importate e tutto il suo storico. **Esporta archivio completo** include tutti i profili e la selezione attiva. La scheda integrata è identificata da `meso1`. Audio, modello, date locali di esportazione e copie di sicurezza rimangono sul dispositivo. I file sono in chiaro. Conservali privatamente e verifica in File che il salvataggio sia riuscito. Il CSV serve solo per consultare il ciclo selezionato.

Il contenitore ha `format` uguale a `diario-meso`, `schema` uguale a 3, `scope` uguale a `profile` o `archive`, `data` e `sha256`. Il digest esadecimale minuscolo copre la serializzazione UTF-8 JSON.stringify delle prime quattro proprietà in quest’ordine. Rileva alterazioni accidentali e non autentica la provenienza. Aprire solo file fidati. I backup vengono letti interamente in memoria.

- I backup 0.3 e schema 2 sono aggiunti come profili separati. L’importazione di un profilo nuovo mantiene il suo ID.
- Un ID già presente si può ripristinare soltanto sul profilo attivo con lo stesso ID. Il ripristino sostituisce tutti i suoi cicli, previa anteprima e conferma aggiuntiva. Un archivio completo sostituisce tutti i profili, compresi quelli assenti dal file. Per aggiungere un solo profilo usare il relativo file.
- Ogni sostituzione conserva lo stato precedente nello stesso commit IndexedDB. Le copie sono separate per ID e per archivio completo. Un’altra sostituzione dello stesso ambito aggiorna quella copia. Per recuperarla aprire la copia in Dati, leggere l’anteprima e confermare. Una copia locale non protegge dalla perdita del dispositivo.
- Chi ha accesso all’app può passare tra profili. Nessun account, caricamento del file in rete o sincronizzazione.
