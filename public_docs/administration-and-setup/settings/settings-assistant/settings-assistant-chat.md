# Instellingenassistent: wat de chat kan doen

De chat van de [Settings Assistant](README.md) beantwoordt vragen over uw instellingen, waarschuwt u wanneer een import niet meer werkt en wijzigt, met uw bevestiging, een instelling voor u. Hij bespaart u het zoeken in het menu Settings wanneer u weet **wat** u wilt maar niet **waar** de instelling staat, of wanneer u zich afvraagt **waarom** iets niet gebeurt.

{% hint style="warning" %}
De assistent kan instellingen van uw live organisatie wijzigen, waaronder het uitschakelen van documenttypen en het verwijderen van een veld of een importverbinding. Hij wijzigt nooit iets uit zichzelf: u ziet altijd eerst een voorbeeld en bevestigt. Lees het voorbeeld zorgvuldig, vooral de waarden **current → proposed**. Zie [Instellingen veilig wijzigen](#instellingen-veilig-wijzigen).
{% endhint %}

## Wat hij kan

| U wilt… | Voorbeeld | Wat u krijgt |
|---|---|---|
| Een instelling vinden | "Waar vind ik de instellingen voor e-mailimport?" | Het pad (bijvoorbeeld Settings / Import) en een knop **Open setting** die naar de instelling springt en deze markeert |
| Een instelling begrijpen | "Hoe schakel ik barcodedetectie in?" | Een korte uitleg van elke passende instelling: wanneer u haar inschakelt en wanneer u haar uit laat |
| Uw configuratie controleren | "Why isn't PO matching active?" | De huidige waarde van elke gerelateerde instelling in uw organisatie (**Current: On** of **Current: Off**) en welke u blokkeert |
| Een kapotte import opsporen | Een rode kaart bovenaan het paneel | Welke mailbox of FTP-verbinding faalt, hoe vaak en een waarschijnlijke reden |
| Een instelling veilig wijzigen | **Switch off** bij een falende mailbox in een bevindingenkaart | Een voorbeeld van de wijziging. Er wordt niets opgeslagen totdat u bevestigt. |
| Een pagina leren kennen | **Watch video explanation** | Een korte video voor de pagina waarop u zich bevindt (alleen op bepaalde pagina's) |

## Vragen stellen

Typ een vraag in het veld onderaan ("Ask a question about your settings…") en druk op **Enter**. De assistent toont wat hij doet ("Reading configuration…", "Searching documentation…", "Writing answer…") en u kunt hem op elk moment stoppen met **Stop**.

Wanneer u het paneel op een instellingenpagina opent, begroet het u voor **die pagina** en biedt het drie passende vragen aan. Klik op een vraag en ze wordt direct verzonden. Tijdens een gesprek blijft de chip **Help with this page** onderaan staan en vraagt "What can I configure on this page?".

| Pagina | Voorbeeldvragen |
|---|---|
| Company Information | "Hoe wijzig ik ons bedrijfsadres?", "Waar upload ik ons logo?", "Welke domeinen zijn voor onze organisatie geregistreerd?" |
| Import | "Is e-mailimport voor ons actief?", "Naar welk e-mailadres sturen wij documenten?", "Hoe stel ik een FTP- of SFTP-import in?" |
| Classify & Extract | "Welk AI-model wordt voor de extractie gebruikt?", "Is het splitsen van documenten op barcodes voor ons actief?", "Kan ik voor één leverancier een ander AI-model gebruiken?" |
| Users | "Hoe nodig ik een nieuwe gebruiker uit?", "Hoe maak ik een gebruiker beheerder?", "Hoe deactiveer ik een gebruiker?" |
| Overzicht van Settings | "Hoe schakel ik barcodedetectie in?", "Why isn't PO matching active?", "Waar vind ik de instellingen voor e-mailimport?" |

### Een expert kiezen

De knop naast het vraagveld toont **Automatic** totdat u een expert kiest. Klik erop om **Choose an expert** te openen:

| Expert | Dekt |
|---|---|
| Automatic | Op basis van uw vraag |
| DocBits Table Expert | Rijen, kolommen en training |
| PO-Matching | Inkooporders en goederenontvangsten |
| Export | Fouten, mapping en Infor IDM |
| Touchless & readiness | Handmatige stappen verminderen |
| Rules & scripts | Validatie ontwerpen en testen |
| Document types & fields | Herkenning, lay-out en verplichte velden |

Kies een expert wanneer u het onderwerp van uw vraag al kent; met **Automatic** beslist de assistent op basis van uw vraag. Zolang een expert is geselecteerd en het gesprek leeg is, biedt het paneel een voorgestelde vraag voor die expert. De expert blijft geselecteerd voor de vragen die u verstuurt totdat u terugschakelt naar **Automatic** of een nieuw gesprek start. Terwijl een antwoord loopt, is de selector niet beschikbaar.

### Voorbeeld: een instelling vinden

U vraagt **"Hoe wijzig ik ons bedrijfsadres?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address-nl.png" alt="De assistent antwoordt met het pad naar het bedrijfsadres en een knop Open setting"><figcaption><p>Het antwoord noemt de plek; de kaart geeft het exacte pad en een knop <strong>Open setting</strong>.</p></figcaption></figure>

Klik op **Open setting**: DocBits opent de pagina, scrolt naar de instelling en markeert haar enkele seconden.

### Voorbeeld: een instelling begrijpen die meerdere namen heeft

U vraagt **"Hoe schakel ik barcodedetectie in?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode-nl.png" alt="De assistent legt de drie barcode-instellingen uit en wanneer u elk ervan inschakelt"><figcaption><p>Wanneer een woord bij meerdere instellingen past, somt de assistent ze allemaal op met <strong>Enable when</strong> en <strong>Leave off when</strong>.</p></figcaption></figure>

"Barcodedetectie" kan drie verschillende instellingen betekenen, dus de assistent vraagt _Did you mean: QR Code Extraction, Barcode Assignment, or Split Document on Barcode?_ en legt elk ervan uit:

* **QR Code Extraction**: leest ondersteunde barcodes en QR-codes automatisch tijdens de verwerking. Schakel haar in wanneer uw documenten bruikbare codes bevatten.
* **Barcode Assignment**: laat een beoordelaar tijdens de validatie gedecodeerde barcodewaarden met de hand aan velden toewijzen. Ze heeft extractie nodig om de code eerst te detecteren en maakt de verwerking niet touchless.
* **Split Document on Barcode**: splitst één geüpload bestand op scheidingspagina's in afzonderlijke documenten. Gebruik haar alleen wanneer de scheidingscodes betrouwbaar zijn.

### Voorbeeld: uitzoeken waarom iets niet gebeurt

U vraagt **"Waarom is PO matching niet actief?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching-nl.png" alt="De assistent toont de huidige waarde van elke PO-matching-instelling"><figcaption><p>Bij een "waarom"-vraag leest de assistent uw configuratie en toont elke instelling met haar <strong>Current</strong>-waarde.</p></figcaption></figure>

In dit voorbeeld staat PO Matching **On** voor alle vier de documenttypen en staat de instelling **Auto export if PO matched 100%** **Off**, dus automatisch matchen en exporteren worden niet uitgevoerd. Elke kaart toont **Current: On / Off** en een knop **Open setting**, zodat u het direct kunt oplossen. Voor de matchingregels en toleranties zie [Matchingregels voor inkooporders](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). Om te zien waarom documenten van een leverancier niet matchen, opent u [Touchless Intelligence: PO Matching Diagnosis](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Voorbeeld: aangepaste validatieregels

Op **Settings → Document Types → Custom Validation Rules** stelt het paneel vragen voor die bij die pagina passen, zoals **Which validation rules exist for this document type?** en **What happens when a validation rule fails?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules-nl.png" alt="De pagina Custom Validation Rules met de regellijst in het midden en de Settings Assistant met drie voorgestelde vragen rechts"><figcaption><p>De pagina <strong>Custom Validation Rules</strong> met de assistent aan de rechterkant.</p></figcaption></figure>

Gebruik de assistent hier om de juiste instelling te vinden en te leren wat een regel doet. Om een regel aan te maken of te wijzigen, werkt u op de pagina zelf: zie [Aangepaste validatieregels](../global-settings/document-types/custom-validation-rules.md) en [Een aangepaste validatieregel dupliceren](../global-settings/document-types/duplicate-a-custom-validation-rule.md). Verwar **Custom Validation Rules** (regels voor de velden van een documenttype) niet met **E-Invoice Validation** (de controle van XRechnung-, ZUGFeRD- en Factur-X-bestanden).

### Links en schermafbeeldingen in antwoorden

* Antwoorden kunnen koppelingen **View documentation** bevatten. Ze verwijzen alleen naar docs.docbits.com en openen in een nieuw tabblad. Ze verschijnen wanneer de documentatiezoekopdracht voor uw omgeving beschikbaar is.
* Antwoorden kunnen **schermafbeeldingen** uit de documentatie tonen. Klik op een miniatuur om die te vergroten.
* **Copy answer** (het kleine kopieerpictogram naast een antwoord) kopieert de tekst.

Valt een vraag buiten het gedeelte Instellingen, of vindt de assistent er niets over in de DocBits-informatie waarover hij beschikt, dan zegt hij dat (_I can't find anything about … in the DocBits information available here_) en verwijst hij naar de dichtstbijzijnde pagina. Hij raadt niet.

## Bevindingen: de assistent waarschuwt u

Wanneer iets in uw configuratie niet meer werkt, verschijnt er een **rode kaart** bovenaan het paneel. U hoeft niets te vragen. De assistent controleert opnieuw wanneer u het paneel opent en wanneer u terugkeert naar het browsertabblad.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded-nl.png" alt="Een uitgeklapte bevindingenkaart met één mailbox die na drie mislukte pogingen is uitgeschakeld"><figcaption><p>Een uitgeklapte bevinding: de mailbox, zijn status (<strong>Switched off</strong>), het aantal mislukte pogingen en de reden.</p></figcaption></figure>

Er zijn momenteel twee controles:

| Controle | Titel van de kaart | Wat wordt geteld |
|---|---|---|
| E-mailimport | "Email import: 1 mailbox affected" | Mailboxen met mislukte aanmeldingen |
| FTP-import | "FTP import: 2 connections affected" | Verbindingen met mislukte verbindings- of aanmeldpogingen |

Elke kaart heeft drie knoppen:

* **Show errors** (daarna **Hide**) toont maximaal tien getroffen mailboxen of verbindingen met de status (**Switched off** of **Retrying**), het aantal mislukte pogingen en de reden.
* **Open import settings** opent **Settings → Import**.
* **Help me fix this** start een chat waarin de assistent u door de reden heen leidt.

De samenvattingsregel geeft aan hoe ernstig het is: _Switched off: nothing is being imported from here._ betekent dat er niets binnenkomt; _Still being retried, but imports are probably failing._ betekent dat DocBits het blijft proberen maar de aanmelding niet werkt; een combinatie van beide wordt getoond als bijvoorbeeld _1 switched off, 2 still being retried._

### Redenen die u kunt zien

| Getoonde reden | Wat u doet |
|---|---|
| Sign-in blocked by policy (bijvoorbeeld basisauthenticatie uitgeschakeld, of een app-wachtwoord/MFA is vereist) | Vraag uw mailbeheerder om een app-wachtwoord of schakel de mailbox over op moderne authenticatie |
| Sign-in rejected (check username and password) | Het wachtwoord is gewijzigd. Voer het nieuwe in bij de importinstellingen |
| Mailbox or path not found | De mailbox is hernoemd of verwijderd. Controleer het adres of de map |
| Server not reachable | Controleer de servernaam en uw firewall |
| Timeout while connecting | De server is traag of geblokkeerd. Probeer het later opnieuw |
| Certificate or TLS connection failed | Controleer de versleutelingsinstelling en het servercertificaat |
| Reason could not be determined | Open de importinstellingen en test de verbinding |

### Een falende verbinding uitschakelen of verwijderen

In een uitgeklapte rij kunt u **Switch off** (alleen getoond zolang de verbinding aan staat) of **Delete** gebruiken. Beide vragen eerst om bevestiging. Na **Switch off** verschijnt een resultaatregel met een knop **Undo**. **Delete is permanent**: _It is removed permanently and cannot be undone_, en de resultaatregel heeft geen **Undo**. Als iemand anders de mailbox intussen heeft gewijzigd, ziet u _This mailbox was changed in the meantime. Please check it and try again._ en wordt er niets gewijzigd.

## Instellingen veilig wijzigen

De assistent wijzigt nooit iets uit zichzelf. Elke wijziging volgt dezelfde stappen:

1. **Voorbeeld**: u ziet de instelling, haar bereik (**Organization**) en de waarde **current → proposed**. Er is nog niets opgeslagen.
2. **Uw bevestiging**: u klikt op **Confirm** (of **Yes**). Alleen een organisatiebeheerder kan dit doen.
3. **Resultaatregel**: de chat toont **Changed: (instelling) → (waarde)**.
4. **Undo**: waar een wijziging ongedaan kan worden gemaakt, kunt u met een knop met aftelling (bijvoorbeeld "14 min left") de wijziging binnen 15 minuten terugdraaien. De wijziging wordt ook in het logboek vastgelegd.

Is de waarde gewijzigd sinds u het venster opende, dan ziet u _This setting changed since you opened this dialog. Preview it again._ en wordt niets toegepast.

**Voorbeeld (ter illustratie).** Een aanbevelingskaart voor **Auto export if PO matched 100%** toont een knop **Apply** naast **Open setting**. U klikt op **Apply**; het venster **Apply this change?** toont _Current: Off → Proposed: On_; u klikt op **Confirm**; **Setting updated.** verschijnt met een knop **Undo**. Kaarten zonder knop **Apply** zijn alleen voor navigatie: gebruik **Open setting** en wijzig de waarde zelf.

### Wat de assistent kan wijzigen

| Wijziging | Voorbeeldverzoek (ter illustratie) |
|---|---|
| Een enkele organisatie-instelling (**Apply** bij een aanbeveling) | "Schakel automatische PO-match en export in" |
| Documenttypen aan of uit | "Deactiveer documenttype Delivery Note" |
| Een toegangsgroep hernoemen | "Hernoem de groep Buyers naar Purchasing" |
| Zoekmodus van een opzoekveld (Auto of Manual) | "Zoek leveranciers handmatig in plaats van automatisch" |
| Een veld verwijderen | "Verwijder het veld Cost Center" |
| Een inactieve validatieregel uit een catalogus aanmaken | Open **Custom Validation Rules** en beschrijf de controle |
| Een inactieve transformatieregel aanmaken | "Maak een regel die streepjes uit het btw-nummer van de leverancier verwijdert" |
| Een importverbinding uitschakelen of verwijderen | Gebruik de knoppen in de bevindingenkaart |

Het uitschakelen van een documenttype, het verwijderen van een veld en het verwijderen van een importverbinding raken de live verwerking. Controleer het voorbeeld tweemaal. Het verwijderen van een importverbinding kan niet ongedaan worden gemaakt en ga er bij de andere wijzigingen niet van uit dat **Undo** wordt aangeboden.

### Regelconcepten

Als u om een **transformatieregel** vraagt, toont de assistent eerst een **Rule preview**: de naam van de regel en een duidelijke zin ("Remove dashes from the supplier VAT number"), het doel (kopveld, kolom van een tabel, rijen van een tabel, documentattribuut) en een test op voorbeelddocumenten, bijvoorbeeld **Applies to 4 of 5 samples** (de aantallen zijn een voorbeeld), waarbij elk document is gemarkeerd als **Applies**, **Does not apply** of **Applies, no change**.

Met **Create rule** slaat u haar op. De regel wordt **inactief** aangemaakt: u activeert haar zelf na controle. U kunt het aanmaken 15 minuten lang ongedaan maken; daarna verwijdert u de regel in de regellijst.

## Stapsgewijze handleidingen

Bij grotere taken begeleidt de assistent u stap voor stap:

* [Mislukte exports redden](rescue-failed-exports.md): `/export`
* [Stap voor stap live gaan](go-live-step-by-step.md): `/golive`
* [Een leverancier verbeteren](improve-a-supplier.md): `/suppliers`
* [Instellingen naar een andere organisatie overdragen](bring-settings-to-another-organisation.md): `/transport`
* [Waarom kan ik een document niet zien of wijzigen?](ask-for-document-access.md): voor alle gebruikers, in het dashboard en in het document

## Uitlegvideo's

Op bepaalde pagina's (momenteel **Layouts**, **Users** en **Sub-Organizations**) biedt de assistent **Watch video explanation**. De video wordt in het paneel afgespeeld, heeft ondertitels en een transcript (**Show transcript**) en gebruikt uw taal wanneer er een versie bestaat.

## Limieten en meldingen

Een vraag kan maximaal 4000 tekens bevatten, een gesprek bewaart de laatste 50 beurten in uw browser en er kunnen per uur maximaal 10 regels via de assistent worden aangemaakt.

| Melding | Betekenis |
|---|---|
| Too many requests. Please wait a moment. | U hebt snel veel vragen verzonden. **Retry** wordt na een korte wachttijd actief. |
| Available to administrators only. | Uw account is geen organisatiebeheerder. |
| The assistant is temporarily unavailable. | Probeer het over enkele minuten opnieuw. |
| The assistant is taking too long to respond. | Het antwoord is niet op tijd begonnen. Klik op **Retry**. |
| Something went wrong. Please try again. | Een algemene fout. De **Error ID** kan voor support worden gekopieerd. |
| The assistant is being set up | De functie is nog niet beschikbaar in uw omgeving. |
| You've switched organizations — this response no longer applies here. | U hebt van organisatie gewisseld terwijl een antwoord of een wijziging openstond. |

## Tips

* Vraag om **één ding tegelijk**. "Waar is de e-mailimport en staat hij aan?" werkt beter als twee vragen.
* Zeg **wat u wilt bereiken**, niet de naam van een instelling. "Ik wil dat facturen zonder dat iemand ernaar kijkt worden geëxporteerd" vindt de juiste instellingen.
* Niet zeker? Gebruik **Open setting** en bekijk de pagina.

## Gerelateerde pagina's

* [Settings Assistant](README.md)
* [Analytics Dashboard](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**Hoe controleer ik een wijzigingsvoorstel?** · [Beheer en overdracht](../../../practice/50-cases.md#set-9) · [Organisatiebeheerder · QR-code-extractie wijzigen](../../../practice/50-cases.md#chat-5)
