# Wat wilt u doen in DocBits?

[Een factuur in 5 minuten controleren](invoice-check.md) · [20 zoekvoorbeelden](search-examples.md) · [Hulp per probleem](diagnosis.md) · [Inrichting en acceptatie](implementation.md)

[Uw eerste factuur in 15 minuten](first-invoice.md) · [50 praktijkvoorbeelden per taak](50-cases.md) · [Voorbeelden](../advanced-functions-and-tools/docbits-mcp/examples.md)

## Wat gaat er mis?

**Factuur ontbreekt** · Controleer filters en de laatste geslaagde import voordat u opnieuw uploadt. [Importeren](../administration-and-setup/settings/document-processing/import/README.md)

**Rood veld** · Vergelijk de OCR-tekst met het origineel en zoek de regel die het veld markeerde. [Regeluitvoeringslogboeken](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**Afwijkende inkooporder** · Controleer nummer, leverancier en eenheid. Van 118 EUR blijft na koppeling van 50 EUR nog 68 EUR open. [Inkooporder Matching Scherm](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**Goedkeuring in afwachting** · Bekijk de huidige stap in de goedkeuringshistorie. Controleer de vervanging apart als deze beschikbaar is. [Goedkeuringsgeschiedenis](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Export onzeker** · Vergelijk doel, tijdstip en extern document-ID voordat u de export herhaalt. [Checklist voor LN- en CSD-integraties](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Toegang en wijzigingen

Uw functie geeft geen rechten. U hebt toegang tot de instellingen nodig en de assistent moet zijn ingeschakeld. In een document licht de validatieassistent blokkerende velden toe. MCP gebruikt de rechten van het gekoppelde account.

[Toegangscontrole](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Instellingenassistent](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Klant · Een factuur zoeken en controleren <a href="#role-1" id="role-1"></a>

Controleer eerst de organisatie en de factuurstatus. Open het document en vergelijk het gemarkeerde deel met het origineel. Hebt u geen toegang tot de instellingen, geef dan het document-ID en het tijdstip door aan de beheerder.

[Uw eerste factuur in 15 minuten](first-invoice.md) · [Globale Snelzoek](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Validatiescherm](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Inkooporder Matching Scherm](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[Klant · facturen ontbreken](50-cases.md#chat-1)

## Junior consultant · Een documenttype instellen <a href="#role-2" id="role-2"></a>

Controleer voor een creditnota het actieve documenttype, de veldgroep en de stamgegevens. Test het verplichte veld met en zonder inkooporder en met een leeg factuurnummer. Laat het concept inactief tot de acceptatie.

[Activation](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Velden Toevoegen en Bewerken](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Mastergegevensinstellingen](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Aangepaste validatieregels](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Importeren](../administration-and-setup/settings/document-processing/import/README.md)

[Junior consultant · creditnota’s instellen](50-cases.md#chat-2)

## Senior consultant · De oorzaak van een fout vinden <a href="#role-3" id="role-3"></a>

Zoek de eerste afwijkende stap aan de hand van document-ID, tijdstip en regelversie. Vergelijk met een correct verwerkt document van dezelfde leverancier. Controleer eenheid, aantal en prijs afzonderlijk.

[Regeluitvoeringslogboeken](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [Welk extractiepad is gebruikt?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [Diagnosehandleiding voor M3-API-export](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [Checklist voor LN- en CSD-integraties](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Senior consultant · een regel controleren](50-cases.md#chat-3)

## Organisatiebeheerder · Toegang en beheer controleren <a href="#role-4" id="role-4"></a>

Controleer dagelijks openstaande imports en exports. Groepeer fouten wekelijks per bron en regel. Controleer maandelijks groepsrechten en vervanging. Noteer bij elke wijziging de organisatie, de oude waarde en het verwachte effect.

[Instellingenassistent: wat de chat kan doen](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Toegangscontrole](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Goedkeuringen delegeren](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Logboek en geschiedenis](../administration-and-setup/setup/testing/testing-module/logs.md)

[Organisatiebeheerder · QR-code-extractie wijzigen](50-cases.md#chat-5)

Vraag wat er verandert als u de extractie van QR-codes uitschakelt. De technische naam op de afbeelding is optioneel. De koppeling opent de instelling. **Toepassen** opent het voorbeeld.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-nl.png" alt="Voorbeeld van de QR-code-extractie voor de hele organisatie" width="375"><figcaption><p>Voorbeeld van de QR-code-extractie voor de hele organisatie</p></figcaption></figure>

Controleer de organisatie en de wijziging van **aan naar uit**. Als u annuleert, zoals in dit voorbeeld, blijft de waarde gelijk. Bevestig pas nadat u de wijziging hebt gecontroleerd en goedgekeurd. Lees de waarde opnieuw. Controleer hoeveel tijd u hebt om de wijziging ongedaan te maken als deze optie beschikbaar is.

## Partner · De klantacceptatie voorbereiden <a href="#role-5" id="role-5"></a>

Controleer omgeving, organisatie en ingeschakelde modules. Gebruik fictieve documenten. Leg het verwachte en het werkelijke resultaat, de versie en de verantwoordelijke vast. Controleer groepen en verwijzingen per organisatie.

[Factuurautomatiseringstest met DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Sjablonen](../administration-and-setup/setup/testing/testing-module/templates.md) · [Invoer](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Logboek en geschiedenis](../administration-and-setup/setup/testing/testing-module/logs.md)

## Drie goedkeuringsscenario’s om te testen

Test precies op de grens en met het kleinste bedrag erboven. [Advanced-praktijkvoorbeeld: factuurrouting](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

Test bij beschikbare vervanging vóór, tijdens en na de afwezigheid. [Goedkeuringen delegeren](../end-user-and-partner-section/end-user-section/approval-delegation.md)

Controleer bij twee niveaus de ontvangers per kostenplaats en hun volgorde. Ontbreekt een toewijzing, leg de escalatie dan vast en stop de export. [Factuurgoedkeuringen configureren en testen](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Goedkeuring in twee stappen met beslissingstabellen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/36815467f9d6d7ef/index.html?v=short-workflow-two-step)

Niets gevonden? Vermeld de zoekterm, pagina, taal en het verwachte resultaat in een supportticket. Verwijder klantgegevens en inloggegevens uit schermafbeeldingen. [Maak een ticket aan](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
