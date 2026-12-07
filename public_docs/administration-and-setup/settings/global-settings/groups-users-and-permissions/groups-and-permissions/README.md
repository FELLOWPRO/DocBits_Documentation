# Groepen en machtigingen

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Zelfstudie Groepen en machtigingen: gebruikersrollen en toegangsrechten instellen en uw werkruimte beveiligen
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-nl.png" alt="Details van de geselecteerde groep; persoonsgegevens zijn afgeschermd."><figcaption><p>Details van de geselecteerde groep; persoonsgegevens zijn afgeschermd.</p></figcaption></figure>

Groepen en machtigingen bepalen wat gebruikers in DocBits mogen doen en welke documenten ze mogen zien. U verzamelt gebruikers in **groepen** (bijvoorbeeld ACCOUNTS_PAYABLE of PROCUREMENT) en geeft elke groep eigen rechten per documenttype en veld. Een gebruiker erft de rechten van elke groep waartoe hij behoort; verlenen meerdere groepen verschillende niveaus voor dezelfde actie, dan geldt het hoogste. Organisatiebeheerders worden nooit door groepen beperkt.

Typisch gebruik: het team Crediteurenadministratie moet facturen kunnen zien en bewerken maar niet verwijderen, en het inkoopteam mag alleen inkooporders zien. U maakt één groep per team, voegt de gebruikers toe en stelt de machtigingen eenmalig in, in plaats van elke persoon afzonderlijk te configureren.

U opent de pagina onder **Settings → Organization & Access → Groups and Permissions**.


## Groepen en machtigingen activeren/deactiveren

Gebruik de schakelaar bovenaan de pagina om het systeem van groepen en machtigingen in of uit te schakelen. Wanneer het systeem is uitgeschakeld, gebruikt het een eenvoudiger toegangsmodel zonder groepsgebonden beperkingen.

## Groepenlijst

De tabel toont alle geconfigureerde groepen met:

| Kolom | Beschrijving |
|--------|-------------|
| **Groepsnaam** | De naam van de groep. |
| **Groepsbeschrijving** | Een korte beschrijving van het doel van de groep. |
| **Acties** | Menu met opties om de groep te bewerken of te verwijderen. |

Gebruik de zoekbalk **Zoekopdracht** om groepen op naam te vinden. Klik op **+ New** om een nieuwe groep te maken.

## Groepsmachtigingen configureren

Wanneer u een groep selecteert (via het menu Actions → Edit), verschijnt een machtigingentabel waarin u de toegang per documenttype configureert:

| Machtiging | Beschrijving |
|------------|-------------|
| **Weergave** | Machtiging om documenten van dit type te bekijken. |
| **Bijwerken** | Machtiging om documenten van dit type te wijzigen. |
| **Verwijderen** | Machtiging om documenten van dit type te verwijderen. |
| **Eerste goedkeuring** | Machtiging om de eerste goedkeuring uit te voeren. |
| **Tweede goedkeuring** | Machtiging om een tweede goedkeuringsniveau uit te voeren (indien van toepassing). |

Elke rij in de machtigingentabel vertegenwoordigt een documenttype (bijv. Invoice, Credit Note, Delivery Note). Schakel de selectievakjes in of uit om machtigingen aan die groep te verlenen of in te trekken.

## Een groep maken of bewerken

1. Klik in de groepsnavigator op **+ New**. Om een bestaande groep te wijzigen, opent u het menu **⋮** en kiest u **Edit**.
2. Voer een **Group Name** in (verplicht, maximaal 80 tekens) en een optionele **Description**. De naam mag alleen letters, cijfers en onderstrepingstekens bevatten; spaties en speciale tekens zijn niet toegestaan, gebruik dus een naam zoals ACCOUNTS_PAYABLE.
3. Klik op **Save**. De nieuwe groep verschijnt in de navigator.
4. Selecteer de groep en voeg de gebruikers toe in de kaart **Group Members**: kies **Add User**, selecteer de gebruiker en klik op **Save**. De optie **Remove From Other Groups** haalt de gebruiker tegelijkertijd uit alle andere groepen; laat die uit (standaard) als de gebruiker zijn andere groepen moet behouden. De ledenlijst heeft een eigen zoekveld. Om een lid te verwijderen, gebruikt u de verwijderactie in de rij van het lid; die werkt direct.
5. Open **⋮ → Manage Access Control** en stel in wat de groep per documenttype en veld mag doen (zie [Toegangsbeheer](access-control.md)).

Kan een gebruiker een document of actie niet zien die hij wel zou moeten zien, raadpleeg dan [Problemen oplossen](troubleshooting.md).
