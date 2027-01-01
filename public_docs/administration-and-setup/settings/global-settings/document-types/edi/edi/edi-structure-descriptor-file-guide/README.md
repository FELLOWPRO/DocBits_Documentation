# Gids voor het EDI Structure Descriptor-bestand

## 1. Overzicht

Het **Structure Descriptor**-bestand is een **JSON**-bestand dat bepaalt hoe terugkerende EDI-segmenten (bijvoorbeeld `N1`–`N4`) worden gegroepeerd tot gestructureerde uitvoer. Het is de eerste stap in de EDI-verwerking:

* **Nauwkeurig parsen** van samenhangende segmenten als afzonderlijke eenheden.
* **Consistente uitvoer** voor de [Transformation](../edi-transformation-file-guide.md) en stroomafwaartse systemen.

_Voor een volledig voorbeeld met segmendetails, zie_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Toegang en basisbewerking

#### **Het bestand openen**

1. Open bij de instellingen de lijst met documenttypen. Zoek de inkooporder (`PURCHASE_ORDER`) en open **E-Doc**.

    <figure><img src="../../../../../../../.gitbook/assets/edi-structure-list-20270101-nl.png" alt="EDI-instellingen voor een inkooporder met de JSON-kaart onder de drie verwerkingsstappen"><figcaption><p>De structuurbeschrijving staat linksonder, onder de transformatie.</p></figcaption></figure>

2. Klap eerst **Internationaal en overig** en daarna **EDI** open.
3. Open onder de drie verwerkingsstappen de JSON-kaart **Structuurbeschrijving**. In de editor is dit het vierde tabblad.

#### **Concepten beheren**

Open bovenaan de versielijst door in dit voorbeeld op **v1** te klikken. DocBits gebruikt de versie met de aanduiding **Actief**.

* Kies **Bewerken** om een concept te maken. De actieve versie blijft ongewijzigd.
* **Concepten verwijderen**: gebruik het 🗑️ prullenbakpictogram om ongebruikte, inactieve concepten te verwijderen.
* **Wijzigingen activeren**: klik op het ✅ vinkje-pictogram bij een concept om uw wijzigingen goed te keuren en te publiceren.
* **Opslaan** is uitgeschakeld zolang de JSON ongeldig is.
  * <mark style="color:red;">**Opmerking**</mark>: het activeren van een nieuwe versie **deactiveert automatisch** de vorige versie.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-detail-20270101-nl.png" alt="JSON-editor met de actieve versie v1 en de velden van de groep N1"><figcaption><p>In dit voorbeeld horen N1, N2, N3, N4 en PER bij dezelfde groep.</p></figcaption></figure>

## 3. Testen met een voorbeelddocument (geparseerde uitvoer)

Controleer voordat u wijzigingen activeert hoe DocBits de segmenten van de inkooporder groepeert.

#### Gebruik

1. Kies bij **Voorbeelddocument** de voorbeeldorder `Beispielbestellung EDI` (`edi_purchase_order.edi`). Wilt u uw eigen gegevens testen, upload dan een EDI-bestand van hetzelfde type en selecteer het hier.
2. Klik op **Alle stappen uitvoeren** en wacht tot de verwerking is voltooid.
3. Open **Stroom** en kies helemaal links **Bron-XML**.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-preview-20270101-nl.png" alt="Stroomdiagram met de geselecteerde bron-XML en daaronder de eerste regels van het verwerkte EDI-bestand"><figcaption><p>De bron-XML toont de groepen vóór de transformatie. De DocBits-XML toont het resultaat erna.</p></figcaption></figure>

Zoek in de bron-XML naar `N1`. Controleer bij meerdere adressen of de segmenten `N2`, `N3` en `N4` bij het juiste adres horen.

## 4. Videowalkthrough

Een videohandleiding voor dit bestandstype vindt u op de [pagina Video's.](../edi-videos.md)\
Gebruik deze om de installatie, het bewerken en het bekijken van de preview stap voor stap te volgen.

**Risico:** het activeren van een concept vervangt de actieve versie direct voor nieuwe EDI-documenten. Valideer wijzigingen in een concept met **Alle stappen uitvoeren** voordat u activeert.
