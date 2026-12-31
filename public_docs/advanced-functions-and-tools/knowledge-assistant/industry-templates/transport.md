# Company Brain voor Transport, douane en vliegtuigonderdelen

De vervoerder vraagt wanneer iemand de schade heeft opgemerkt. Vraag naar de opmerking op zending CMR-2602-1062. Open de vrachtbrief en zoek op “pallet tipped”. De vermelding legt de schade vast. De aansprakelijkheid staat nog open.

[Van chat naar een wekelijkse checklist met RAG, wiki, graph en een eigen agent – video en drie oefenbestanden](../README.md)

## Twee woorden over een vrachtbrief

**Wat bewijst de aantekening op de vrachtbrief?**

In de video staat ‘Pallet gekanteld’. Controleer de oorspronkelijke tekst op de vrachtbrief voordat u de vervoerder antwoordt. Uit de aantekening alleen blijkt niet wie verantwoordelijk is.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/2c7c54ccbb8c/nl.mp4" %}

[Bekijken met Nederlandse ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/0f55dedddf61bf6c/index.html?v=company-brain-transport) · [De video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/2c7c54ccbb8c/nl.mp4)

[Een kennisbank aanmaken](../set-up-a-knowledge-base.md) · [Een agent instellen](../agents.md) · [Alle negen branchevideo's](README.md)

## Meer voorbeelden uit de demodocumenten

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Demo met verzonnen gegevens · Engels · 1:32 min · Full HD_

[Video met ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
De voorbeelden op deze pagina gebruiken **verzonnen demogegevens**: 30 fictieve documenten voor deze branche. Bedrijfsnamen, documentnummers en waarden zijn verzonnen.
{% endhint %}

## Wat het profiel biedt

Een beheerder schakelt het profiel voor deze branche in onder **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Zie [Taken en waar u ze vindt](../tasks-and-where-to-find-them.md#een-brancheprofiel-inschakelen-beheerder). De kaart toont dan "On · 3 agents · 3 knowledge bases".

**Kennisbanken** (u uploadt er uw documenten in):

* Freight contracts and damage claims (Duits: Frachtverträge und Schadensfälle)
* Customs and dangerous goods (Duits: Zoll und Gefahrgut)
* Aviation: parts and releases (Duits: Luftfahrt: Teile und Freigaben)

**Agents** (u kiest er een in Chat):

* Freight damage assistant CMR (Duits: Frachtschaden-Assistent CMR)
* Evidence watch (Duits: Nachweis-Wächter)
* Parts provenance checker (Duits: Teile-Herkunftsprüfer)

De namen en beschrijvingen horen bij het profiel. Ze worden aangemaakt in de taal van de persoon die het profiel inschakelt; de Duitse naam staat hier tussen haakjes. Dezelfde namen verschijnen onder **Knowledge Base** en in de agentkeuze in Chat.

## Voorbeeldvragen uit de demoset

| Vraag | Antwoord |
| --- | --- |
| Welk kenteken en welke schadeopmerking zijn voor zending CMR-2602-1062 vastgelegd? | Kenteken XX-NR 4471, schadeopmerking "pallet tipped", met de vrachtbrief als bron. |
| Zijn er tegenstrijdige uitspraken over de brutomassa van douaneaangifte ZA-2609-9833? | Ja: 17.478 kg in het origineel en 8.194 kg in de kopie. De assistent noemt beide bestanden en zegt dat ze elkaar tegenspreken. |
| Is vrijgavecertificaat PN-2607-5726 vandaag (23 november 2026) nog geldig? | Het document zegt geldig tot 8 juni 2025. De assistent noemt de datum, wijst op de tegenstrijdigheid met de status en laat de beslissing aan u. |

U kunt in het Duits, Engels of Frans vragen. In onze tests volgde het antwoord de taal van de vraag, ongeacht de taal van het document.

## Wat bij u blijft

* **Controle:** elk antwoord noemt zijn bron. Open die en lees de passage voordat u handelt. Staat iets niet in uw documenten, dan zegt de assistent "niet in de documenten".
* **Beheer:** het profiel staat uit totdat uw beheerder het inschakelt. Uitschakelen verwijdert de assistenten; uw documenten blijven.
* **Scheiding:** documenten en antwoorden zijn per organisatie gescheiden.
* **Beslissing:** de assistent zoekt op en vergelijkt. Goedkeuren, betalen en beoordelen blijven bij uw specialisten. Hij geeft geen juridisch advies.

## Niet getest met de demoset

Het opstellen van een schadeclaimbrief en de vergelijking van order, pakbon en vrijgavecertificaat voor onderdelen zijn niet getest met de demoset. De assistent geeft geen juridisch advies, aanvaardt geen aansprakelijkheid en geeft geen onderdeel vrij.

Hoe goed de assistent met uw documenten werkt, zoals lange contracten, handschrift, stempels of slechte kopieën, kan alleen een pilot met uw eigen documenten laten zien. Zie [Wat het wel en niet kan](../what-it-can-and-cannot-do.md).
