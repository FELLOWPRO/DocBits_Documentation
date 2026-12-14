# Webzoekopdrachten inschakelen en beheren

> Onder Instellingen, Organisatie, Functies ziet u de status. Aan betekent dat de organisatie de functie toestaat. Bij Uit controleert u de vereisten. Nog niet beschikbaar betekent dat u de functie hier momenteel niet kunt inschakelen. In onze testomgeving waren eigen modellen en MCP-diensten geactiveerd. Websuche, externe gegevensbronnen, code-omgeving en kanalen waren nog niet beschikbaar. De weergave van een schakelaar alleen bewijst geen bruikbare verbinding. [Administratie](administration.md)

Met webzoekopdrachten kan Company Brain **openbare informatie op internet** opzoeken. U schakelt de functie als beheerder **per organisatie** in. Ze staat **standaard uit**. Uw gebruikers lezen onder [Webzoekopdrachten in de assistent gebruiken](web-search-use.md) hoe ze vragen stellen en resultaten lezen.

{% hint style="warning" %}
Webzoekopdrachten zijn een **best-effort**-functie. Resultaten zijn koppelingen met een korte tekstfragment van openbare websites. Ze zijn niet geverifieerd en vervangen geen opzoeking in een officieel register.
{% endhint %}

{% hint style="info" %}
Het hier beschreven gedrag hebben wij op 28 november 2026 gemeten op onze DocBits Local-testinstallatie. Hoe betrouwbaar webzoekopdrachten in uw omgeving werken, valt buiten deze pagina.
{% endhint %}

## Webzoekopdrachten inschakelen

1. Open **Company Brain** → **Settings** en kies het tabblad **Organisation**. Alleen beheerders zien dit tabblad.
2. Scrol naar **Functions**.
3. Schakel **Web search** in.

De instelling geldt voor de hele organisatie. Staan webzoekopdrachten uit, dan vertelt de assistent de gebruiker dat een beheerder ze onder **Functions** kan inschakelen.

De melding op het scherm luidt: "The assistant may search the internet. Search queries leave DocBits." Schakel webzoekopdrachten alleen in als dit in uw bedrijf is toegestaan.

## Zoeken zonder bevestiging

Onder **Functions** staat een tweede schakelaar, **Web search without confirmation**. Hiervoor moeten webzoekopdrachten aan staan en de schakelaar staat standaard uit.

* **Uit (standaard):** vóór elke zoekopdracht toont de assistent de gebruiker de zoektekst en vraagt om bevestiging (**Send** of **Don't send**). Er verlaat niets DocBits totdat de gebruiker bevestigt.
* **Aan:** een zoektekst die uit de vraag van de gebruiker komt, wordt zonder te vragen verzonden. Volgens de melding op het scherm worden zoektermen die de assistent zelf heeft geformuleerd nog steeds altijd bevestigd.

## Gegevensbescherming

* **Geen lange getallen in de zoektekst.** De assistent mag geen langere getalreeksen, zoals factuurnummers, rekeningnummers of IBAN's, in een zoektekst schrijven. De zoektekst wordt gecontroleerd voordat hij wordt verzonden. Bevat hij tekens of getallen die om redenen van gegevensbescherming niet worden verzonden, dan wordt de zoekopdracht niet verzonden en ziet de gebruiker een melding.
* **Zoektermen worden niet gelogd.**
* **Webresultaten zijn ongeverifieerde webinhoud** met een bron. De assistent noemt de bron; de gebruiker beslist of hij die vertrouwt.

## Provider en best effort

Standaard lopen webzoekopdrachten **via DocBits**. U hebt geen sleutel of account bij een zoekprovider nodig.

* De zoekopdracht loopt **zonder sleutel** via DocBits. Ze is gemarkeerd als **Best effort**: bij geautomatiseerde zoekopdrachten kan ze worden geblokkeerd of onnauwkeurig zijn, en dan levert een zoekopdracht geen of een slecht resultaat.
* Een resultaat bestaat uit een **koppeling en een kort tekstfragment**, niet uit de tekst van de pagina.
* De provider kan op het scherm niet worden gewijzigd. Het gebruik van een eigen zoekprovider met uw eigen sleutel is **gepland**, maar **nog niet beschikbaar** in de interface.

## Beperkingen

* **Maximaal 3 zoekopdrachten per vraag.** Geweigerde zoekopdrachten (**Don't send**) tellen niet mee voor de 3, tot 10 weigeringen.
* Webzoekopdrachten werken in de modus Smart Reasoning en staan uit in Quick Answer. Zie [De juiste agent kiezen](choose-the-right-agent.md).
* Webzoekopdrachten zijn **geen registeropzoeking** en geven **geen juridisch advies**.

## Meldingen die uw gebruikers kunnen zien

| Melding | Wat het betekent | Wat u kunt doen |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | De schakelaar staat uit. | Schakel **Web search** in onder **Functions**, als uw bedrijf dat toestaat. |
| The search text contains characters or numbers that are not sent for data protection reasons. | De zoektekst bevatte een lange getalreeks of andere tekens. | De gebruiker moet zonder het nummer vragen. |
| The web search was not sent because it was not confirmed. | De gebruiker koos **Don't send** of bevestigde niet. | Niets; de gebruiker stelt de vraag opnieuw. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | De zoekdienst antwoordde niet of leverde niets. Dit kan bij best-effort-zoekopdrachten gebeuren. | De gebruiker probeert het later opnieuw. |
| Too many web searches in a short time. | Het aantal zoekopdrachten is beperkt. | De gebruiker wacht even. |
| Web search is not allowed for this account. | Het account mag de functie niet gebruiken. | Controleer de rechten van het account. |

Zie ook: [Webzoekopdrachten in de assistent gebruiken](web-search-use.md), [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).
