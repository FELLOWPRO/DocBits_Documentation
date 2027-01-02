# Instellingenassistent

De **Settings Assistant** (instellingenassistent) is een chatpaneel in het gedeelte Instellingen. U stelt een vraag in gewone taal, en de assistent leest de configuratie van uw organisatie, geeft antwoord en brengt u rechtstreeks naar de juiste instelling. Hij kan u ook waarschuwen wanneer iets in uw configuratie niet meer werkt en, met uw bevestiging, een instelling voor u wijzigen.

Hij helpt het meest wanneer u weet **wat** u wilt ("stop met het splitsen van documenten op barcodes") maar niet **waar** de instelling staat, of wanneer u zich afvraagt **waarom** iets niet gebeurt ("Why isn't PO matching active?", waarom is PO-matching niet actief?).

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open-nl.png" alt="Het paneel van de Settings Assistant aan de rechterkant van het gedeelte Instellingen, met een begroeting voor de huidige pagina, drie voorbeeldvragen en het vraagveld"><figcaption><p>De Settings Assistant op de pagina Bedrijfsinformatie: een begroeting voor de huidige pagina, drie voorbeeldvragen en het vraagveld. Boven de begroeting verschijnt een waarschuwingskaart wanneer een import niet meer werkt (zie <a href="settings-assistant-chat.md#bevindingen-de-assistent-waarschuwt-u">Bevindingen</a>).</p></figcaption></figure>

Wat u hem kunt vragen en wat hij kan wijzigen, staat op de pagina [Instellingenassistent: wat de chat kan doen](settings-assistant-chat.md).

## Wie het kan gebruiken

* De **organisatiebeheerder** schakelt de assistent in of uit voor de hele organisatie. Hij staat **standaard uit**.
* Zodra hij aan staat, kan elke beheerder die **Settings** kan openen het paneel voor zichzelf tonen of verbergen.
* Wijzigingen (een aanbeveling toepassen, een importverbinding uitschakelen of verwijderen, een regel aanmaken) zijn beperkt tot **organisatiebeheerders**. Andere gebruikers krijgen de melding *Available to administrators only.* (alleen beschikbaar voor beheerders).

## Inschakelen

1. Ga naar **Settings → Organization & Access → Company Information**. De paginakop toont **Company Settings** (bedrijfsinstellingen).
2. Open de sectie **Assistants** (assistenten).
3. Schakel **Enable the settings assistant** (de instellingenassistent inschakelen) in.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch-nl.png" alt="De sectie Assistants in Bedrijfsinformatie met de schakelaars voor de instellingenassistent, de validatieassistent en de voice-over van de uitlegvideo's"><figcaption><p>De sectie Assistants. De instellingenassistent heeft een eigen schakelaar. De validatieassistent en de voice-over van de uitlegvideo's zijn afzonderlijke functies.</p></figcaption></figure>

Een korte melding bevestigt **Settings assistant enabled** (instellingenassistent ingeschakeld). De instelling staat standaard uit. Zolang ze uit staat, verschijnen het paneel en de bijbehorende knop nergens.

{% hint style="warning" %}
De **Validation assistant** (validatieassistent) in dezelfde sectie is een andere functie. Hij legt blokkerende velden in een document uit en kan geen enkele instelling wijzigen. Het omschakelen van de ene heeft geen invloed op de andere.
{% endhint %}

## Het paneel openen en sluiten

Op elke pagina van het gedeelte Instellingen vindt u naast het zoekveld voor instellingen een kleine **knop met een geestenlamp**. Klik erop om de assistent te **tonen** of te **verbergen**.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings-nl.png" alt="De pagina Company Information in Settings met de instellingennavigatie links, de pagina in het midden en het paneel van de Settings Assistant rechts"><figcaption><p>De assistent staat aan de <strong>rechterkant</strong> van elke instellingenpagina: navigatie links, de pagina in het midden, de assistent ernaast. Hier op <strong>Company Settings → Company Information</strong>. De knop om hem te tonen of te verbergen is het lampicoon naast <strong>Search Settings</strong> bovenaan de navigatie.</p></figcaption></figure>

* Het paneel onthoudt uw keuze per gebruiker, dus het blijft open wanneer u terugkomt.
* Op een breed scherm (1280 pixels en meer) staat het naast de pagina. U kunt aan de rand slepen om de breedte te wijzigen.
* Op een smal scherm opent het als overlay. **Esc** of een klik erbuiten sluit het.
* **Nieuwe chat** (het spraakballonpictogram in de kop) wist het gesprek. Het gesprek blijft ook bewaard na het opnieuw laden van de pagina, maar niet na het sluiten van het browsertabblad.

## Uw eerste vraag stellen

1. Open **Settings** en ga naar het gedeelte waarvoor u hulp nodig hebt. Is het paneel verborgen, kies dan de lampknop.
2. Klik op een van de drie voorgestelde vragen voor de huidige pagina, of typ uw eigen vraag en druk op **Enter**. Bijvoorbeeld: 'Waar kan ik de validatieregels voor facturen wijzigen?'
3. Lees het antwoord. Gebruik **Open setting** om naar de instelling te springen, of de documentatielink voor de volledige procedure.

Noem de instelling of de taak die u wilt afronden. Heeft een antwoord geen bruikbare bron, maak de vraag dan specifieker of zoek rechtstreeks in de [DocBits-documentatie](https://docs.docbits.com/dutch).

## Wat de assistent weet

* **Uw configuratie.** Hij leest de instellingen van uw organisatie om vragen te beantwoorden zoals 'Is e-mailimport voor ons actief?'. Hij leest niet de inhoud van uw geüploade facturen of andere bedrijfsdocumenten. Om die te doorzoeken gebruikt u [Fulltext Search](../document-processing/module/fulltext-search.md).
* **De openbare helppagina's.** Documentatielinks verwijzen naar docs.docbits.com. De documentatiezoekopdracht gebruikt de **Engelse** en **Duitse** helppagina's; gebruikt uw DocBits-interface een andere taal, dan valt de assistent terug op Engelse resultaten en toont de gelinkte pagina zijn eigen taal. Een nieuw gepubliceerde pagina kan even duren voordat ze in de assistent verschijnt.

## Probleemoplossing

| Probleem | Oorzaak en oplossing |
| --- | --- |
| Er is geen knop met een geestenlamp in het gedeelte Settings | De schakelaar van de organisatie staat uit. Een organisatiebeheerder schakelt hem in onder **Company Information → Assistants** |
| De sectie **Assistants** ontbreekt in Bedrijfsinformatie | Alleen organisatiebeheerders zien haar |
| Het paneel zegt **The assistant is being set up** (de assistent wordt ingesteld) | De functie is nog niet beschikbaar in uw omgeving |
| Het paneel is er, maar de antwoorden zeggen *Available to administrators only.* | Uw account is geen organisatiebeheerder |

## Gerelateerde pagina's

* [Instellingenassistent: wat de chat kan doen](settings-assistant-chat.md)
* [Bedrijfsinformatie](../global-settings/company-information/README.md)

**Waarom ontbreekt de gloeilamp?** · [Verbindingen en rechten](../../../practice/50-cases.md#set-4)
