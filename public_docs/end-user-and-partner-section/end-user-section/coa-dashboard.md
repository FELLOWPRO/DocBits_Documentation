# Analysecertificaten op het COA-dashboard

Wil je de meetwaarden van een bepaald analysecertificaat (COA) controleren? Het COA-dashboard toont de certificaten van je organisatie die je mag bekijken. Met de document-ID vind je direct het juiste certificaat.

## Toegang controleren

Je organisatie moet `COA_DASHBOARD` hebben ingeschakeld. Ontbreekt het menuonderdeel of zie je een melding in plaats van de lijst? Vraag je beheerder de instelling en je toegangsrechten te controleren. Neem zo nodig contact op met de [technische ondersteuning](technical-support-in-docbits/README.md).

<figure><img src="../../.gitbook/assets/diagnostic-coa-nl-20261231.png" alt="Melding over ontbrekende toegang tot het COA-dashboard"><figcaption><p>Als je geen toegang hebt, ga je met de knop links terug naar het algemene dashboard.</p></figcaption></figure>

## Een certificaat zoeken

1. Vul de document-ID in. De lijst verandert terwijl je typt. Elke nieuwe zoekopdracht begint op de eerste pagina.
2. Selecteer het pictogram met schuifregelaars naast het zoekveld om op status te filteren. Wis de filters in hetzelfde menu of selecteer het totale aantal boven de lijst om alle certificaten weer te zien.
3. Met de vernieuwknop naast de kolominstellingen laad je de lijst opnieuw met dezelfde filters. Onder de tabel kun je van pagina wisselen en kiezen voor 10, 20, 25 of 50 documenten per pagina.

## De kolommen lezen

De onderstaande tabel bevat **fictieve gegevens**. Aan de veldnamen herken je de bijbehorende kolommen.

| Veld | Betekenis | Voorbeeld |
| --- | --- | --- |
| `Document_id` | Unieke ID van het certificaat | COA-001 |
| `Status` | Verwerkingsstatus op een gekleurd label | In beoordeling |
| `Filename` | Naam van het geüploade bestand | Monster-001.pdf |
| `Created_on` | Datum en tijd van aanmaak | 12-10-2026 om 09:30 |
| `Sub_org_name` | Suborganisatie waar het certificaat bij hoort | Laboratorium Noord |

Gebruik de pijlen in de kolomkoppen om de lijst te sorteren. Versleep de kolommen om de volgorde te wijzigen. DocBits bewaart de indeling voor je account. Met het kolompictogram naast het zoekveld kun je [kolommen tonen of verbergen](dashboard/change-document-columns.md).

## Een certificaat controleren

Selecteer de rij van het certificaat. Op het [validatiescherm](validation-screen/README.md) op `/certificate-of-analysis/:id` kun je de uitgelezen waarden controleren, barcodes aan velden koppelen en het document opslaan of exporteren.

Lees ook het [overzicht van het dashboard](dashboard/README.md) en de uitleg over [documenten filteren](dashboard/filtering-documents.md).
