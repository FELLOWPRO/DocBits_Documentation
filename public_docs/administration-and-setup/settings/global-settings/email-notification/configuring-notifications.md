# E-mailmeldingen configureren

E-mailmeldingen kunnen ontvangers waarschuwen wanneer een document een gekozen status bereikt. Zorg er voordat u een melding aanmaakt voor dat er een [e-mailsjabloon](../e-mail-templates.md) bestaat voor het documenttype dat u wilt gebruiken.

## De meldingslijst openen

Kies in **Settings** de optie **Communication & Notifications → Email Notification**. De lijst toont bestaande regels met hun documenttype, status, prioriteit, vertraging, ontvanger en laatste wijziging. Selecteer **Nieuw** om een regel aan te maken.

## Een regel instellen

Het venster **Nieuw** bevat de volgende besturingselementen:

| Besturingselement | Wat u invoert |
| --- | --- |
| **Naam** | Een naam die u in de meldingslijst herkent. Gebruik letters, cijfers en spaties. |
| **Documenttype** | Het type document waarop deze regel van toepassing is. Kies het voordat u een sjabloon selecteert. |
| **Selecteer e-mailsjabloon** | Een sjabloon voor het gekozen documenttype. De keuzelijst is niet beschikbaar totdat passende sjablonen zijn geladen. |
| **Status** | De documentstatus die de melding activeert. |
| **Priority** | **Low**, **Medium** of **High**. De waarde wordt bij de regel opgeslagen en getoond in de kolom **Prioriteit** van de meldingslijst, zodat u urgente regels van routineregels kunt onderscheiden. |
| **Tijdseenheid** en **Vertraging** | Hoe lang er vóór het verzenden wordt gewacht. De tijdseenheid is minuten, uren of dagen. De e-mail wordt alleen verzonden als de documentstatus na de vertraging nog ongewijzigd is. Voor minuten moet de vertraging minimaal vijf zijn; voer een geheel getal in. |
| **Niet herhalen / Herhalen** | Zet **Herhalen** aan als de melding opnieuw moet worden verzonden zolang de voorwaarde nog geldt, bijvoorbeeld als herinnering voor een document dat in de status blijft. |
| **E-mail verzenden naar toegewezen gebruiker/groep** | Verzend naar de toegewezen ontvanger van het document in plaats van naar een vast adres. Hierdoor wordt **E-mailadres** verborgen. |
| **E-mailadres** | Voer een geldig adres in wanneer de optie voor de toegewezen ontvanger uit staat. |
| **Melding opnieuw verzenden bij hertoewijzing** | Verzend opnieuw als het document aan iemand anders wordt toegewezen, zodat ook de nieuwe toegewezene wordt geïnformeerd. |

<figure><img src="../../../../.gitbook/assets/s150-image-41-1-nl.png" alt="Configuratievenster voor een e-mailmelding met naam, documenttype, sjabloon, status, prioriteit, timing, ontvanger en Opslaan."><figcaption><p>Kies een documenttype en het bijbehorende e-mailsjabloon en bepaal vervolgens de trigger en de ontvanger.</p></figcaption></figure>

Wanneer **E-mail verzenden naar toegewezen gebruiker/groep** is geselecteerd, verdwijnt het vaste veld **E-mailadres**. De herhaalschakelaar wijzigt zijn label van **Niet herhalen** in **Herhalen**.

Selecteer **Opslaan** om de regel aan de lijst toe te voegen, of **Annuleren** om het concept te verwerpen. Als **Selecteer e-mailsjabloon** geen keuzes heeft, maak dan eerst een sjabloon voor het gekozen documenttype aan en keer daarna naar dit venster terug.

## Tips voor goede meldingsregels

* **Kies triggers zorgvuldig.** Maak alleen regels voor statussen waarbij iemand moet handelen, zodat ontvangers niet worden overspoeld met e-mails.
* **Gebruik vertraging en herhaling spaarzaam.** Een korte vertraging in combinatie met **Herhalen** kan veel e-mails voor hetzelfde document verzenden. Begin met een langere vertraging en verkort die zo nodig.
* **Geef de voorkeur aan de toegewezen gebruiker of groep** boven een vast e-mailadres, zodat een wijziging van verantwoordelijkheid geen aanpassing van de regel vereist.
* **Houd vaste adressen actueel** wanneer u **E-mailadres** gebruikt, bijvoorbeeld na personeelswijzigingen.
* **Test elke nieuwe regel** met een testdocument in de gekozen status en controleer het resultaat in de [logboeken van de regel](managing-notifications.md).
