# Dimostrazioni 0.6.2

[Confronto delle 16 varianti](confronto-062.jpg) · [Inventario per ID, byte e fonti tecniche](INVENTARIO.md)

### Rematore su panca a 32°

[Uomo](variants/row-uomo-loop.webp) · [Donna](variants/row-donna-loop.webp) · [Base 3D](media/row-loop.webp) · [Schema 2D](media/row.gif)

Il vecchio rematore resta recuperabile nel tag v0.6.1-verified. I manubri seguono la presa, il torace resta appoggiato, le spalle non si sollevano e i gomiti si spostano indietro. La [dimostrazione tecnica](https://www.muscleandstrength.com/exercises/chest-supported-dumbbell-row) illustra una presa neutra. L’inclinazione di 32° segue la scheda. La presa disegnata è illustrativa. Lo schema laterale proietta una sola coppia di arti per leggibilità.

### Scelta e copertura

In Dati → Dimostrazioni scegliere Uomo, Donna, Base 3D o Schema 2D. In ogni scheda compatibile il menu sopra l’immagine permette di scegliere una modalità per quel movimento oppure Predefinito. La preferenza generale usa la chiave locale esistente meso.demo.model. Il valore standard corrisponde ora a Base 3D. Le eccezioni locali aggiungono alla chiave un punto e l’ID del movimento. Restano sul dispositivo, fuori dal backup. Se manca l’accesso alla memoria locale valgono per l’apertura corrente.

I modelli partono fermi. Per vedere uno schema animato toccare Riproduci. Chiudere la scheda interrompe la riproduzione. Le due tenute sono statiche. In caso di errore su un modello il diario indica il passaggio alla posa Base e poi allo schema, se disponibile. L’errore non cancella la scelta.

Il conteggio riguarda movimenti distinti. Hip thrust ha una sola dimostrazione per due giorni. I due curl hanno quattro scelte ciascuno. Nella superserie tricipiti il pushdown ha quattro scelte, la French press conserva il solo schema. Restano da chiarire sette varianti con schema e due senza immagini. Le domande specifiche per la trainer sono nell’inventario.

### Render, licenze e limiti

Le [licenze e i percorsi del pilot](CURL061.md) valgono per la stessa mesh, pesi, target, completo, scarpe, occhi, sopracciglia, capelli e mappe. Verificati di nuovo il file delle licenze MPFB2, l’impronta del pacchetto ufficiale e le nove voci CC0 del catalogo. Base 3D usa la media dei due modelli con colori neutri. Nessuna copia di foto o modelli commerciali. Geometrie degli attrezzi, shader, traiettorie e nuovo schema 2D originali. Le 22 GIF già presenti mantengono provenienza e stato dei diritti precedenti. La licenza CC0 riguarda i componenti MakeHuman, non le GIF preesistenti. Didascalie rasterizzate con DejaVu Sans.

Blender esporta le traiettorie delle scene di pilot.py e series.py e la nuova panca a 32°. Il rig applica trasformazioni pesate ai vertici e adatta i vestiti alla posa. Inquadrature ortografiche con sfondo chiaro, luce uniforme e vista diversa secondo l’esercizio. Render OpenGL in fase di produzione degli asset. Ogni ripetizione ha 64 fotogrammi di 45 ms, senza dissolvenze. Il dead bug alterna le due diagonali in 128 fotogrammi. Il tempo del loop non prescrive la velocità. Il nuovo schema del rematore ha 32 fotogrammi di 90 ms.

I modelli sono illustrativi. Presa, dita, contatto delle scarpe e degli abiti e dimensioni delle macchine sono approssimati. La grafica non simula forze, tensione muscolare o collisioni complete. Per il crunch il disco è rappresentato al petto. L’affondo mostra un solo lato. Verificare con la trainer attrezzi, escursioni e appoggi prima di usare i render come riferimento tecnico.

### Riproducibilità

Nella cartella di lavoro temporanea predisporre d e core come nel pilot. Usare Blender 4.3.2 e Python con NumPy, Pillow e ModernGL con EGL. Questi strumenti non sono caricati dall’app. Impostare ROOT sulla radice assoluta del checkout. Generare i fotogrammi in una cartella temporanea pulita. Il confezionamento scrive le immagini nel checkout.

```bash
python "$ROOT/tools/curl061/check.py"
blender -b -t 2 --python-exit-code 1 -P "$ROOT/tools/atlas/scenes.py"
ids="row curlstand laterali curlincline rdl plank side pressa deadbug affondi y pushdown curlleg crunch abductor adductor"
OPENBLAS_NUM_THREADS=1 python "$ROOT/tools/atlas/draw.py" uomo,donna,base "$(seq -s, 0 64)" $ids
python "$ROOT/tools/atlas/pack.py" $ids
cd "$ROOT"
python tools/catalog.py
python tests/assets.py
python tools/atlas/proof.py
python tests/regression.py
python tests/mobile.py
python tests/mobile.py webkit
```

La verifica delle licenze del pilot include il test geometrico del vecchio curl. Le nuove pose sono controllate separatamente mediante i fotogrammi. Il confronto JPEG è escluso dalla cache.
