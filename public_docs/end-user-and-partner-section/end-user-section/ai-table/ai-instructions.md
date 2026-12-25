# AI-instructies

[AI Table](README.md) · [Structured Output voor tabellen](structured-output.md)

## Geef de AI instructies

Onder de tabel vertelt de kaart **Instructies voor de AI** de AI wat die anders moet doen. De kaart heeft twee invoervelden en vier knoppen die u voortdurend gebruikt.

<figure><img src="../../../.gitbook/assets/ai-table-instructions-nl.png" alt="Kaart Instructies voor de AI met prompt, extra kolommen en knoppen"><figcaption><p>De kaart Instructies voor de AI.</p></figcaption></figure>

* **Prompt voor de AI.** Schrijf één instructie per regel, in gewone taal. Typ **@** om een kolomnaam in te voegen, zodat de AI precies weet welke kolom u bedoelt.
* **Extra kolommen voor de AI.** Kies kolommen die de AI naast de gebruikelijke moet teruggeven.
* **Trainingsstatus.** De chip toont **Training toegepast** wanneer bij de laatste run een opgeslagen training is gebruikt, of **Geen training toegepast**.

<figure><img src="../../../.gitbook/assets/ai-table-prompt-mention-nl.png" alt="Met @ opent de lijst met tabelkolommen"><figcaption><p>Typ <strong>@</strong> in de prompt om een kolom te kiezen. Zodra er iets is gewijzigd, verschijnt <strong>Test wijziging</strong> naast <strong>Toepassen</strong>.</p></figcaption></figure>

{% hint style="warning" %}
Een gewijzigde prompt laat de AI de tabel opnieuw lezen en kan elke kolom veranderen, niet alleen de kolom die u in gedachten had. Controleer daarna de hele tabel.
{% endhint %}

### Voorstellen met Nexus

Weet u niet wat u moet schrijven? Klik op **Voorstellen met Nexus**. DocBits bekijkt de extractie van dit document en stelt instructies of extra kolommen voor. Er wordt niets toegepast totdat u op **Invoegen** klikt (voegt de regel toe aan uw prompt) of op **Kolom toevoegen**.

<figure><img src="../../../.gitbook/assets/ai-table-nexus-suggest-nl.png" alt="Een voorstel van Nexus met een knop Invoegen"><figcaption><p>Een voorstel van Nexus. <strong>Invoegen</strong> kopieert het naar de prompt.</p></figcaption></figure>

Als uw organisatie de AI-adviseur heeft uitgeschakeld, meldt DocBits dat in plaats van een voorstel te doen.

### Testen, toepassen, opslaan: wat elke knop doet

| Knop | Wat er gebeurt | Opgeslagen voor volgende documenten? |
| --- | --- | --- |
| **Test wijziging** | Voert uw wijziging uit en toont een vergelijking. **Er wordt niets geschreven**, niet naar het document en niet als regel. | Nee |
| **Toepassen** | Bouwt de tabel met uw wijzigingen opnieuw op en zet het resultaat in dit document in de editor. De AI leest de tabel alleen opnieuw als de prompt of de extra kolommen zijn gewijzigd; anders hergebruikt DocBits het opgeslagen AI-resultaat. Het resultaat wordt pas permanent wanneer u het document opslaat. | Nee |
| **Opslaan als training** (tooltip *Regels opslaan*) | Slaat de prompt, extra kolommen, kolomkoppeling, verborgen kolommen, bedragnotaties en **Extract From**-instellingen op voor deze leveranciersindeling. De volgende documenten met deze indeling worden op dezelfde manier gelezen. | Ja |
| **Verwijderen** (tooltip *Regels verwijderen*) | Verwijdert de opgeslagen tabelregels van deze leveranciersindeling, zonder extra bevestiging, en extraheert de tabel opnieuw zonder die regels. Ook klassieke tabeltraining die voor dezelfde indeling is opgeslagen, wordt verwijderd. Sla het document op om de nieuwe tabel te bewaren. | Verwijdert ze |
| **Exporteren** | Downloadt de tabel als CSV-bestand. | Nee |

{% hint style="info" %}
Koptekst-herkoppelingen, **Kolom verwijderen**, **Bedrag opmaak**, **Extract From** en **Tabelkolom herstellen** gedragen zich als **Toepassen**: ze bouwen de tabel direct opnieuw op voor dit document en worden met het document opgeslagen, niet als regel. Alleen **Opslaan als training** leert DocBits iets voor de volgende documenten.
{% endhint %}

Als het document al regels heeft die aan een inkooporder zijn gekoppeld, waarschuwen Toepassen en Opslaan dat **u PO-verbindingen kunt verliezen**. Kies **Klaar** om door te gaan en koppel daarna opnieuw.

<figure><img src="../../../.gitbook/assets/ai-table-test-change-nl.png" alt="Dialoogvenster Test wijziging met vier gewijzigde cellen in de kolom DESCRIPTION"><figcaption><p>Het dialoogvenster <strong>Test wijziging</strong> vergelijkt het nieuwe resultaat met de tabel die u nu ziet. Hier heeft een instructie de vier waarden in de kolom Beschrijving in hoofdletters gezet.</p></figcaption></figure>

Het dialoogvenster **Test wijziging** telt wat er zou veranderen: gewijzigde cellen, toegevoegde kolommen, ontbrekende kolommen en opnieuw toegewezen kolommen. Elke cel is gemarkeerd als **Toegevoegd**, **Gewijzigd**, **Vermist**, **Herplaatst** of **Onveranderd**. Onderaan toont het dialoogvenster het bewijs voor de run: *Effectieve tips*, *Geselecteerde training*, *Kolombeleid* en *Verzoekoverrides gebruikt*. Kies **Pas het resultaat toe op dit document.** om het over te nemen (sla daarna het document op) of **Weggooien** om het te verwerpen. Als u de prompt na het testen wijzigt, wordt het resultaat als verouderd gemarkeerd en moet u opnieuw testen.

Na **Opslaan als training** meldt DocBits dat de training bij de volgende verwerking wordt gebruikt; de huidige run heeft die nog niet gebruikt. Controleer bij het volgende document met deze lay-out of de chip **Training toegepast** toont.

### De AI-tabel stap voor stap opnieuw extraheren <a id="re-extract-the-ai-table-step-by-step"></a>

1. Open het document op het validatiescherm en kies het tabblad **AI-geëxtraheerde tabel**. U moet het document kunnen bewerken.
2. Wijzig onder de tabel **Prompt voor de AI** of **Extra kolommen voor de AI**. Zonder wijziging hier leest de AI de tabel niet opnieuw.
3. Kies **Test wijziging** om eerst te vergelijken en daarna **Pas het resultaat toe op dit document**. Of kies direct **Toepassen**.
4. Is het document aan een inkooporder gekoppeld, dan verschijnt een waarschuwing. **Klaar** gaat door en verwijdert de koppelingen; koppel de regels daarna opnieuw.
5. Controleer de hele tabel en sla het document op. Als u niet opslaat, gaat de nieuwe tabel verloren.
6. Moeten de volgende documenten met deze lay-out op dezelfde manier worden gelezen, kies dan **Opslaan als training**.

Andere manieren om de tabel opnieuw te extraheren, bijvoorbeeld na een wijziging van het AI-model: [De AI-tabel opnieuw extraheren](README.md#re-extract-the-ai-table).
