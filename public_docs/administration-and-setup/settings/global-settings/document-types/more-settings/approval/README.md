# Goedkeuring en afwijzing

Gebruik goedkeuring wanneer een document moet worden gecontroleerd en vrijgegeven door een verantwoordelijke persoon voordat het wordt geëxporteerd, bijvoorbeeld een factuur die door een budgethouder moet worden afgetekend. Met goedkeuring aan wacht een gevalideerd document op een goedkeuringsbeslissing in plaats van direct naar de export te gaan. Een beoordelaar kan het goedkeuren, met een reden afwijzen of, met een tweede goedkeuringsfase, doorgeven aan een tweede onafhankelijke beoordelaar.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/nl.mp4" %}
Factuurgoedkeuringen configureren en testen
{% endembed %}

[Bekijk met ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/nl.html)

## Voordat u begint

* Bepaal welk documenttype goedkeuring nodig heeft. Alle goedkeuringsinstellingen gelden voor één documenttype tegelijk.
* Bepaal wie goedkeurt. Een schakelaar alleen wijst geen persoon aan: beoordelaars moeten in een groep zitten met de goedkeuringsmachtiging voor de fase waarin ze werken, en het document moet aan hen zijn toegewezen. Zie [Groepen, gebruikers en machtigingen](../../../groups-users-and-permissions/README.md).
* Bepaal of u een tweede, onafhankelijke beoordeling nodig hebt.

## Goedkeuring inschakelen

Open **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram op de kaart van het documenttype om **Meer instellingen** te openen en klap **Goedkeuring en afwijzing** uit. Wijzigingen worden opgeslagen zodra u een schakelaar omzet; laad de pagina opnieuw om te controleren wat is opgeslagen.

| Instelling | Wat het doet |
| --- | --- |
| **Goedkeuren vóór export** | Vereist een goedkeuringsbeslissing voordat het document naar de export gaat. |
| **Goedkeuren voor export V2** | Gebruikt het nieuwere goedkeuringsscherm. Met V2 aan toont het scherm **Ready for approval** een herbouwd goedkeuringsformulier dat velden voor de goedkeurder kan beperken. Laat V2 uit om het vorige goedkeuringsscherm te behouden. Zie [Documentstatus](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md) voor waar een document op goedkeuring wacht. |
| **Tweede goedkeuring** | Voegt een tweede goedkeuringsfase toe aan het geconfigureerde proces. |
| [**Goedkeuringsgeschiedenis**](approval-history.md) | Toont wie het document heeft goedgekeurd of afgewezen, wanneer en met welke notitie, in het goedkeuringsscherm en in de veldvalidatie. |
| [**Goedkeuringsstempel**](approval-stamp.md) | Plaatst een stempel met de naam van de goedkeurder en de datum op het document wanneer het wordt goedgekeurd. |

