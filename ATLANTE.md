# Dimostrazioni 0.6.3

[Prima e dopo](confronto-063.jpg) · [Confronto delle 16 varianti](atlante-063.jpg) · [Inventario per ID, byte e fonti tecniche](INVENTARIO.md)

### Rematore su panca a 32°

[Uomo](variants/row-uomo-loop.webp) · [Donna](variants/row-donna-loop.webp) · [Base 3D](media/row-loop.webp) · [Schema 2D](media/row.gif)

Il vecchio rematore resta recuperabile nel tag v0.6.1-verified. I manubri seguono la presa, il torace resta appoggiato, le spalle non si sollevano e i gomiti si spostano indietro. La [dimostrazione tecnica](https://www.muscleandstrength.com/exercises/chest-supported-dumbbell-row) illustra una presa neutra. L’inclinazione di 32° segue la scheda. La presa disegnata è illustrativa. Lo schema laterale proietta una sola coppia di arti per leggibilità.

### Scelta e copertura

In Dati → Dimostrazioni scegliere Uomo, Donna, Base 3D o Schema 2D. La chiave generale meso.demo.model si conserva. Il valore standard indica Base 3D. Le vecchie eccezioni per movimento rimangono inutilizzate. Se il browser blocca la memoria locale la preferenza dura per l’apertura corrente. Nessuna preferenza viene inserita nel backup degli allenamenti.

I modelli partono fermi. Per vedere uno schema animato toccare Riproduci. Chiudere la scheda interrompe la riproduzione. Le tenute sono statiche. Se la scelta manca nel catalogo o il caricamento fallisce, il diario cerca la Base 3D dello stesso movimento, poi lo schema corrispondente. Se manca anche lo schema lascia le istruzioni e nasconde i comandi di riproduzione. La scelta generale rimane invariata.

Il conteggio riguarda movimenti distinti. Hip thrust ha una sola dimostrazione per due giorni. I due curl hanno quattro scelte ciascuno. Nella superserie tricipiti il pushdown ha quattro scelte, la French press conserva il solo schema. Restano da chiarire sette varianti con schema e due senza immagini. Le domande specifiche per la trainer sono nell’inventario.

### Render, licenze e limiti

Le [licenze e i percorsi del pilot](CURL061.md) valgono per la stessa mesh, pesi, target, completo, scarpe, occhi, sopracciglia, capelli e mappe. Verificati di nuovo il file delle licenze MPFB2, l’impronta del pacchetto ufficiale e le nove voci CC0 del catalogo. Base 3D usa la media dei due modelli con colori neutri. Nessuna copia di foto o modelli commerciali. Geometrie degli attrezzi, shader, traiettorie e nuovo schema 2D originali. Le 22 GIF già presenti mantengono provenienza e stato dei diritti precedenti. La licenza CC0 riguarda i componenti MakeHuman, non le GIF preesistenti. Didascalie rasterizzate con DejaVu Sans.

Il confronto con la 0.6.2 evidenzia tre cambiamenti di resa. La proiezione ortografica aveva appiattito la prospettiva. Lo sfondo uniforme aveva tolto i riferimenti alla palestra e agli appoggi. Il colore per vertice aveva ridotto il dettaglio di tessuti, capelli e volti. Non è possibile dedurre quale elemento abbia pesato di più nella preferenza dell’utente.

Per Uomo e Donna del curl in piedi i quattro file sono identici a v0.6.1-verified, con ciclo originale di 40 fotogrammi da 70 ms. Gli altri render usano la scena originale di tools/curl061/render.py, incluse mesh con UV, materiali, manubri, tre luci, pavimento, parete e ottica prospettica da 101 mm. Le pose articolate sono guidate dalle traiettorie della scheda tramite tools/atlas/scenes.py e skin.py, con la mano chiusa derivata dal rig del pilot. La Base usa proporzioni medie e materiale neutro. La camera cambia angolo, distanza e profondità di campo secondo l’esercizio. La rastrelliera si sposta verso il margine nelle viste a terra o con macchine. Il disco del crunch è scuro per distinguersi dalla maglia.

Per contenere dimensioni e costo offline sono stati scelti 352 × 440 o 440 × 308 px, due campioni Cycles e riduzione del rumore con Open Image Denoise. Le animazioni rigenerate usano 32 fotogrammi da 88 ms, 64 per il dead bug completo. La minore frequenza rispetto alla 0.6.2 può essere percepibile nei gesti rapidi. Nessuna dissolvenza o interpolazione di immagini. La durata è illustrativa. I render sono distribuiti come WebP, senza motore 3D nell’app. Gli schemi della 0.6.2 restano identici.

I modelli sono illustrativi. Presa, dita, contatto delle scarpe e degli abiti e dimensioni delle macchine sono approssimati. La grafica non simula forze, tensione muscolare o collisioni complete. Per il crunch il disco è rappresentato al petto. L’affondo mostra un solo lato. Verificare con la trainer attrezzi, escursioni e appoggi prima di usare i render come riferimento tecnico.

### Riproducibilità

Nella cartella di lavoro temporanea predisporre d e core come nel pilot. Usare Blender 4.3.2 e Python con NumPy, Pillow e oidn 0.2.1. Questi strumenti non sono caricati dall’app. Impostare ROOT sulla radice assoluta del checkout. Generare i fotogrammi in una cartella temporanea pulita. La ripresa di una lavorazione riutilizza i PNG già presenti. In caso di variazioni alla scena utilizzare una nuova cartella. Il confezionamento scrive le immagini nel checkout.

```bash
python "$ROOT/tools/curl061/check.py"
blender -b -t 2 --python-exit-code 1 -P "$ROOT/tools/atlas/scenes.py"
ids="row curlstand laterali curlincline rdl plank side pressa deadbug affondi y pushdown curlleg crunch abductor adductor"
export OPENBLAS_NUM_THREADS=1 SAMPLES=2
for model in uomo donna base
do
  blender -b -t 2 --python-exit-code 1 -P "$ROOT/tools/atlas/gym.py" -- "$model" "$(seq -s, 0 2 64)" $ids
  python "$ROOT/tools/atlas/encode_gym.py" "$model" $ids
done
cd "$ROOT"
python tools/catalog.py
python tests/assets.py
python tools/atlas/compare.py
python tools/atlas/proof.py
python tests/regression.py
python tests/mobile.py
python tests/mobile.py webkit
```

La prova geometrica di curl061/check.py riguarda il pilot originale. Le altre pose richiedono verifica visiva. Le tavole comparative JPEG restano fuori dalla cache. Gli script draw.py e pack.py della 0.6.2 restano come riferimento storico e sovrascriverebbero i render correnti se eseguiti.
