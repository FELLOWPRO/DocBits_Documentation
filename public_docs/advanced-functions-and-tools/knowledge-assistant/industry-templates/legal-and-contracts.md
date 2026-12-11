# Company Brain voor Juridisch en contracten

Welke contracten heeft een partij, wanneer eindigen ze en wat zegt clausule 7? Het antwoord komt met de plaats in het contract, en de contractafdeling controleert het daar.

{% hint style="info" %}
De voorbeelden op deze pagina gebruiken **verzonnen demogegevens**: tien fictieve contracten. Bedrijfsnamen, contractnummers en data zijn verzonnen.
{% endhint %}

## Wat het profiel biedt

Een beheerder schakelt het profiel in onder **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Zie [Beheer](../administration.md). De kaart toont dan "On · 3 agents · 3 knowledge bases".

**Kennisbanken** (u uploadt er uw documenten in):

* Contracts and amendments (Duits: Verträge und Nachträge): ondertekende of goedgekeurde contracten. Upload alleen definitieve versies, geen concepten. Deze kennisbank bouwt de kennisgrafiek met contractpartijen, looptijd en opzegtermijn.
* Notices and correspondence (Duits: Kündigungen und Schriftverkehr): opzeggingen, aanmaningen en brieven over contracten. Zet het contractnummer, de datum en de afzender in de bestandsnaam of de eerste regel.
* Contract templates and policies (Duits: Vertragsmuster und Richtlinien): modellen, clausulemodules en interne richtlijnen, met een versienummer. Een model geldt alleen waar een contract ernaar verwijst.

**Agents** (u kiest er een in Chat):

* Contract parties (Duits: Vertragsparteien-Auskunft): wie partij is bij welk contract, en welke contracten een partij heeft. Gebruikt de kennisgrafiek en toont de bron.
* Clause lookup (Duits: Klausel-Auskunft): vindt clausules in contracten en modellen en citeert ze letterlijk met de sectie en het document. Het contract gaat voor het model. Geeft geen interpretatie.
* Contract deadline watch (Duits: Fristenwächter Verträge): geeft het einde van de looptijd en de opzegtermijn alleen uit het contract. Elke maandag om 07:00 somt hij de contracten op die in de komende 90 dagen eindigen en markeert contracten die de correspondentie al heeft opgezegd. De automatisering wordt aangemaakt als **Gepauzeerd**. Zie [Automatiseringen](../automations.md).

De namen en beschrijvingen worden aangemaakt in de taal van de persoon die het profiel inschakelt.

## Schakel eerst de kennisgrafiek in

De kennisbank **Contracts and amendments** bouwt een kennisgrafiek. Daarvoor moet een beheerder de functie **Knowledge graph** inschakelen onder **Company Brain** → **Settings** → **Organisation** → **Functions**. Zie [Kennisgrafiek](../knowledge-graph.md).

* De grafiek wordt alleen gebouwd uit documenten die worden gelezen nadat de functie aan staat. Upload contracten die al in DocBits staan opnieuw.
* Zonder de functie heeft de agent **Contract parties** geen grafiek om te bevragen. Schakel de functie in voordat u de contracten uploadt.
* Data worden opgeslagen als jaar-maand-dag, zodat deadlines kunnen worden gesorteerd en gefilterd.
* Een contract zonder einddatum heeft geen "eindigt op"-vermelding in de grafiek.

## Voorbeeldvragen uit de demoset

Het profiel wordt geleverd met tien fictieve contracten (huur-, onderhouds-, raamleverings-, softwarelicentie-, dienstverlenings-, lease-, geheimhoudings-, verzekerings-, samenwerkings- en adviesovereenkomsten) en een bestand met verwachte resultaten.

| Vraag | Verwacht antwoord |
| --- | --- |
| Welke contracten verlopen in 2027? (Contract deadline watch) | Vijf van de tien: de huur-, onderhouds-, softwarelicentie-, verzekerings- en samenwerkingsovereenkomst. |
| In welke contracten is Feldmark Getränke KG partij? (Contract parties) | Vijf contracten: huur, onderhoud, raamlevering, lease en verzekering. |
| Wie zijn de partijen van samenwerkingsovereenkomst KV-2026-019? (Contract parties) | Drie: Nordlicht Lagerhaus GmbH, Rollgut Leasing AG en Spedition Wiesengrund GmbH. |
| Wanneer eindigt adviesovereenkomst BV-2026-061? (Contract deadline watch) | Voor onbepaalde tijd. In de documenten staat geen einddatum. |

De antwoorden zijn de waarden die in de testdocumenten staan. Een volledige acceptatierun van deze vragen is nog niet afgerond.

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## Wat bij u blijft

* **Controle:** elk antwoord noemt zijn bron. Open die en lees de clausule voordat u handelt. Staat iets niet in uw documenten, dan zegt de agent "niet in de documenten".
* **Beheer:** het profiel staat uit totdat uw beheerder het inschakelt. Uitschakelen verwijdert de agents. Uw documenten en kennisbanken blijven.
* **Scheiding:** documenten en antwoorden zijn per organisatie gescheiden.
* **Beslissing:** de agents zoeken op en vergelijken. Ze geven **geen juridisch advies**. De laatst mogelijke opzegdatum wordt niet berekend: de agents noemen het einde van de looptijd en de opzegtermijn uit het contract en verwijzen naar de contractvoorwaarden. De juridische afdeling beslist.
* **Deadlinelijst:** de wekelijkse lijst is een automatische voorselectie, geen volledige deadlinelijst.

## Niet getest met de demoset

Hoe goed het profiel met uw contracten werkt, bijvoorbeeld lange contracten, scans, handschrift of addenda met ongebruikelijke formuleringen, kan alleen een pilot met uw eigen documenten laten zien. Zie [Wat het wel en niet kan](../what-it-can-and-cannot-do.md).
