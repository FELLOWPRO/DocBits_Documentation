# Gids voor het EDI Structure Descriptor-bestand

## 1. Overzicht

Het **Structure Descriptor**-bestand is een **JSON**-bestand dat bepaalt hoe terugkerende EDI-segmenten (bijvoorbeeld `N1`–`N4`) worden gegroepeerd tot gestructureerde uitvoer. Het is de eerste stap in de EDI-verwerking:

* **Nauwkeurig parsen** van samenhangende segmenten als afzonderlijke eenheden.
* **Consistente uitvoer** voor de [Transformation](../edi-transformation-file-guide.md) en stroomafwaartse systemen.

_Voor een volledig voorbeeld met segmendetails, zie_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Toegang en basisbewerking

#### **Het bestand openen**

1. Ga naar **Instellingen → Documentverwerking → Documenttypen** en open **E-Doc** voor het documenttype dat u wilt configureren (bijvoorbeeld _Purchase Order_). Beheerders onderhouden deze bestanden normaal gesproken.

    <figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Oudere weergave van de E-Doc-pagina met het uitgeklapte EDI-formaat en de rij STRUCTURE DESCRIPTOR JSON boven TRANSFORMATION, PREVIEW en EXTRACTION PATHS"><figcaption>Open E-Doc voor uw documenttype; het EDI-formaat toont zijn configuratiebestanden (Engelstalige interface).</figcaption></figure>

2. Klap het formaat **EDI** uit. De stappen worden getoond als pijplijnkaarten en de Structure Descriptor staat bij de overige attributen van het formaat.
3. Selecteer de **Structure Descriptor** (type JSON) om hem te openen.

#### **Concepten beheren**

De dropdown **Version** in de kop toont de versies van het bestand. De versie die als **Active** is gemarkeerd, is de versie die DocBits gebruikt.

* **Een concept aanmaken**: klik op **Bewerken** (of het ✏️ potlood in de dropdown) om te beginnen met bewerken. Het actieve bestand zelf kan niet rechtstreeks worden bewerkt.
* **Concepten verwijderen**: gebruik het 🗑️ prullenbakpictogram om ongebruikte, inactieve concepten te verwijderen.
* **Wijzigingen activeren**: klik op het ✅ vinkje-pictogram bij een concept om uw wijzigingen goed te keuren en te publiceren.
* **Opslaan** is uitgeschakeld zolang de JSON ongeldig is.
  * <mark style="color:red;">**Note**</mark>: het activeren van een nieuwe versie **deactiveert automatisch** de vorige versie.

<figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Oudere weergave van de JSON-editor van de Structure Descriptor met links de versielijst waarin versie 1 als Active staat en een potloodpictogram om een concept aan te maken"><figcaption>Het Structure Descriptor-bestand met zijn versielijst; met het potlood maakt u een concept dat u kunt bewerken (Engelstalige interface).</figcaption></figure>

## 3. Testen met een voorbeelddocument (geparseerde uitvoer)

Met de kiezer **Voorbeelddocument** en **Alle stappen uitvoeren** test u hoe een geüpload EDI-bestand wordt geparseerd met de Structure Descriptor die op dat moment wordt getoond, nog voordat u een wijziging activeert.

#### Gebruik

* Upload een EDI-bestand via de gebruikelijke uploadprocedure.
* Open het bestand **Structure Descriptor** zoals hierboven beschreven.
* Kies onder **Voorbeelddocument** het geüploade bestand uit de lijst met de nieuwste documenten, of plak het document-ID of de URL ervan.

    <div align="left"><figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Oudere weergave van de Structure Descriptor-pagina met het geopende testpaneel, met het invoerveld Document Id en de knop Test" width="560"><figcaption>Het testpaneel in de oudere weergave; tegenwoordig kiest u een Voorbeelddocument en klikt u op Alle stappen uitvoeren (Engelstalige interface).</figcaption></figure></div>

* Klik op **Alle stappen uitvoeren**.
* De resulterende **gestructureerde uitvoer** wordt naast de editor weergegeven.

Dit is vooral handig om mappings te debuggen en structuurgroeperingen in realtime te valideren. U hebt een representatief EDI-document van uw eigen formaat nodig; het getoonde resultaat is afhankelijk van het geüploade bestand.

## 4. Videowalkthrough

Een videohandleiding voor dit bestandstype vindt u op de [pagina Video's.](../edi-videos.md)\
Gebruik deze om de installatie, het bewerken en het bekijken van de preview stap voor stap te volgen.

**Risico:** het activeren van een concept vervangt de actieve versie direct voor nieuwe EDI-documenten. Valideer wijzigingen in een concept met **Alle stappen uitvoeren** voordat u activeert.
