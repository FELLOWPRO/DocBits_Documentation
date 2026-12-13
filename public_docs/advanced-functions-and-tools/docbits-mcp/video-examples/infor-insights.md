---
description: Verbind DocBits met Claude om vragen te stellen over uw gesynchroniseerde ERP-gegevens, orders te vergelijken met leveringen en facturen, en grafieken en rapporten te maken.
---

# Uw ERP-gegevens in Claude

Vraag Claude te vergelijken wat u hebt besteld, wat is aangekomen en wat is gefactureerd. Claude gebruikt de ERP-records die met DocBits zijn gesynchroniseerd, zodat u kunt doorvragen op een hoeveelheidsverschil, de brondocumenten kunt opvragen en het resultaat kunt omzetten in een grafiek.

## DocBits met Claude verbinden

1. Voeg DocBits MCP toe als aangepaste connector in Claude. [Quick Connect](../quick-connect.md) vermeldt het endpoint voor uw regio en omgeving. Bij een zakelijk Claude-account moet uw beheerder de connector mogelijk eerst toevoegen.
2. Meld u aan met uw DocBits-login en keur de toegang goed.
3. Start een nieuwe chat met de DocBits-connector ingeschakeld. Vraag Claude welke gegevens het kan lezen en stel daarna een vraag over een order die u kent.

Claude gebruikt de machtigingen van uw DocBits-account. De ERP-records waarover u vragen kunt stellen, zijn de records die in DocBits beschikbaar zijn.

## ERP-inzichten · London

Begin met een inkooporder en vraag Claude die te controleren aan de hand van de leveringsbonnen en facturen. U kunt in hetzelfde gesprek doorvragen op elk verschil en vragen welke documenten zijn gebruikt.

*Videotaal · Engels*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[Bekijk met Engelse ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> Vergelijk inkooporder [nummer] met de bijbehorende leveringsbonnen en facturen. Toon de hoeveelheden per regel in een grafiek en leg eventuele verschillen uit. Houd verschillende eenheden gescheiden en vermeld de documenten die u hebt vergeleken.

## Zoek naar terugkerende leveranciersproblemen

U kunt ook vragen naar een patroon over meerdere orders:

> Welke leveranciers hebben herhaaldelijk minder geleverd dan we hadden besteld? Vergelijk de orders met de leveringsgegevens en facturen. Toon de verschillen per leverancier en vermeld de records die ik moet controleren.

Als uw records overeengekomen leverdata en werkelijke ontvangstdata bevatten, probeer dan:

> Welke leveranciers hebben na de overeengekomen datum geleverd? Toon de te late leveringen in een grafiek. Vermeld de records waar datums ontbreken, zodat ik weet wat u niet kon verifiëren.

## Infor-inzichten en ochtendbriefings: uitleg

*Videotaal · Engels*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[Open de videospeler](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## Probeer deze vraag

> Naar welke Infor-exportproblemen moet ik eerst kijken? Groepeer de antwoorden die in DocBits zijn opgeslagen op reden en toon ze in een grafiek. Zeg me wat ik hierna moet doen en vermeld wanneer de gegevens zijn vastgelegd.

Controleer wanneer de gegevens voor het laatst zijn vastgelegd of gesynchroniseerd voordat u op het resultaat handelt.

## Maak van de briefing een routine

Zodra u een rapport hebt dat u bevalt, kunt u dezelfde vragen gebruiken voor een dagelijkse briefing:

> Bereid een briefing voor werkdagen voor om 08:00 in [tijdzone]. Neem hoeveelheidsverschillen op, te late leveringen die u kunt verifiëren en de facturen die ik eerst moet beoordelen. Voeg grafieken toe en vermeld de documenten achter elk probleem.

Gebruik [Claude's scheduled tasks](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) in een ondersteund Cowork- of Claude-account om dit in te stellen. Controleer het voorgestelde schema, de tijdzone en de DocBits-toegang voordat u het opslaat. 08:00 is de geplande starttijd; het voltooide rapport kan later aankomen.

## Verder in de documentatie

- [Prompts voor analyse en rapportage](../examples.md#analytics-and-reporting)
- [DocBits MCP verbinden](../setup-and-configuration.md)
- [Bekijk alle video-voorbeelden](README.md)
