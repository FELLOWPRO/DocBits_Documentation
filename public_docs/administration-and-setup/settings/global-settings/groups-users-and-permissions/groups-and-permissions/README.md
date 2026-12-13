# Groepen en machtigingen

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Zelfstudie Groepen en machtigingen: gebruikersrollen en toegangsrechten instellen en uw werkruimte beveiligen
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-nl.png" alt="Details van de geselecteerde groep; persoonsgegevens zijn afgeschermd."><figcaption><p>Details van de geselecteerde groep; persoonsgegevens zijn afgeschermd.</p></figcaption></figure>

Groepen en machtigingen bepalen wat gebruikers in DocBits mogen doen en welke documenten ze mogen zien. U verzamelt gebruikers in **groepen** (bijvoorbeeld ACCOUNTS_PAYABLE of PROCUREMENT) en geeft elke groep eigen rechten per documenttype en veld. Een gebruiker erft de rechten van elke groep waartoe hij behoort; verlenen meerdere groepen verschillende niveaus voor dezelfde actie, dan geldt het hoogste. Organisatiebeheerders worden nooit door groepen beperkt.

Typisch gebruik: het team Crediteurenadministratie moet facturen kunnen zien en bewerken maar niet verwijderen, en het inkoopteam mag alleen inkooporders zien. U maakt één groep per team, voegt de gebruikers toe en stelt de machtigingen eenmalig in, in plaats van elke persoon afzonderlijk te configureren.

U opent de pagina onder **Settings → Organization & Access → Groups and Permissions**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Zelfstudie Groepen en machtigingen: gebruikersrollen en toegangsrechten instellen en uw werkruimte beveiligen
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-nl.png" alt="Pagina Groepen en machtigingen met links de groepsnavigator en rechts de details van de geselecteerde groep"><figcaption><p>De groepsnavigator (links) en de details van de geselecteerde groep (rechts).</p></figcaption></figure>

## Het systeem in- of uitschakelen

De schakelaar **Activate/de-activate Groups & Permissions** bovenaan de pagina schakelt het hele groepsgebaseerde systeem in of uit. De schakelaar slaat direct op; er is geen knop **Save**. Zolang hij uit staat, wordt de groepenlijst niet getoond, blijven de groepsinstellingen opgeslagen maar worden ze niet toegepast en krijgen alle gebruikers volledige toegang. Wat er verandert en wat de risico's van uitschakelen zijn, staat beschreven in [Machtigingen activeren](activating-permissions.md).

## De groepsnavigator

De pagina is verdeeld in twee vlakken. Het linkervlak is de groepsnavigator:

| Element | Beschrijving |
|---------|-------------|
| **Search Group** | Filtert de lijst met groepen tijdens het typen op naam en beschrijving. |
| **+ New** | Maakt een nieuwe groep. Zie [Een groep maken of bewerken](#een-groep-maken-of-bewerken). |
| **Groepsitem** | Selecteert de groep en opent de details ervan in het rechtervlak. Zolang er geen groep is geselecteerd, toont het rechtervlak *Select a group to view details*. |

Elk groepsitem heeft een menu **⋮** (meer acties). Het detailvlak rechts biedt dezelfde acties als pictogramknoppen (bewerken, toegangsbeheer beheren, verwijderen) en een sluitknop.

| Actie | Beschrijving |
|--------|-------------|
| **Edit** | Wijzig de naam en de beschrijving van de groep. |
| **Manage Access Control** | Opent de machtigingenmatrix van de groep, waar machtigingen per documenttype en veld worden ingesteld. Zie [Toegangsbeheer](access-control.md). |
| **Delete** | Verwijdert de groep na een bevestiging. |

## Een groep maken of bewerken

1. Klik in de groepsnavigator op **+ New**. Om een bestaande groep te wijzigen, opent u het menu **⋮** en kiest u **Edit**.
2. Voer een **Group Name** in (verplicht, maximaal 80 tekens) en een optionele **Description**. De naam mag alleen letters, cijfers en onderstrepingstekens bevatten; spaties en speciale tekens zijn niet toegestaan, gebruik dus een naam zoals ACCOUNTS_PAYABLE.

   <figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207-nl.png" alt="Venster Nieuwe groep maken met een groepsnaam met een spatie en een uitroepteken en de melding Spaties en speciale tekens zijn niet toegestaan"><figcaption><p>De groepsnaam accepteert alleen letters, cijfers en onderstrepingstekens. Al het andere wordt geweigerd met een melding.</p></figcaption></figure>

3. Klik op **Save**. De nieuwe groep verschijnt in de navigator.
4. Selecteer de groep en voeg de gebruikers toe in de kaart **Group Members**: kies **Add User**, selecteer de gebruiker en klik op **Save**. De optie **Remove From Other Groups** haalt de gebruiker tegelijkertijd uit alle andere groepen; laat die uit (standaard) als de gebruiker zijn andere groepen moet behouden. De ledenlijst heeft een eigen zoekveld. Om een lid te verwijderen, gebruikt u de verwijderactie in de rij van het lid; die werkt direct.

   <figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207-nl.png" alt="Venster Gebruiker toevoegen voor een groep met het veld Selecteer gebruiker en de optie Verwijderen uit andere groepen"><figcaption><p>Een gebruiker aan een groep toevoegen. De optie **Remove From Other Groups** staat standaard op **Nee**.</p></figcaption></figure>

5. Open **⋮ → Manage Access Control** en stel in wat de groep per documenttype en veld mag doen (zie [Toegangsbeheer](access-control.md)).

Kan een gebruiker een document of actie niet zien die hij wel zou moeten zien, raadpleeg dan [Problemen oplossen](troubleshooting.md).

## Menu Tab Access

Beheerders zien in het detailvlak van de groep een sectie **Menu tabs**. Deze bepaalt welke menutabs de leden van deze groep mogen zien:

* Vink een tab aan om die aan deze groep toe te kennen.
* Wis het vinkje van een tab om die bij deze groep weg te nemen.
* Elke klik wordt direct opgeslagen; een korte melding bevestigt dit.

Elke groep wordt afzonderlijk geconfigureerd, dus twee groepen kunnen verschillende menutabs zien. De lijst bevat alleen tabs die een beheerder aan een groep mag geven, momenteel het **Analytics dashboard**.

{% hint style="info" %}
**Leeg = alleen organisatiebeheerders.** Als voor een groep geen tab is aangevinkt, zien de leden van die groep geen van de afgeschermde tabs; alleen organisatiebeheerders houden er toegang toe.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/settings-roles-menu-tabs-en-20261010.png" alt="Groepsdetails met de sectie Menu tabs"><figcaption><p><em>Afbeelding · Engels</em> — Als u een groep selecteert, openen de details ervan, inclusief de sectie <strong>Menu tabs</strong>.</p></figcaption></figure>