De formulieren die beoordelaars zien, ontwerpt u in dezelfde kaart; zie [De goedkeuringsformulieren ontwerpen](#de-goedkeuringsformulieren-ontwerpen) hieronder.

{% hint style="warning" %}
Het inschakelen van goedkeuring wijzigt de route van elk nieuw document van dit type. Documenten wachten op een beslissing totdat een bevoegde beoordelaar handelt, dus bevestig eerst beoordelaars en machtigingen. De goedkeuringsgeschiedenis alleen bewijst niet dat een document het ERP heeft bereikt.
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/admin-options-en-2322c0ba802b.png" alt="Opgeslagen goedkeuringsinstellingen in de kaart Goedkeuring en afwijzing van een documenttype"><figcaption><p>Goedkeuringsinstellingen van een documenttype.</p></figcaption></figure>

## Het proces controleren met testdocumenten

Laat voordat u het proces op echte documenten gebruikt een testdocument door elke fase lopen:

1. Geef de eerste en de tweede beoordelaar aparte groepen met de machtiging voor hun fase en wijs het document aan hen toe.
2. Controleer het document als eerste beoordelaar, voeg een notitie toe en keur het goed. Het document moet nog op de tweede goedkeuring wachten, en dit account mag de tweede fase niet kunnen uitvoeren.
3. Wijs het wachtende document toe aan de tweede beoordelaar, controleer het en keur het goed met een aparte notitie.
4. Open de goedkeuringsgeschiedenis en controleer beide beoordelaars, tijden en notities.
5. Wijs een apart testdocument af met een reden en controleer die beslissing na het opnieuw laden. Eerste goedkeuring, openstaande tweede goedkeuring en afwijzing zijn verschillende uitkomsten, en de factuurwaarden moeten na elke beslissing ongewijzigd blijven.

<figure><img src="../../../../../../.gitbook/assets/admin-second-en-2322c0ba802b.png" alt="Goedkeuringsgeschiedenis met twee verschillende beoordelaars en hun beoordelingsnotities"><figcaption><p>Twee verschillende beoordelaars en hun opgeslagen beoordelingsnotities.</p></figcaption></figure>

## De goedkeuringsformulieren ontwerpen

Elke goedkeuringsstap toont de beoordelaar een eigen formulier. Ontwerp het formulier voordat u de stap inschakelt, zodat de beoordelaar de juiste velden in de juiste volgorde ziet.

Met **Goedkeuren vóór export** aan toont het paneel naast elke goedkeuringsstap een link. Selecteer de link om de formulierbouwer voor dat formulier te openen:

| Link in het paneel | Naast | Formulier dat de beoordelaar ziet |
| --- | --- | --- |
| **DESIGN APPROVAL FORM** | **Goedkeuren vóór export** | Het standaardgoedkeuringsformulier voor een document dat op goedkeuring wacht. |
| **DESIGN APPROVAL FORM V2** | **Goedkeuren voor export V2** | Het goedkeuringsformulier voor het nieuwere goedkeuringsscherm. |
| **DESIGN SECOND APPROVAL FORM** | **Tweede goedkeuring** | Het formulier voor de tweede goedkeuringsstap. |
| **DESIGN IN REVIEW FORM** | eigen rij, getoond zolang **Goedkeuren vóór export** aan staat | Het formulier dat een beoordelaar gebruikt tijdens het controleren van een document in beoordeling. |
| **DESIGN REJECT FORM** | eigen rij | Het formulier dat een beoordelaar gebruikt om een document af te wijzen, zodat een reden kan worden vastgelegd. |

Een link verschijnt alleen wanneer de bijbehorende stap is ingeschakeld. De rij **Design In Review Form** wordt getoond zolang **Goedkeuren vóór export** aan staat; de rij **Design Reject Form** is altijd beschikbaar in het paneel. Het paneel in het voorbeeld hierboven heeft **Goedkeuren vóór export** aan, en toont dus al de link **DESIGN APPROVAL FORM** plus de rijen **Design In Review Form** en **Design Reject Form**:

<figure><img src="../../../../../../.gitbook/assets/approval-design-form-buttons-en-20261012.png" alt="Paneel Goedkeuring en afwijzing met de link DESIGN APPROVAL FORM en de rijen Design In Review Form en Design Reject Form"><figcaption><em>Afbeelding · Engels</em> — De goedkeuringsstappen en hun Design-links. Elke link opent de formulierbouwer voor die stap.</figcaption></figure>

Een link selecteren opent de **formulierbouwer** voor dat formulier. Het is dezelfde bouwer die voor documentlay-outs wordt gebruikt: de bovenbalk begint met de keuzelijst voor taal en herkomst (hier **DEFAULT**), gevolgd door een gekleurde badge die het formulier noemt dat u bewerkt — **Approval**, **Review** of **Reject**. Het linkerpaneel heeft drie tabbladen:

- **Settings** (tandwielpictogram) — bepaal het gedrag van het formulier: **Show Tab Index** en **Auto generate tab index** voor de tabvolgorde, **Disable Extraction** en de **Validation time spent counter**.
- **Elements** — klap **GROUPS**, **FIELDS** en **FORM ELEMENTS** uit en sleep wat u nodig hebt naar het canvas. **Fields** bevat de documentvelden; **Form Elements** bevat de besturingselementen die u op het formulier plaatst, zoals **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** en **Button**, samen met de goedkeurderselementen **Document Approver** en **Second Approver**.
- **Properties** — selecteer iets op het canvas om het label, de grootte, de kleur en andere instellingen te wijzigen.

De bovenbalk biedt ook **Use default template** om uw wijzigingen te verwerpen, **Edit JSON** om rechtstreeks aan de formulierdefinitie te werken en **Save**. Opslaan bewaart het formulier alleen voor die stap en dat documenttype, zodat het goedkeuringsformulier, het beoordelingsformulier en het afwijzingsformulier gescheiden blijven en geen ervan de documentlay-out wijzigt.

Zie [Navigeren in de Layout Builder](../../layout-manager/navigating-the-layout-manager.md) voor een rondleiding door de panelen en [Wijzigingen opslaan en toepassen](../../layout-manager/save-and-apply-changes.md) voor wat opslaan doet.

## Gerelateerde pagina's

- [Groepen, gebruikers en machtigingen](../../../groups-users-and-permissions/README.md)
- [Goedkeuringsgeschiedenis](approval-history.md)
- [Goedkeuringsstempel](approval-stamp.md)

**Wie geeft de tweede goedkeuring?** · [Goedkeuring en workflow](../../../../../../practice/50-cases.md#set-5)
