# Alternatieve export

## Overzicht

Een **alternatieve export** voegt een tweede exportoptie toe aan de exportdropdown van het PO-matchingscherm. De optie verschijnt alleen zolang het document zich in een status bevindt die u kiest, en exporteert met een exportconfiguratie die u kiest. Gebruik deze functie wanneer documenten in een bepaalde status een andere export nodig hebben dan de standaardexport, bijvoorbeeld een ander doel of een andere veldmapping voor documenten die zijn goedgekeurd en wachten op export.

De instelling staat in de sectie **Exportinstellingen** van het documenttype, niet in de sectie Inkooporder. Deze pagina legt uit hoe u de optie instelt.

## Activatiestappen

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Zoek de kaart van het documenttype en klik op het tandwielpictogram (**Meer instellingen**).
3.  Open de sectie **Exportinstellingen** en schakel **Alternatieve export** in.

    <figure><img src="../../../../../../.gitbook/assets/po-settings-alternate-export-20261103-nl.png" alt="Exportinstellingen van het documenttype Factuur met Alternatieve export aan, de statuskeuze en de exportconfiguratie"><figcaption><p>De schakelaar <strong>Alternatieve export</strong> in <strong>Exportinstellingen</strong>. Zodra die aan staat verschijnen <strong>Status</strong> en <strong>Exportconfiguratie</strong> ernaast.</p></figcaption></figure>

## Hoe in te stellen

Zodra de instelling is ingeschakeld, kunt u een documentstatus kiezen en een vooraf gedefinieerde exportconfiguratie toewijzen.

* **Status** - de documentstatus waarin de extra exportoptie wordt aangeboden.
* **Exportconfiguratie** - de exportconfiguratie die deze optie gebruikt.

Om exportconfiguraties aan te maken of te wijzigen, zie [Export](../../../../document-processing/export/README.md).

Kies een van de volgende statussen. Statussen zoals **Gevalideerd, in afwachting van export** of **Goedgekeurd in afwachting van export** zijn typische keuzes, omdat het document er klaar is om DocBits te verlaten:

* Geclassificeerd
* In afwachting van bevestiging
* In afwachting van goedkeuring
* In afwachting van tweede goedkeuring
* Gevalideerd, in afwachting van export
* Goedgekeurd in afwachting van export
* Afgewezen
* Afgerond
* Geëxporteerd
* In de wacht
* Werkstroom
* Fout
* In recensie

Na de setup verschijnt de extra exportoptie in de exportopties van het PO-matchingscherm. Ze gebruikt de opgegeven exportconfiguratie en wordt alleen aangeboden zolang het document zich in de gedefinieerde status bevindt.

