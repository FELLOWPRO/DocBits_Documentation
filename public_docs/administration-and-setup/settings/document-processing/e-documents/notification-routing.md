# Notificatierouting

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207-nl.png" alt="De pagina met de vijf meldingsroutes, het ingeklapte gedeelte Geavanceerd en de kaarten van de beschikbare agents"><figcaption><p>Meldingsroutes, het gedeelte Geavanceerd en de beschikbare agents.</p></figcaption></figure>

Wanneer een binnenkomende e-factuur de validatie niet doorstaat, kan DocBits de leverancier op het probleem wijzen. Met **Notificatierouting** bepaalt u welke notificatie-agent (een AI Workforce-agent die het bericht opstelt) welk soort bevinding afhandelt, zodat bijvoorbeeld problemen met bankgegevens en problemen met het btw-nummer elk een passend bericht krijgen.

Open de pagina via **Instellingen** → **Documentverwerking** → **E-documenten** → **Acties** (de paginatitel is **AI Workforce notificatieagenten**). De routering heeft alleen effect wanneer **Valideer binnenkomende e-facturen** is ingeschakeld en **Informeer de leverancier over de afwijzing** aan staat in de [instellingen van E-documenten](README.md).

DocBits kiest het langste overeenkomende voorvoegsel. Zo gaat `BR-DE-15` voor op `BR-DE-`. Zonder overeenkomst behandelt de standaardagent de melding. Drie IBAN-fouten voor dezelfde agent leveren per validatie één taak op. Een btw-fout voor een andere agent levert een aparte taak op.

Afwijzen schakelt de blokkering in. Bij doorgaan blijven fouten in het rapport staan. Alleen registreren zet fouten om in waarschuwingen, behalve wanneer de controle moest stoppen. In die modus blokkeert DocBits de factuur niet en krijgt de leverancier geen melding.

Bij handmatig afwijzen slaat DocBits de reden op zonder een e-mail te versturen. Controleer of de automatische validatie al een melding heeft verstuurd voordat u de leverancier benadert. [Volgende stap en een document afwijzen](validation-rules/validation-next-step-and-reject.md)

## Notificatieroutes

Kies wie elk type factuurprobleem afhandelt. Alles wat niet vermeld staat, gaat naar de standaardagent:

| Route | Codeprefix | Bevindingen die het dekt |
| ----- | ---------- | ------------------------ |
| **Bedrijfsregels EN 16931** | `BR-CO-` | Identificatie van de verkoper ([BR-CO-26](https://docs.peppol.eu/poacc/billing/3.0/rules/ubl-tc434/BR-CO-26/)) |
| **Duitse bedrijfsregels** | `BR-DE-` | Duitse bedrijfsregelbevindingen van XRechnung. |
| **IBAN / bankrekeningcontroles** | `VAL-IBAN-` | Bevindingen over betaalgegevens (IBAN-controlegetal, lengte, land). |
| **Btw** | `VAL-VAT-` | Ook beperkingen voor btw-categorieën vallen hieronder. |
| **Al het andere** | `*` | De standaardterugval voor alles dat hierboven niet overeenkomt. |

Kies voor elke route de afhandelende agent in de vervolgkeuzelijst.

* **Doel:** de vervolgkeuzelijst bepaalt welk bericht de leverancier bij dat type probleem ontvangt.
* **Wanneer wijzigen:** wanneer een groep bevindingen een specifieker bericht nodig heeft dan het generieke, bijvoorbeeld een verzoek om een gecorrigeerde bankrekening bij IBAN-bevindingen.
* **Opslaan:** een wijziging wordt direct opgeslagen zodra u een agent selecteert en er verschijnt een bevestigingsmelding. Er is geen aparte knop Opslaan.
* **Standaard:** elke route gebruikt de standaard leveranciersmelding. Kiest u **Standaard (standaardagent)**, dan wordt de route verwijderd en vallen de bevindingen terug op de standaardagent.
* **Risico:** wijst een route naar de verkeerde agent, dan ontvangen leveranciers een bericht dat niet bij het probleem past.

## Geavanceerd (aangepaste coderegels)

Het gedeelte **Geavanceerd (aangepaste coderegels)** is standaard ingeklapt. Gebruik het wanneer de bovenstaande routes te grof zijn, bijvoorbeeld om één enkele regel naar een specifieke agent te sturen.

1. Klap **Geavanceerd (aangepaste coderegels)** uit.
2. Klik op **Voeg een aangepaste route toe**.
3. Kies onder **Op welke bevindingen is dit van toepassing?** een regelfamilie of één enkele regel. Alleen als u een codeprefix nodig hebt dat niet in de lijst staat, schakelt u **Voer een aangepast voorvoegsel in (expert)** in en typt u het prefix.
4. Kies de agent in het veld **Tussenpersoon**.
5. Laat **Ingeschakeld** aan zodat de route effect heeft. Schakel het uit om de route te bewaren zonder haar te gebruiken.
6. Klik op **Opslaan**.

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207-nl.png" alt="Het dialoogvenster Route toevoegen met Op welke bevindingen is dit van toepassing, de schakelaar voor een aangepast voorvoegsel, Tussenpersoon en Ingeschakeld"><figcaption><p>Het dialoogvenster Route toevoegen, geopend vanuit Geavanceerd (aangepaste coderegels).</p></figcaption></figure>

Een aangepaste route geldt voor elke bevinding waarvan de code met de gekozen waarde begint. Komen meerdere routes overeen, dan wint het langste prefix; een route voor één regel gaat dus voor een route voor een regelfamilie. Een afsluitende `*` wordt genegeerd en het prefix `*` alleen komt met elke bevinding overeen. Zonder aangepaste routes toont het gedeelte "Geen aangepaste routes." Aangepaste routes kunt u weer uit de lijst verwijderen.

{% hint style="warning" %}
Controleer de toewijzing voordat u haar wijzigt: wijst een route naar de verkeerde agent, dan ontvangen leveranciers een bericht dat niet bij het probleem past.
{% endhint %}

## Beschikbare agents

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-nl.png" alt="Register van beschikbare agents"><figcaption><p>Alleen-lezen register van AI Workforce-agents</p></figcaption></figure>

Het gedeelte **Beschikbare makelaars** is een alleen-lezen register van de AI Workforce-agents die met uw implementatie worden geleverd. Elke kaart toont de beschrijving van de agent, de technische taaknaam en de prefixen van bevindingscodes die de agent standaard afhandelt:

| Agent | Doel | Standaardprefixen |
| ----- | ---- | ----------------- |
| **Standaard leveranciersmelding** | Generieke leveranciersmelding per e-mail met regelcode, veldnaam en een korte toelichting; de vangnetagent. | `*` |
| **Banking Bot - IBAN/BIC corrections** | Sjabloon voor bevindingen over betaalgegevens; vraagt de leverancier om een gecorrigeerde bankrekening voordat de factuur kan worden betaald. | `VAL-IBAN-` |
| **Tax Bot - VAT/tax-ID corrections** | Legt het landspecifieke formaat van het btw-nummer uit en vraagt de leverancier om een correctie. | `VAL-VAT-` |
| **Compliance Bot - KoSIT / B2G** | Op compliance gerichte e-mail voor afwijzingen door KoSIT XRechnung en EN 16931 Schematron; verwijst naar de specifieke regel. | `BR-DE-`, `BR-CO-` |
