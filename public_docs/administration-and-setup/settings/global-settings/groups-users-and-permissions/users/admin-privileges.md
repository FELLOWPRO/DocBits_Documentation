# Admin- en System Admin-rollen

DocBits kent twee beheerdersrollen die per gebruiker worden ingesteld op de pagina [Gebruikers](README.md) (**Settings → Organization & Access → Users**): **Admin** en **System Admin**. Deze pagina legt het verschil uit, zodat u de juiste rol aan het juiste account geeft.

## Beheerder en systeembeheerder

Ze klinken hetzelfde, maar doen verschillend werk.

### Admin — een persoon die uw organisatie beheert

Een **Admin** is een echte persoon in uw team die DocBits mag beheren. Admins kunnen:

* Alle onderdelen van **Instellingen** openen en aanpassen hoe uw organisatie werkt.
* Nieuwe gebruikers toevoegen, bewerken, in- of uitschakelen en bepalen wie er nog meer Admin wordt.
* Groepen, machtigingen, integraties en workflows instellen.

U kunt **zoveel Admins hebben als u nodig heeft**, en u kunt de Admin-rol op elk moment aan een gebruiker toekennen of ontnemen. De meeste beheerders in uw team zijn van dit type.

### System Admin — het account dat DocBits gebruikt om zelfstandig te werken

Een **System Admin** is **één speciaal account per organisatie** dat DocBits gebruikt voor acties die **automatisch gebeuren, zonder dat iemand op een knop klikt** — bijvoorbeeld wanneer documenten worden geïmporteerd vanuit e-mail, geëxporteerd naar een ander systeem of op de achtergrond worden doorgegeven door een gekoppelde dienst.

Zie het als het "robot"-account van de organisatie. Wanneer het systeem zelf iets doet, doet het dat **als de System Admin**, zodat deze automatische activiteit gemakkelijk te herkennen is en niet wordt verward met het werk van uw echte teamleden.

Een System Admin is op drie manieren bijzonder:

* **Het is altijd ook een Admin.** Door System Admin te kiezen krijgt dat account automatisch ook volledige Admin-rechten.
* **Er is er maar één per organisatie.** Zodra er een System Admin bestaat, kunt u geen andere gebruiker als System Admin aanmerken.
* **U kunt het instellen bij het toevoegen van de gebruiker of later.** Vink **System Admin** aan in het venster **Add User** of **Edit User**. Heeft de organisatie al een System Admin, dan weigert DocBits een tweede; vink het vakje eerst uit bij de huidige System Admin. U kunt de System Admin-status van uw eigen account niet wijzigen.

> **Aanbeveling:** Maak hiervoor een speciaal account aan — bijvoorbeeld `system@your-company.com` — en merk dit aan als de System Admin. Op die manier verschijnt alles wat DocBits automatisch doet duidelijk als de **System Admin** in uw logboeken en documentgeschiedenis, gescheiden van uw echte gebruikers.

### In één oogopslag

| | Admin | System Admin |
|---|---|---|
| Volledige toegang om de organisatie te beheren | Ja | Ja |
| Hoeveel u er kunt hebben | Zoveel als u nodig heeft | Slechts één |
| Kan worden gewijzigd nadat de gebruiker is aangemaakt | Ja, op elk moment | Ja, in het venster Edit User (niet voor uw eigen account) |
| Gebruikt voor automatische acties op de achtergrond | Nee | Ja |
| Heeft altijd Admin-rechten | — | Ja |

## Aanbevelingen

* **Houd het aantal Admins klein.** Geef Admin-rechten alleen aan mensen die de organisatie echt beheren. Admins kunnen alle instellingen openen, dus elke extra Admin is extra risico. Controleer de kolom **Beheerder** op de pagina Gebruikers af en toe.
* **Bescherm Admin-accounts met een tweede factor.** Gebruik [tweefactorauthenticatie](../../company-information/two-factor-authentication.md), zodat een gestolen wachtwoord alleen niet genoeg is.
* **Gebruik één speciaal System Admin-account** (bijvoorbeeld `system@your-company.com`) en gebruik het niet voor dagelijks werk.
* **Controleer wat Admins hebben gedaan.** [Access Audit](../../../log-settings/access-audit.md) legt Create-, Update- en Delete-acties in uw organisatie vast; het tabblad **Sign-ins** van [Activity & Audit](login-analytics.md) toont wanneer mensen zich hebben aangemeld en welke pogingen zijn mislukt.
