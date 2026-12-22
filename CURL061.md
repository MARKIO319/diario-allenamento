# Curl in piedi con manubri · prova 0.6.1

[Uomo in movimento](https://github.com/MARKIO319/diario-allenamento/blob/v0.6.1-verified/variants/curlstand-uomo-loop.webp) · [Donna in movimento](https://github.com/MARKIO319/diario-allenamento/blob/v0.6.1-verified/variants/curlstand-donna-loop.webp) · [Modello precedente](https://github.com/MARKIO319/diario-allenamento/blob/v0.6.1-verified/media/curlstand-loop.webp) · [Rematore di riferimento](https://github.com/MARKIO319/diario-allenamento/blob/v0.6.1-verified/media/row.gif)

![Confronto del riferimento, modello precedente e tre pose dei due nuovi modelli](confronto-061.jpg)

Nella superserie bicipiti la prima dimostrazione segue la stessa scelta di Dati → Dimostrazioni. Standard conserva il modello 0.6. Uomo e Donna mostrano una posa ferma fino a Riproduci. Una variante illeggibile torna alla posa standard, con lo schema GIF ancora disponibile. La preferenza locale resta fuori da archivio e backup. Il curl su panca a 45° rimane invariato.

## Movimento e limiti

Un solo movimento bilaterale dimostrativo. Stessi angoli, tempi e inquadratura, con lunghezze degli arti adattate alle proporzioni. La rotazione avviene intorno ai gomiti con busto fermo, senza oscillazioni. Il manubrio segue la mano. Mesh continua con pesi articolari e adattamento di dita, polso e abiti. 21 pose distinte in salita, ritorno sulle stesse pose senza duplicare gli estremi, 40 fotogrammi a 70 ms (2,8 s). La cadenza illustrativa non prescrive una velocità. [Studio di riferimento sul curl](https://pmc.ncbi.nlm.nih.gov/articles/PMC3737788/). Il rematore serve solo al confronto visivo.

Il controllo geometrico approssima i dischi con cilindri e cerca vertici di corpo e abiti all’interno. Non verifica la forza della presa o tutti i contatti tra superfici. Dita, tessuto, pelle e volto sono semplificati. Nessuna simulazione muscolare o validazione professionale. Far valutare presa, escursione e posizione dei gomiti prima di estendere il pilot.

## Provenienza e diritti

- [MakeHuman](https://www.makehumancommunity.org/about/license.html) e [licenza MPFB2, sezioni C e D](https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/LICENSE.md). Dati CC0 da src/mpfb/data alla revisione indicata nel link. Base 3dobjs/base.obj con UV e centri articolari, rigs/standard/weights.default.json e target macrodetails african, asian, caucasian young e universal young maxmuscle averageweight, per male e female. Nessun codice del plugin incluso.
- [Pacchetto ufficiale](https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html) · [ZIP CC0](https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip) · SHA-256 b542127a8e25547c7c29c19f2d1d2adb9a664c80396ecd694095dbc8028a0107. Controllo nel catalogo packs/makehuman_system_assets.json per ogni componente utilizzato, incluse mesh e mappe.
- Pelli young_caucasian_male e young_caucasian_female (diffuse), completo male_casualsuit06 (maglia e pantaloni ricolorati, mappa AO), shoes06 (diffuse), capelli short01 e ponytail01 (diffuse e trasparenza), occhi low-poly con brown_eye, eyebrow001 con trasparenza. Tutti CC0.
- Posa procedurale, attrezzi, palestra, illuminazione e materiali procedurali creati per il pilot. Nessuna fotografia o scansione di utenti. Nessun modello sorgente o software di rendering richiesto dal browser. Le due miniature storiche nel confronto provengono dai file già presenti nel diario. Didascalie rasterizzate con DejaVu Sans di sistema.

## Riproduzione dei render

Da una cartella temporanea predisporre d come collegamento a src/mpfb/data e core come radice del pacchetto CC0 decompresso. Impostare SCRIPT sul percorso assoluto di tools/curl061 del checkout. Usare Blender 4.3.2 con NumPy, Python con NumPy, oidn 0.2.1 e Pillow con supporto WebP animato. I comandi rigenerano anche i file di anteprima nel checkout. La compressione può variare secondo la piattaforma.

```bash
mkdir -p raw clean
python "$SCRIPT/check.py"
for model in male female
do
  SAMPLES=4 blender -b -t 2 --python-exit-code 1 -P "$SCRIPT/render.py" -- "$model" $(seq 0 20)
done
python "$SCRIPT/clean.py" raw/*.png
python "$SCRIPT/pack.py"
```

Dalla radice del progetto rigenerare gli hash con `python tests/assets.py`. Il confronto JPEG resta fuori dalla cache offline.
