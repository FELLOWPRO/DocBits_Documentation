# Brancheprofielen

**Kunnen we de reparatie voor vrijdag toezeggen?** De machine staat stil. Volgens de kopie van de onderdelenlijst is de levertijd drie dagen. In het origineel staat achttien dagen. De inkoper moet weten waar het verschil vandaan komt voordat de monteur een afspraak maakt.

## Van één vraag naar een wekelijkse controle

1. **Verzamel de documenten.** [Maak een kennisbank](../set-up-a-knowledge-base.md) voor dit project. Geef de kennisbank een naam en kies onder **Advanced** voor **Op documenten gebaseerd**. Voeg beide onderdelenlijsten, de onderhoudsplannen en de servicerapporten toe. Wacht tot de verwerking klaar is.
2. **Vergelijk de versies.** Selecteer de kennisbank in de [chat](../chat-with-sources.md) en vraag “Welke levertijden noemen de twee lijsten voor onderdeel ET-2607-2048? Vermeld beide bronnen.” De zoekfunctie haalt relevante passages op en het model gebruikt die om de vraag te beantwoorden. Dat is het principe van **RAG**. Open beide bronnen en controleer het onderdeelnummer, de datum en de versie.
3. **Zoek de bijbehorende machine.** De **wiki** brengt informatie samen op pagina’s die naar elkaar verwijzen. De [kennisgraaf](../knowledge-graph.md) kan het onderdeel uit de lijst koppelen aan de machine in het onderhoudsplan. Schakel deze functie apart in en controleer het verband in de oorspronkelijke documenten.
4. **Herhaal de vergelijking.** Koppel een [eigen agent](../agents.md) aan de kennisbank en geef de opdracht “Vergelijk de levertijden per onderdeelnummer, vermeld de bronnen en geef aan welke gegevens ontbreken.” Kies de agent in de chat en voer de volgende keer alleen het nieuwe onderdeelnummer in.
5. **Plan de controle.** Wilt u wekelijks zien welke onderhoudscontracten aflopen? Voeg de contracten toe aan de kennisbank. Test de [automatisering](../automations.md) in de pauzestand met bekende einddatums. Controleer het resultaat in de geschiedenis voordat u het schema activeert.

[Probeer Company Brain met drie voorbeelddocumenten over de certificaten van een pomp](../README.md)

## Kies uw branche en bekijk de demonstratie

Een brancheprofiel geeft u een startpunt: drie kennisbanken en drie agents die passen bij typische taken in uw branche. Een beheerder schakelt het met één klik in onder **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Daarna uploadt u uw documenten en begint u met vragen stellen. Zie [Taken en waar u ze vindt](../tasks-and-where-to-find-them.md#een-brancheprofiel-inschakelen-beheerder).

{% hint style="info" %}
Alle voorbeelden op de branchepagina's gebruiken **verzonnen demogegevens**: 30 korte, schone fictieve documenten per branche. Bedrijven, documentnummers, bedragen en waarden zijn verzonnen. Elke pagina zegt ook wat wij niet hebben getest.
{% endhint %}

<figure><img src="../../../.gitbook/assets/cb-templates-nl.png" alt="Sectie Industriële sjablonen met negen profielkaarten met elk 3 agenten en 3 kennisbanken"><figcaption><p>De negen brancheprofielen onder Company Brain, Settings, Organisation.</p></figcaption></figure>

| Branche | Typische documenten | Nederlandstalige video |
| --- | --- | --- |
| [Bouw, gebouwen en energie](construction.md) | Bouwcontracten, meerwerkopdrachten, bouwdagboeken, energiecertificaten | [Welk boetebedrag geldt per werkdag?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-construction) |
| [Handel en groothandel](trade.md) | Leveringscontracten, artikelgegevens, klachten, leverancierscertificaten | [Hoe komt u bij tien dozen 390 stuks tekort?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-trade) |
| [Voeding en dranken](food.md) | Leverancierscertificaten, specificaties, CCP-registraties, goederenontvangsten | [Welke score geldt, 97,5% of 78,6%?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-food) |
| [Transport, douane en vliegtuigonderdelen](transport.md) | Vrachtbrieven, douaneaangiften, vrijgavecertificaten | [Wat staat er over de schade op de vrachtbrief?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-transport) |
| [Machine- en installatiebouw](mechanical-engineering.md) | Onderhoudsplannen, onderdelenlijsten, leveranciersovereenkomsten | [Komt het onderdeel over drie of achttien dagen?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-mechanical-engineering) |
| [Elektrotechniek en industriële goederen](electrical.md) | Keuringscertificaten, garantievoorwaarden, servicerapporten | [Waarom zijn er twee meetwaarden voor hetzelfde smeltnummer?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-electrical) |
| [Juridisch en contracten](legal-and-contracts.md) | Contracten en addenda, opzeggingen, contractmodellen, richtlijnen | [Wanneer blijft de einddatum leeg?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-legal-and-contracts) |
| [Chemie](chemicals.md) | Veiligheidsinformatiebladen, batchcertificaten, keuringsrapporten, specificaties | [Zit er in dezelfde batch 50% meer water?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-chemicals) |
| [Life Sciences](life-sciences.md) | Auditrapporten, kwaliteitsovereenkomsten, richtlijnfragmenten, leveranciersdocumenten | [Is het rapport nog geldig?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/4bba37d740c9ed77/index.html?v=company-brain-life-sciences) |

## Wat elk profiel gemeen heeft

* **Uit totdat u het inschakelt.** Alleen beheerders zien het tabblad **Organisation** met **Industry templates**. Een profiel uitschakelen verwijdert de agents; kennisbanken en documenten blijven, en opnieuw inschakelen maakt geen dubbelen aan.
* **Antwoorden met bewijs.** Elk antwoord noemt zijn document en het voorbeeld toont de passage. Ontbreekt informatie, dan luidt het antwoord "niet in de documenten".
* **Uw eigen documenten.** Profielen worden geleverd met lege kennisbanken. Er wordt niets voor u ingevuld.
* **Wekelijks overzicht.** Eén assistent per profiel kan samenstellen wat binnenkort verloopt. Het staat standaard uit en levert zijn resultaat in de geschiedenis van de assistent, niet per e-mail. Zie [Taken en waar u ze vindt](../tasks-and-where-to-find-them.md#wekelijks-overzicht-automations).

## Een pilot plannen

Om te zien hoe goed een profiel voor u werkt, laadt u 30 tot 50 eigen documenten voor één proces waarbij een ontbrekend of onjuist dossier geld, een termijn of een audit kost. Stel tien vragen waarvan u de antwoorden kent, en twee over informatie die niet bestaat. Vergelijk daarna hoe lang het duurt om een antwoord met bewijs te krijgen en hoeveel antwoorden u bevestigt nadat u de bron hebt geopend.
