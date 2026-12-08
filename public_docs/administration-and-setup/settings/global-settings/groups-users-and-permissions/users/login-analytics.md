# Aanmeldingen (Activity & Audit)

Het tabblad **Sign-ins** toont beheerders wanneer mensen zich bij DocBits hebben aangemeld, hoe ze zich hebben aangemeld en welke pogingen zijn mislukt. Het vervangt de voormalige pagina Aanmeldingsanalyses; het oude adres `/settings/login-analytics` opent dit tabblad.

> **Toegang:** Open met een beheerdersaccount **Settings → System & Administration → Activity & Audit** en kies het tabblad **Sign-ins**. Voor de laatste aanmelding van één gebruiker volstaat de pagina [Gebruikers](README.md).

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207-nl.png" alt="Pagina Activiteiten en controle met het tabblad Aanmelden, de grafiek Aanmeldingen per dag en de tabel met aanmeldingen; de gebruikersnamen zijn plaatsaanduidingen"><figcaption><p>Het tabblad Aanmelden met de grafiek en de tabel. De gebruikersnamen zijn plaatsaanduidingen.</p></figcaption></figure>

## Aanmeldingen zoeken

| Besturingselement | Wat het doet |
|---|---|
| **Search** | Zoekt aanmeldingen van een persoon. Voer minimaal twee tekens in. |
| **Period** | Beperkt de lijst tot de laatste 7, 30 of 90 dagen (standaard: 30). Langere periodes worden alleen aangeboden als de omgeving zoveel geschiedenis bewaart. |
| **Result** | Toont alleen **Successful** of alleen **Failed** aanmeldingen; zonder keuze worden beide getoond. |
| **Refresh** | Laadt de lijst opnieuw. |

## Grafiek en samenvatting

Boven de tabel toont een grafiek de geslaagde en mislukte aanmeldingen over de gekozen periode, met een zin die de periode samenvat (aantal aanmeldingen en aantal verschillende personen). Als er mislukte pogingen zijn, verwijst de zin ernaar, zodat u de lijst met één klik kunt filteren.

## Tabel

| Kolom | Betekenis |
|---|---|
| **User** | De persoon die zich heeft aangemeld. |
| **When** | Datum en tijd van de poging. |
| **Method** | Hoe de persoon zich heeft aangemeld: wachtwoord, SAML, Microsoft, Google of overig. |
| **Result** | **Successful** of **Failed**. Herhaalde mislukte pogingen achter elkaar worden als één vermelding met hun aantal getoond. |
| **Reason** | Bij mislukte pogingen de reden, bijvoorbeeld een onjuist wachtwoord. |
| **Browser · Device** | De browser en het soort apparaat (desktop, tablet of mobiel). |

User, When, Method en Result kunt u sorteren door op de kop te klikken. De tabel toont 10, 25 of 50 vermeldingen per pagina.

Accounts en hun rechten wijzigt u op de pagina [Gebruikers](README.md). Voor wie resources heeft aangemaakt, gewijzigd of verwijderd, zie [Access Audit](../../../log-settings/access-audit.md).
