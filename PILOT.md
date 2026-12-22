# Pilot 3D · versione 0.6

![Fasi delle tre dimostrazioni](pilot.jpg)

[Pressa in movimento](media/pressa-loop.webp) · [Dead bug in movimento](media/deadbug-loop.webp) · [Side plank](media/side.webp)

## Riferimenti tecnici

La scheda determina esercizio e istruzione. I riferimenti esterni servono a verificare la cinematica generale. Nessuna illustrazione, geometria o texture di terzi è incorporata.

- [Leg press 45° · Panatta](https://www.panattasport.com/en/freeweight-one/leg-press-45/). Macchina generica con slitta, guida inclinata a 45°, schienale, seduta e pedana. Le ginocchia seguono la posizione delle caviglie con segmenti di lunghezza costante. Il modello conserva un margine in estensione. Ingombri, corsa e posizione del sedile sono illustrativi.
- [Dead bug · UConn](https://health.uconn.edu/wellness-center/wp-content/uploads/sites/182/2018/07/August.pdf). Da anche e ginocchia piegate e braccia verticali si estendono gamba e braccio opposto. Il bacino resta fermo. Si torna al centro prima del cambio di lato.
- [Side plank · Mayo Clinic](https://www.mayoclinic.org/healthy-lifestyle/fitness/in-depth/core-strength/art-20546851). Gomito sotto la spalla, appoggio sull’avambraccio, tronco e bacino in linea. Posa singola con piedi sovrapposti. La scheda mantiene entrambi i lati.

## Produzione

Per la serie estesa generare prima le dodici scene aggiuntive e i relativi WebP seguendo [il registro](REGISTRO.md). Lo script del pilot aggiorna anche il catalogo, che richiede la serie completa.

Geometrie originali procedurali in Blender 4.3.2 e Cycles. Eseguire dalla radice in Bash con Pillow installato per la codifica. Nessuna dipendenza runtime. Il file pilot.jpg è un provino per il repository e non entra nella cache.

```sh
mkdir -p /tmp/frames
blender -b -t 2 -P tools/pilot.py -- pressa $(seq 0 16)
blender -b -t 2 -P tools/pilot.py -- deadbug $(seq 0 20) $(seq 41 60)
blender -b -t 2 -P tools/pilot.py -- side 0
python tools/package_pilot.py
python tests/assets.py
```

I ritorni usano gli stessi fotogrammi in ordine inverso senza duplicare gli estremi. Nessuna dissolvenza. La cadenza è illustrativa. Le pose statiche evitano l'avvio automatico anche con riduzione movimento. La scheda può tornare alla GIF originale. Le licenze dei media storici non sono rivalutate da questo pilot.

## Revisione

Controllo visivo di partenza, transizione, estremi e ritorno. Verificare con la trainer la corrispondenza della macchina e la chiarezza dell'alternanza. Mani, viso, muscolatura e punti di appoggio sono semplificati. Il modello non simula la pressione delle superfici, l'attivazione dei muscoli o il carico. Nessuna validazione professionale o prova iPhone della 0.6.

Dopo approvazione visiva, procedere per piccoli gruppi con esercizi univoci, iniziando da plank e varianti a corpo libero confermate. Prima di ogni gruppo verificare attrezzo, presa, intervallo, peso della cache e leggibilità sul dispositivo. Lasciare aperte Crunch L e Tavolo isometrico fino a conferma. Conservare il riferimento del rematore e le associazioni multiple già presenti.
