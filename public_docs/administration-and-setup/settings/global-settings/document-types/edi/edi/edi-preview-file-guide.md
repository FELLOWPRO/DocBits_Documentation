# Gids voor het EDI Preview-bestand

Het **PREVIEW**-bestand bepaalt hoe een gestructureerd EDI-document voor een persoon leesbaar wordt weergegeven. In DocBits is het een **XSLT**-configuratie, los van de JSON-mapping **EXTRACTION PATHS**. Gebruik deze gids als u formaten voor elektronische documenten voor uw organisatie onderhoudt.

## Het Preview-bestand vinden

1. Ga naar **Instellingen → Documentverwerking → Documenttypen** en open **E-Doc** bij het betreffende documenttype.
2. Klap het elektronische formaat uit, zoals **EDI**.
3. Selecteer de kaart **Voorbeeld** (type XSLT). Deze kaart is het stylesheetbestand; om het te testen gebruikt u **Voorbeelddocument** en **Alle stappen uitvoeren** op de detailpagina (zie hieronder).

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-nl.png" alt="Het EDI-formaat uitgeklapt in het E-Doc-beheer met de kaarten Transformatie, Extractiepaden en Voorbeeld, verbonden door pijlen, en de Structuurbeschrijving eronder, elk met Standaard en het type"><figcaption><p>De drie stappen van het EDI-formaat en de structuurbeschrijving.</p></figcaption></figure>

## De editor en de versies begrijpen

De kop van de detailpagina toont het formaat en een versie-dropdown. **Active** markeert de versie die momenteel in gebruik is. De editor bevat een XSLT-stylesheet. De HTML en CSS ervan bepalen lay-out en uiterlijk; XSLT voegt waarden uit het gestructureerde document in. **Format** rangschikt de bron om te lezen en activeert geen versie.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-preview-code-20261207-nl.png" alt="Stap Voorbeeld van het EDI-formaat op het tabblad Code met de versie-dropdown met v1 Actief, de knop Bewerking, een banner die aanbiedt de stap om te zetten naar een builder-sjabloon, de knop Formaat en het XSLT-stylesheet"><figcaption><p>Het PREVIEW-stylesheet en zijn versie.</p></figcaption></figure>

**Bewerking** (of het potlood in de versie-dropdown) maakt een **concept** om te bewerken. Activeer het concept na het controleren van uw wijzigingen met het vinkje in de dropdown. Een geactiveerde versie vervangt de eerder actieve versie. Verwijder alleen een ongewenst concept met het prullenbakpictogram. **Opslaan** is uitgeschakeld zolang het stylesheet geen goedgevormde XML is.

## Een preview testen

Selecteer een **Voorbeelddocument** en klik op **Alle stappen uitvoeren**. Controleer in het weergegeven document of labels, waarden en tabelrijen leesbaar zijn.

Voor de koppeling van velden aan XML gebruikt u de [gids voor Extraction Paths](edi-extraction-paths-file-guide.md). Voor de stap waarin de bron wordt omgezet, zie de [gids voor Transformation](edi-transformation-file-guide.md). De [EDI-videogids](edi-videos.md) biedt een walkthrough.
