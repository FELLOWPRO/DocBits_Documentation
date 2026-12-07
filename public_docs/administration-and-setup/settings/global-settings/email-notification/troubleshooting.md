# Problemen oplossen

Als een verwachte e-mail niet aankomt, werkt u de onderstaande tabel af. Controleer eerst de regel, dan het document en vervolgens de ontvanger.

| Symptoom | Waarschijnlijke oorzaak | Wat u doet |
| --- | --- | --- |
| Helemaal geen e-mail | De regel is niet actief. | Open in **Settings → Communication & Notifications → Email Notification** het menu **Actions** van de regel en selecteer **Activeren**. |
| Geen e-mail voor een document | Het document heeft de status van de regel nooit bereikt, of het type verschilt van het type van de regel. | Controleer de status en het documenttype van het document aan de hand van de regel. |
| E-mail komt later dan verwacht | De vertraging van de regel is nog niet verstreken. De minimale vertraging bedraagt vijf minuten. | Controleer **Tijdseenheid** en **Vertraging** van de regel. |
| Geen e-mail hoewel de vertraging is verstreken | De documentstatus is gewijzigd voordat de vertraging afliep. De e-mail wordt alleen verzonden als de status na de vertraging ongewijzigd is. | Open de **Logboeken** van de regel om te zien welke meldingen zijn geactiveerd. |
| Het sjabloon kan in de regel niet worden geselecteerd | Er is geen e-mailsjabloon voor het documenttype. | Maak een sjabloon voor het documenttype aan onder **Settings → Communication & Notifications → Email Templates** en keer daarna terug naar de regel. Zie [E-mailsjablonen](../e-mail-templates.md). |
| De ontvanger krijgt de e-mail niet | **E-mail verzenden naar toegewezen gebruiker/groep** staat aan, maar er is niemand aan het document toegewezen, of het vaste e-mailadres is onjuist. | Controleer de toewijzing van het document of het **E-mailadres** van de regel. Vraag de ontvanger ook de spammap te controleren. |
| Te veel e-mails | **Herhalen** staat aan met een korte vertraging. | Schakel over op **Niet herhalen** of verleng de vertraging. |

## De logboeken controleren

Open het menu **Actions** van de regel en selecteer **Logboeken**. Het logboek toont de documentnaam, het triggertijdstip, de ontvanger en de status van elke melding. Verschijnt het document niet in het logboek, dan is de regel er niet voor geactiveerd. Verschijnt het wel, dan is de e-mail geactiveerd en is de volgende stap het controleren van het ontvangeradres en de spammap.
