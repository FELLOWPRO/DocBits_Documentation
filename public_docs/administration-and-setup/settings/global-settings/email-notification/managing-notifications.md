# Meldingen beheren

Open **Settings → Communication & Notifications → Email Notification** om de regels van uw organisatie te zien. Een regel koppelt een documentstatus aan een e-mailsjabloon en een ontvanger. Het onderstaande voorbeeld toont een regel voor facturen.

## Voorbeeld: een factuur is klaar voor validatie

Bereid voordat u een regel aanmaakt een e-mailsjabloon voor **Invoice** voor onder **Settings → Communication & Notifications → Email Templates**. Het sjabloon levert het onderwerp en het bericht van de e-mail.

1. Selecteer **Nieuw** op de pagina **E-Mailmelding**.
2. Voer een naam in, zoals **Invoice ready for validation**, selecteer **Invoice** als documenttype en kies het voorbereide e-mailsjabloon.
3. Kies **Ready for validation** als status en **Medium** als prioriteit. Zet **Tijdseenheid** op **NOTULEN** en **Vertraging** op **10**. De minimale vertraging voor minuten is vijf.
4. Selecteer **E-mail verzenden naar toegewezen gebruiker/groep**. Zet **Niet herhalen** aan als het bericht maar één keer moet worden verzonden. Controleer de ontvanger en de timing en selecteer vervolgens **Opslaan**.

<figure><img src="../../../../.gitbook/assets/dbdc-643-example-form-nl-20261011.png" alt="Ingevulde meldingsregel voor Invoice met status, prioriteit, tijdseenheid, vertraging en de toegewezen gebruiker of groep"><figcaption><p>Een voorbeeldregel, geopend om te bewerken. De waarden tonen wanneer en naar wie de melding wordt verzonden.</p></figcaption></figure>

De regel verschijnt nu in de lijst. Controleer naam, documenttype, status, vertraging en ontvanger voordat u een regel activeert. Een regel die niet actief is, toont **Activeren** in het menu **Actions**.

<figure><img src="../../../../.gitbook/assets/dbdc-643-example-list-nl-20261011.png" alt="Lijst E-Mailmelding met voorbeeldregels"><figcaption><p>De regel verschijnt in de lijst.</p></figcaption></figure>

## Een regel bewerken, activeren of verwijderen

Open het menu **Actions** van de rij. **Bewerking** opent de regel met de huidige waarden. **Activeren** schakelt een inactieve regel in; een actieve regel biedt in plaats daarvan **Deactiveren**. **Logboeken** opent de meldingsgeschiedenis van de regel: per melding staan de documentnaam, het tijdstip van de trigger, de ontvanger en de status in de lijst, zodat u kunt nagaan of en wanneer er voor een document een e-mail is verzonden. **Verwijderen** verwijdert de regel na bevestiging. Controleer ontvangers en timing voordat u een regel activeert of wijzigt: een korte vertraging in combinatie met **Herhalen** kan leiden tot veel e-mails voor hetzelfde document.

<figure><img src="../../../../.gitbook/assets/dbdc-643-example-actions-nl-20261011.png" alt="Menu Actions van een meldingsregel met Bewerking, Activeren of Deactiveren, Logboeken en Verwijderen"><figcaption><p>De beschikbare acties hangen ervan af of de regel actief is.</p></figcaption></figure>

Als de lijst **No Record Found!** toont, maak dan eerst een regel aan. Als de lijst **Documenttype** of de lijst met e-mailsjablonen leeg is, configureer dan een actief documenttype en een passend sjabloon voordat u naar dit formulier terugkeert.

Zie [Meldingen configureren](configuring-notifications.md) voor meer over de eerste instelling. Als e-mails niet aankomen zoals verwacht, zie [Problemen oplossen](troubleshooting.md).
