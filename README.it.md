<div align="center">

# MacBook Air M4 × Samsung T7

**Un SSD integrato sotto il Mac, con un piccolo rialzo costruito intorno.**

[English](README.md) · [File CAD e varianti](docs/MODEL_FILES.md) · [Scelte progettuali](docs/DESIGN.md) · [Condividi una prova](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml)

![Render diretto dello STL di riferimento con i due appoggi laterali rialzati](assets/cad-reference.png)

<sub>Geometria di riferimento identica alla v7, renderizzata direttamente dal suo STL in Blender. I due appoggi rialzati sono presenti in quel file. <a href="docs/GEOMETRY_AUDIT.md">Misure e sorgenti dei render</a>.</sub>

</div>

## Perché l'ho fatto

Volevo tenere un **Samsung T7 da 2 TB** insieme al mio **MacBook Air 13″ M4 (2025)** senza complicare l'uso quotidiano: niente disco libero da spostare e meno ingombro del cavo.

Ho evitato di fissarlo dietro lo schermo per non aggiungere peso e leva su display e cerniere. Ospitarlo **sotto il computer**, dentro un supporto posteriore stampato in 3D, mi è sembrata la soluzione più durevole per il mio utilizzo. L'obiettivo principale è lo storage integrato; il rialzo ricava lo spazio per ospitarlo.

## Altri modelli con le stesse misure

