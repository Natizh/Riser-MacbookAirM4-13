<div align="center">

# MacBook Air M4 × Samsung T7

**Un SSD integrato sotto il Mac, con un piccolo rialzo costruito intorno.**

[English](README.md) · [File del modello](cad/v08/) · [Scelte progettuali](docs/DESIGN.md) · [Condividi una prova della v8](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml)

![Illustrazione del supporto SSD con i due appoggi laterali visibili](assets/hero-lateral-pads.png)

<sub>Render illustrativo con i due appoggi laterali visibili, stilizzato con AI. Geometria effettiva dei file: <a href="assets/cad-v08-mesh.png">anteprima CAD</a>. Le foto del montaggio qui sotto saranno della v7.</sub>

</div>

## Perché l'ho fatto

Volevo tenere un **Samsung T7 da 2 TB** insieme al mio **MacBook Air 13″ M4 (2025)** senza complicare l'uso quotidiano: niente disco libero da spostare e meno ingombro del cavo.

Ho evitato di fissarlo dietro lo schermo per non aggiungere peso e leva su display e cerniere. Ospitarlo **sotto il computer**, dentro un supporto posteriore stampato in 3D, mi è sembrata la soluzione più durevole per il mio utilizzo.

L'obiettivo principale è lo storage integrato. Il piccolo rialzo deriva dallo spazio necessario per ospitarlo.

## Le scelte, in breve

| Scelta | Il mio ragionamento |
| --- | --- |
| **SSD sotto il Mac** | Tenere il disco insieme al computer senza aggiungere peso al display. |
| **Aperture nel corpo** | Evitare un blocco pieno sotto Mac e SSD, lasciando passaggi per l'aria e la dispersione del calore. |
| **Più distanza dalla scrivania** | Il rialzo lascia più spazio rispetto al Mac appoggiato sui suoi piedini. Potrebbe favorire la dissipazione passiva, ma non ho misurato un miglioramento termico. |
| **Un pezzo posteriore + dima rimovibile** | Mantenere semplice il montaggio e rendere più ripetibile il posizionamento al centro. |

## Due appoggi laterali

Il Mac appoggia sulle **due fasce laterali**. Nel mio montaggio v7 ho applicato il **nastro biadesivo solo su queste due superfici di contatto**: la piattaforma centrale e le aperture restano libere. Il biadesivo che ho usato è dichiarato resistente fino a **40 °C**.

## Un cavo che non intralci

Ho ordinato entrambe le varianti di [questo cavo USB-C corto](https://it.aliexpress.com/item/1005009065780108.html) e le proverò appena arrivano. L'idea è farlo passare vicino al corpo del computer, lasciarlo collegato tra un utilizzo e l'altro e riporre tutto nella custodia senza un anello di cavo libero.

Per un montaggio simile cercherei un **cavo dati corto, con connettore angolato o a U poco sporgente**, ma abbastanza lungo da seguire il percorso senza tirare. Un minimo di gioco vicino alle porte conta più di scegliere il cavo più corto in assoluto. Confronterò le due varianti per lunghezza utile, sporgenza dei connettori e spazio nella custodia prima di scegliere quale lasciare montata.

[Componenti, scelta del cavo e verifiche](docs/HARDWARE.md).

## A che punto sono

| Versione | Stato |
| --- | --- |
| **v7 — prototipo reale** | Stampato e provato con il T7. Nel mio test i piedini anteriori hanno richiesto spessori di circa **2 mm** per eliminare l'oscillazione. La dima piatta aveva bisogno di nastro per restare allineata. |
| **v8 — ultima revisione del progetto** | Dima con battute verticali e appoggi rivisti. Il file incluso usa la **correzione di −2 mm sugli appoggi**; l'altezza massima del modello è circa **16,89 mm**. Mi manca ancora una prova fisica di stabilità per considerare risolto l'appoggio. |

Le correzioni delle tolleranze e le prime prove sono nel [diario del progetto](docs/BUILD_LOG.md).

## Il mio montaggio v7

Qui caricherò le foto della **v7 montata sul mio Mac**. Documentano quel prototipo; la v8 richiede ancora la sua prova di montaggio.

| Vista del montaggio | Fondo e SSD | Profilo e piedini |
| :---: | :---: | :---: |
| ![Spazio per la foto del montaggio v7](assets/photos/v07/installed.jpg) | ![Spazio per la foto del fondo v7](assets/photos/v07/underside.jpg) | ![Spazio per la foto del profilo v7](assets/photos/v07/side-profile.jpg) |

## Se stampi la v8, mi farebbe piacere un riscontro

[Apri una segnalazione](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml) con **file e correzione usati, altezza misurata del supporto in mm e stabilità del Mac**. L'altezza del riser è distinta dall'altezza dello strato nello slicer.

Una foto laterale degli appoggi, stampante/materiale ed eventuali spessori mi aiuterebbero a perfezionare l'altezza. Lo spessore sotto i piedini anteriori non determina direttamente la correzione posteriore.

## File e approfondimenti

- **[3MF e STL della v8](cad/v08/)** — il 3MF contiene riser e dima aggiornata; gli STL sono le due mesh separate.
- [Stampa](docs/PRINTING.md) · [Montaggio e appoggi](docs/FIT_AND_ASSEMBLY.md)
- [Origine e attribuzione](docs/ATTRIBUTION_AND_LICENSE.md) — sono partito da un riser su MakerWorld; devo ancora verificarne i termini prima di una distribuzione pubblica dei CAD.

I riscontri di chi lo stampa mi farebbero comodo per migliorarlo.
