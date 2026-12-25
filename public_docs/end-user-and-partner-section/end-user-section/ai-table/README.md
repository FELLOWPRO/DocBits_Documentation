# AI Table

Met AI Table controleert u geëxtraheerde regelitems, corrigeert u kolommen en bewaart u geschikte instructies voor een leveranciersindeling. Kies hieronder de handleiding voor uw taak. Structured Output heeft een eigen configuratiehandleiding, met Standaard/Ja/Nee, afwijkingen, de voorbeeldweergave en een uitgewerkt voorbeeld.

* [Instellingen en afwijkingen](configuration.md)
* [Structured Output voor tabellen](structured-output.md)
* [Kolommen en correcties](columns-and-corrections.md)
* [AI-instructies](ai-instructions.md)
* [AI Table Tags](ai-table-tags.md)
* [Extractie uitleggen en problemen onderzoeken](explain-extraction.md)
* [Assistent en rechten](assistant-and-permissions.md)
* [Video's](videos.md)

<figure><img src="../../../.gitbook/assets/anatomy-ai-table.svg" alt="Isometrische illustratie van een tabellezer: een leeskop met een instructiecartridge scant een documenttabel, een patchpaneel koppelt elke teruggegeven kolom aan een geconfigureerde kolom, en de geconfigureerde kolommen staan als bakken opgesteld met elk een Use AI-draaiknop met drie standen."><figcaption><p>De AI leest de tabel en geeft kolommen terug. Elke teruggegeven kolom wordt aan een geconfigureerde tabelkolom gekoppeld (een teruggegeven kolom zonder koppeling blijft verborgen), elke geconfigureerde kolom heeft een eigen instelling 'Gebruik AI' (Standaard, Ja of Nee), en de AI-instructies en <strong>Opslaan als training</strong> bepalen hoe de volgende documenten van de leveranciersindeling worden gelezen.</p></figcaption></figure>

## Wanneer u de AI-tabel krijgt

* Een beheerder heeft **AI-tabel extractie** ingeschakeld (Instellingen → Documentverwerking → Classificatie en extractie, zie [Instellingen voor beheerders](.#settings-for-admins)). Staat die uit, dan toont het tabelgebied _AI-tabel wordt hier weergegeven. Inschakelen in …_.
* Controleer leesbare tekst of de gekozen Vision-invoer. Opgeslagen klassieke tabelregels kunnen nog steeds het effectieve tabelpad bepalen; controleer [welk extractiepad werkelijk is gebruikt](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).
* Afzonderlijke kolommen hebben een eigen keuze 'Gebruik AI' met drie standen. Controleer ook de effectieve bron en de regels die voor de indeling zijn opgeslagen, naast deze keuze; het inschakelen van Structured Output vervangt niet elke tabel op basis van regels.

Welke AI-tier de tabel leest (Fast, Full, Nexus) wordt per organisatie ingesteld en kan per lay-out worden overschreven, zie [Leverancierspecifiek AI-model](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

## De AI-tabel in één oogopslag

<figure><img src="../../../.gitbook/assets/ai-table-overview-nl.png" alt="AI-geëxtraheerde tabel met de kolomkoppen en vier rijen"><figcaption><p>De twee tabbladen, de AI-geëxtraheerde tabel en de bijbehorende kolomkoppen.</p></figcaption></figure>

* **Tabbladen.** _AI-geëxtraheerde tabel_ is wat de AI heeft gelezen. _Geëxtraheerde tabel_ is de klassieke tabel uit getrainde regels. Het AI-tabblad opent standaard wanneer het document een AI-tabel heeft.
* **Kolomkop.** Elke kolom toont de naam, een klein **herkomst**-symbool (houd de muisaanwijzer erop: _AI · kaartweergave_, _AI · synoniem_ enzovoort vertellen u hoe de AI de kolom heeft gematcht), een **menu met drie puntjes** en, voor een gekoppelde kolom, een **naamknop** waarop u kunt klikken om te wijzigen om welke kolom het gaat.
* **Rijknoppen.** De **x** aan het begin van een rij verwijdert die rij. Klik met de rechtermuisknop op een rij voor _Selecteer als extra kosten_ / _Verwijderen als extra kosten_.
* **Werkbalk onderaan.** De pictogrammen onderaan het scherm voegen kolommen en rijen toe of verbergen ze, zie [Werkbalk onderaan](columns-and-corrections.md#werkbalk-onderaan).
* **Kaart Instructies voor de AI** onder de tabel: prompt, extra kolommen, **Test wijziging**, **Toepassen**, **Opslaan als training**, **Verwijderen**, **Exporteren**, zie [Geef de AI instructies](.#give-the-ai-instructions).

{% hint style="info" %}
De kolombediening werkt alleen wanneer u het document kunt bewerken. Zijn de bedieningselementen grijs, dan is het document alleen-lezen of in een andere sessie vergrendeld. Meldt de rode banner dat het document door uw eigen gebruiker in een andere sessie is vergrendeld, dan neemt **Ontgrendelen** de vergrendeling over.
{% endhint %}

## De AI-tabel opnieuw extraheren <a id="re-extract-the-ai-table"></a>

Er is geen aparte knop voor een nieuwe AI-run. Wat er gebeurt, hangt af van wat u wijzigt:

| U wilt | Gebruik | Wat er gebeurt |
| --- | --- | --- |
| De AI de tabel anders laten lezen | **Prompt voor de AI** of **Extra kolommen voor de AI**, daarna **Toepassen** | De AI leest de tabel van dit document opnieuw. |
| De kolomkoppeling, verborgen kolommen of **Extract From** wijzigen | De kolomfuncties | DocBits bouwt de tabel opnieuw op uit het opgeslagen AI-resultaat. Geen nieuwe AI-run. |
| Eerst het resultaat zien | **Test wijziging** (verschijnt na een wijziging) | Toont een vergelijking. Er wordt niets geschreven. |
| Zonder de opgeslagen regels extraheren | **Verwijderen** in de kaart met AI-instructies | Verwijdert de opgeslagen tabelregels van deze lay-out, ook voor de volgende documenten, en extraheert de tabel opnieuw. |
| Een ander AI-model, gestructureerde extractie of E-Text gebruiken | **Meer opties** (alleen beheerders) | Slaat de instelling op voor deze lay-out en start het document opnieuw. |
| Het hele document opnieuw verwerken | [Het document opnieuw starten](../dashboard/row-actions.md) | Leest alle velden en de tabel opnieuw met de huidige instellingen en de opgeslagen training. |

{% hint style="info" %}
**Toepassen** start geen nieuwe AI-run als de prompt en de extra kolommen ongewijzigd zijn. Ook na **Verwijderen** of een herstart kan DocBits een opgeslagen AI-antwoord voor dit document hergebruiken als inhoud, instructies en instellingen gelijk zijn. De tabel kan er dan hetzelfde uitzien als voorheen.
{% endhint %}

Stappen: [De AI-tabel stap voor stap opnieuw extraheren](ai-instructions.md#re-extract-the-ai-table-step-by-step).


## Instellingen voor beheerders <a id="settings-for-admins"></a>

Lees hier verder: [Instellingen en afwijkingen](configuration.md).

### AI gebruiken per kolom

Lees hier verder: [Structured Output voor tabellen](structured-output.md).

<a id="pick-the-right-column-remap"></a>
<a id="the-three-dots-menu"></a>
<a id="footer-toolbar"></a>

## Een kolom wijzigen

Lees hier verder: [Kolommen en correcties](columns-and-corrections.md).

<a id="suggest-with-nexus"></a>
<a id="test-apply-save-what-each-button-does"></a>

## Geef de AI instructies <a id="give-the-ai-instructions"></a>

Lees hier verder: [AI-instructies](ai-instructions.md).


## Zien wat de AI heeft gedaan

Lees hier verder: [Extractie uitleggen en problemen onderzoeken](explain-extraction.md).


## Praktische voorbeelden

Lees hier verder: [Extractie uitleggen en problemen onderzoeken](explain-extraction.md).

<a id="suggest-a-rule-to-your-admin"></a>

## De Assistent en de AI-tabel

Lees hier verder: [Assistent en rechten](assistant-and-permissions.md).


## Wie kan wat doen

Lees hier verder: [Assistent en rechten](assistant-and-permissions.md).

<a id="1-read-the-ai-table"></a>
<a id="2-fix-a-column-and-teach-docbits"></a>
<a id="3-three-typical-problems"></a>
<a id="4-discount-tax-and-zero-quantity-lines"></a>
<a id="5-what-the-ai-already-reads-correctly"></a>
<a id="6-the-assistant-and-who-can-change-what"></a>

## Videoserie

Lees hier verder: [Video's](videos.md#video-series).


## Beheerdersvideo: een kolom wijzigen

Lees hier verder: [Video's](videos.md#admin-column).

## Gerelateerde pagina's

* [AI Table Tags en instructies](ai-table-tags.md)
* [Training Line Fields / Table Training](../../../administration-and-setup/setup/document-training/training-line-fields-table-training)
* [Leverancierspecifiek AI-model](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)
* [Welk extractiepad is gebruikt?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md)
* [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence)