Apple dichiara **304,1 × 215 × 11,3 mm (larghezza × profondità × altezza)** per il mio [Air 13″ M4 (2025)](https://support.apple.com/en-lamr/122209) e per questi altri modelli:

| Modello — specifiche ufficiali Apple | Dimensioni esterne | Stato della prova con il supporto |
| --- | --- | --- |
| [MacBook Air M2 (2022), schermo da 13,6″](https://support.apple.com/en-ie/111867) | 304,1 × 215 × 11,3 mm | Stesse misure dichiarate; non provato da me. |
| [MacBook Air 13″ M3 (2024)](https://support.apple.com/en-us/118551) | 304,1 × 215 × 11,3 mm | Stesse misure dichiarate; non provato da me. |
| [MacBook Air 13″ M5 (2026)](https://support.apple.com/en-us/126320) | 304,1 × 215 × 11,3 mm | Stesse misure dichiarate; non provato da me. |

Li considero **candidati per una prova di montaggio**. Le dimensioni pubblicate non descrivono superfici inferiori di contatto, posizione dei piedini o spazi intorno alla cerniera; anche dima e percorso del cavo vanno verificati sul singolo modello. La mia prova fisica resta il montaggio M4/v7 descritto sotto. Dimensioni verificate sulle specifiche Apple il 25 novembre 2026.

## Come ho montato la v7

Il Mac appoggia su **due fasce laterali rialzate**. Ho applicato il **biadesivo solo su queste superfici**, lasciando libere la zona centrale e le aperture. Il nastro che ho usato è dichiarato resistente fino a **40 °C**.

Dopo il montaggio, i **due piedini anteriori, dal lato del trackpad**, restavano sollevati dalla scrivania: appoggiando le mani vicino al bordo anteriore, il Mac oscillava. Ho aggiunto piccoli spessori di circa **2 mm sotto entrambi i piedini**; con questa correzione è stabile nel mio utilizzo quotidiano.

Questa prova ha motivato la v8, che ribassa i due appoggi laterali. Una possibile causa è l'altezza complessiva di appoggi e biadesivo: nel primo dimensionamento non avevo considerato lo spessore del nastro. È un'ipotesi da verificare con le prove delle varianti ribassate.

Le aperture e il maggiore spazio dalla scrivania lasciano margine alla dissipazione passiva. Non ho misurato un miglioramento termico né la temperatura dell'insieme montato.

## Le varianti v8

Il pacchetto v8 contiene **varianti di altezza, tutte con la stessa inclinazione degli appoggi di circa 4,40°**. Ho incluso tutte e quattro le coppie STEP/STL originali:

| Variante | Ribassamento appoggi | Altezza massima CAD | Gradino rispetto alla piattaforma centrale |
| --- | ---: | ---: | ---: |
| Riferimento, geometria identica alla v7 | 0 mm | 18,886 mm | ≈2,0 mm |
| v8 −1 mm | 1,0 mm | 17,886 mm | ≈1,0 mm |
| v8 −1,5 mm | 1,5 mm | 17,386 mm | ≈0,5 mm |
| v8 −2 mm **TEST** | 2,0 mm | 16,886 mm | ≈0 mm: praticamente a filo |

**Il 3MF combinato contiene la variante −2 mm TEST**, non un riser con inclinazione diversa. In quella variante il gradino del riferimento si annulla. Queste sono quote CAD: non misurano l'inclinazione effettiva del Mac né dimostrano la stabilità dell'appoggio.

La **v7 con gli spessori anteriori è il montaggio che uso attualmente**. Le varianti di altezza v8 restano da provare. [Confronto dei modelli reali](docs/GEOMETRY_AUDIT.md).

## Un cavo che non intralci

Ho acquistato entrambe le misure di [questo cavo USB-C corto a U](https://it.aliexpress.com/item/1005009065780108.html). **La variante che si adatta al mio attuale montaggio MacBook Air M4 / Samsung T7 / v7 è la “Long model”, la più lunga.** Il diagramma del venditore indica una **quota longitudinale del corpo di 57 mm**: è una quota dell'inserzione, non una mia misura.

Il Mac entra nella **mia custodia con riser, SSD e cavo sempre collegati**. Posso anche **sfilare il T7 senza staccare il supporto dal Mac**. Sto ancora usando la v7 con gli spessori anteriori; queste prove non confermano il montaggio della v8. [Componenti, quote del cavo e prove di montaggio](docs/HARDWARE.md).

## Il mio montaggio v7 — fotografie

Tre immagini di presentazione basate sul **prototipo v7 realmente stampato e montato**, con lo sfondo domestico sostituito da uno neutro per ragioni di privacy. Le varianti CAD v8 mostrate altrove **non** sono ancora state collaudate fisicamente.

| Profilo montato | Samsung T7 e cavo USB-C | Fondo — riser ventilato |
| :---: | :---: | :---: |
| ![MacBook Air M4 appoggiato sul raiser posteriore bianco, vista laterale](assets/photos/v07/installed.jpg) | ![Dettaglio del Samsung T7 inserito nella sede e del cavo USB-C corto](assets/photos/v07/ssd-detail.jpg) | ![Vista quadrata del fondo con il supporto bianco ventilato sul lato posteriore lungo del MacBook](assets/photos/v07/underside.jpg) |
| Il supporto posteriore ospita l'SSD senza appesantire lo schermo. | Il T7 è inserito nella sede stampata e collegato con un cavo USB-C corto e poco sporgente. | Le feritoie lasciano libera parte della superficie; il riser segue il **lato lungo posteriore** del computer. |

**Nota importante sulla v7:** i due **piedini anteriori più vicini all'utilizzatore (lato trackpad)** non sono visibili in queste immagini. Nel montaggio reale ho aggiunto **spessori di circa 2 mm sotto entrambi**, perché i due appoggi posteriori rialzati della v7 (insieme allo spessore del biadesivo) lasciavano i piedini anteriori sollevati e il Mac oscillava. Con gli spessori è stabile nel mio utilizzo. Le varianti v8 con appoggi ribassati mirano a correggere il problema, ma devono ancora essere verificate fisicamente.

*Immagini di presentazione rielaborate, non disegni CAD dimensionalmente fedeli. Per le misure e i limiti delle prove vedi [l'audit geometrico](docs/GEOMETRY_AUDIT.md) e [le note di montaggio](docs/FIT_AND_ASSEMBLY.md).*

## Se lo stampi, mi farebbe piacere un riscontro

[Apri una segnalazione](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml) indicando **nome esatto del file/variante**, altezza misurata, spessore di biadesivo e appoggi aggiunti, e se il Mac è stabile oppure oscilla. Una foto laterale dei piedini sarebbe utile. Altezza totale del supporto e altezza dello strato nello slicer sono due misure diverse.

[Diario](docs/BUILD_LOG.md) · [Stampa](docs/PRINTING.md) · [Montaggio](docs/FIT_AND_ASSEMBLY.md) · [Origine e attribuzione](docs/ATTRIBUTION_AND_LICENSE.md)
