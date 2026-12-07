# ZUGFeRD-configuratie

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits E-factuur-tutorial: proces XRechnung / ZUGFeRD (Factur-X), gegevens valideren en workflows automatiseren
{% endembed %}

ZUGFeRD-facturen werken direct: de standaardconfiguratie is altijd actief. Wijzig haar alleen als de bestanden van uw leveranciers waarden bevatten op plaatsen die de standaard niet leest, of als u een extra veld in het validatiescherm nodig hebt. Deze pagina legt uit waar u de drie configuratiestappen van een ZUGFeRD-formaat wijzigt en hoe u een wijziging veilig live zet. Voor de lijst met velden die DocBits standaard leest, zie het [ZUGFeRD-overzicht](README.md).

## Ondersteunde versies

DocBits ondersteunt de ZUGFeRD-versies 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 en 2.5 (CII en UBL), elk met eigen E-Doc-vermeldingen. Zie de [versietabel](README.md#ondersteunde-zugferd-versies) en de [gids voor Duitsland](../supported-electronic-documents/germany.md) voor details.

## De configuratie openen

1. Ga naar **Instellingen → Documentverwerking → Documenttypen → Invoice**.
2. Klik op **E-Doc**. De lijst toont alle beschikbare elektronische documentformaten, gegroepeerd per land.
3. Open de ZUGFeRD-versie die u wilt wijzigen. Elke versie heeft de drie stappen **Transformation**, **Preview** en **Extraction Paths**.

## Welke stap wijzigt u?

| Stap | Wat het doet | Wijzig het wanneer |
| --- | --- | --- |
| **Transformation** | Leest de XML in de PDF en slaat de waarden op in een nieuwe, eenvoudigere XML-structuur. | Een waarde staat op een plaats die de standaard niet leest, of u wilt een waarde afleiden. |
| **Preview** | Maakt een leesbare weergave van het document. | Alleen voor **Factur-X**. ZUGFeRD-documenten gebruiken de oorspronkelijke PDF als voorvertoning. |
| **Extraction Paths** | Vult de DocBits-velden in het validatiescherm, bijvoorbeeld de factuurtabel. | U wilt een andere XML-waarde in een bestaand DocBits-veld, of een nieuw veld laten vullen. |

## Een stap veilig wijzigen

Alle drie de stappen volgen hetzelfde patroon. Een concept heeft geen invloed op live documenten totdat u het activeert.

1. Open de stap (**Transformation**, **Preview** of **Extraction Paths**).
2. Maak met het **potloodpictogram** een nieuw concept en selecteer het concept.
3. Maak een nieuw veld of wijzig een bestaand veld (zie de stapspecifieke opmerkingen hieronder).
4. Klik op **Save**. Opslaan bewaart alleen een concept.
5. Test het concept met het testpaneel **Preview** en een representatief geüpload document.
6. Activeer het concept met het **vinkje**.

{% hint style="warning" %}
Na activering wordt de nieuwe versie gebruikt voor alle toekomstige ZUGFeRD-documenten van dit formaat in uw organisatie. Test eerst met een representatieve factuur en een creditnota.
{% endhint %}

### Transformation

In de transformatie definieert u het pad waarmee een waarde in het XML-bestand wordt gevonden en slaat u die op in een nieuwe structuur, waardoor de gegevens later gemakkelijker toegankelijk zijn.

Als u hier waarden toevoegt of hernoemt, moet u in de **Preview** en in de **Extraction Paths** de **nieuw aangemaakte XML-paden** gebruiken, niet de oorspronkelijke.

### Preview

De voorvertoning wordt alleen voor **Factur-X** gebruikt en niet voor ZUGFeRD; ZUGFeRD gebruikt de oorspronkelijke PDF. Voor Factur-X maakt ze een leesbare versie van het document die u met HTML kunt aanpassen. Als u de Transformation hebt gewijzigd, verwijs dan in de voorvertoningslay-out naar de nieuwe XML-paden.

### Extraction Paths

De extractiepaden vullen het validatiescherm, zoals de factuurtabel of de velden die in de factuurlay-out zijn geconfigureerd.

* De linkerkant is de **DocBits-veld-ID**. U vindt de ID's onder **Instellingen → Documentverwerking → Documenttypen → Invoice → Fields**.
* De rechterkant is het **pad naar de waarde** die in de Transformation is aangemaakt.

## Effectieve regels en activering

Organisatiespecifieke regels gaan voor op de standaardwaarden voor het herkende eDoc-formaat. Controleer de actieve Transformation en controleer welk knooppunt `invoice_type` levert in de getransformeerde XML; het pad hangt van het formaat af. Een weergegeven voorvertoning bewijst het opgeslagen documenttype niet. Zie de [gids voor het oplossen van classificatieproblemen](../credit-note-recognized-as-invoice.md) voor de codes 381/261, latere scripts en waarborgen bij herverwerking.
