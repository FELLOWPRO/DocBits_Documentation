# Toegangscontrole

## Overzicht

Toegangscontrole bepaalt voor één enkele **groep** (rol) precies wat haar leden mogen doen — zowel op **documenttype-niveau** (welke documenttypen ze zien en welke acties ze mogen uitvoeren) als op **veldniveau** (welke afzonderlijke velden ze mogen lezen of bewerken).

Machtigingen worden altijd **per groep** geëvalueerd. Een gebruiker erft de machtigingen van elke groep waartoe hij behoort; stellen meerdere groepen verschillende niveaus in voor dezelfde actie, dan geldt de **hoogste** machtiging.

{% hint style="info" %}
Toegangscontrole wordt alleen toegepast wanneer het systeem **Groepen & Machtigingen** is ingeschakeld (zie [Machtigingen activeren](activating-permissions.md)). **Beheerders omzeilen Toegangscontrole altijd** en kunnen alles zien en doen, ongeacht de instellingen op deze pagina. Kan een gebruiker iets niet zien of doen terwijl dat wel zou moeten, zie dan [Problemen oplossen](troubleshooting.md).
{% endhint %}

Elke groep kan worden geconfigureerd voor:

* **Documenttoegang** — of de groep een documenttype mag gebruiken.
* **Actiemachtigingen** — welke acties (weergeven in lijst, bekijken, bewerken, verwijderen, bulkupdate, goedkeuren) de groep mag uitvoeren en *voor welke documenten*.
* **Veldmachtigingen** — of elk afzonderlijk veld van een documenttype bewerkbaar, alleen-lezen of verborgen is.

## Activering

Toegangscontrole maakt deel uit van het systeem Groepen & Machtigingen. Schakel het in met de schakelaar **Activate/de-activate Groups & Permissions** bovenaan **Settings → Organization & Access → Groups and Permissions**. Er is geen tweede schakelaar voor. Zie [Machtigingen activeren](activating-permissions.md).

## De Toegangscontrole van een groep openen

1. Open **Settings → Organization & Access → Groups and Permissions**.
2. Open in de groepsnavigator het menu **⋮** van de groep die u wilt configureren, zoals PROCUREMENT\_DIRECTOR.
3. Selecteer **Manage Access Control**.

<figure><img src="../../../../../.gitbook/assets/access_control_open_menu.png" alt="Het rijmenu van een groep openen en Toegangscontrole beheren kiezen"><figcaption><p>Open op de pagina 'Groepen en Machtigingen' het <strong>⋮</strong>-menu van een groep en kies <strong>Toegangscontrole beheren</strong>.</p></figcaption></figure>

## De pagina Toegangscontrole

De pagina toont de groepsnaam als kop, een pijl terug naar **Groups and Permissions** en een knop **Save** voor de matrix.

## Hoe een machtiging wordt geëvalueerd

Wanneer een gebruiker iets met een document probeert te doen, controleert DocBits, in volgorde:

1. **Is het systeem Groepen & Machtigingen ingeschakeld en is de gebruiker geen beheerder?** Indien uit, of de gebruiker is beheerder → volledige toegang.
2. **Is het documenttype ingeschakeld voor een van de groepen van de gebruiker?** Indien uitgeschakeld → de gebruiker kan dat documenttype niet zien of gebruiken.
3. **Welk toegangsbereik is ingesteld voor de actie?** (bijvoorbeeld *Bewerken = Owner*). Het bereik wordt vergeleken met de relatie van de gebruiker tot *dit specifieke document* — is hij de eigenaar, de toegewezene, beide of geen van beide?
4. **Welke veldmachtiging geldt?** Zelfs wanneer een gebruiker een document mag openen, kunnen afzonderlijke velden nog steeds verborgen of vergrendeld zijn.

## Machtigingen op documenttype-niveau

Elke rij van de matrix is een documenttype (Invoice, Credit Note, Purchase Order, …).

De kolom **Access** toont een badge, **ENABLED** of **Disabled**, waarop u klikt om te schakelen. Schakel hem uit en de groep kan dat documenttype helemaal niet gebruiken — het verdwijnt uit hun dashboard en de rij wordt grijs weergegeven. Schakel hem in en de zeven actiekolommen worden bewerkbaar. Nieuwe of nog niet geconfigureerde documenttypen beginnen als Disabled met **No Access**. Elke kolomkop heeft een (i)-tooltip die de actie toelicht.

<figure><img src="../../../../../.gitbook/assets/access-control-column-tooltip-20261207-nl.png" alt="Toegangscontrolematrix met de tooltip van de kolomkop Bewerking geopend"><figcaption><p>Beweeg de muis over het (i) naast een kolomkop om te lezen wat de actie regelt.</p></figcaption></figure>

| Actie | Bepaalt of de groep kan… |
|-------|--------------------------|
| **Lijst** | het documenttype in de dashboardlijst zien. |
| **Bekijken** | een document openen en de details bekijken. |
| **Edit** | veldwaarden van een document wijzigen. |
| **Delete** | een document verwijderen. |
| **Bulkupdate** | meerdere documenten tegelijk bijwerken. |
| **First Approval** | de goedkeuring van het eerste niveau verlenen. |
| **Second Approval** | de goedkeuring van het tweede niveau verlenen. |

### Toegangsbereiken

Elke actiekolom is een vervolgkeuzelijst. De gekozen waarde beantwoordt de vraag *'voor welke documenten mag de groep dit doen?'*. De namen van de bereiken verschijnen in het Engels in de interface:

| Bereik | Wie is toegestaan | Effect op een document |
|--------|-------------------|------------------------|
| **No Access** | Niemand in de groep. | De actie is geblokkeerd voor iedereen in de groep — de knop is verborgen of uitgeschakeld. |
| **Everyone** | Elk lid van de groep. | Elk groepslid kan de actie uitvoeren op **elk** document van dit type. |
| **Owner** | Alleen de gebruiker die het document heeft **aangemaakt / geüpload**. | De actie werkt alleen op documenten die de gebruiker zelf heeft geüpload. |
| **Assignee** | Alleen de gebruiker (of groep) aan wie het document is **toegewezen**. | De actie werkt alleen op documenten die zijn toegewezen aan de gebruiker of een groep waartoe hij behoort. |
| **Owner & Assignee** | De eigenaar **of** de toegewezene. | De actie werkt als de gebruiker *ofwel* de uploader *ofwel* de toegewezene is. |

{% hint style="info" %}
**Owner** en **Assignee** hangen af van de *relatie tussen de gebruiker en elk afzonderlijk document*, dus twee leden van dezelfde groep kunnen verschillende rechten hebben op dezelfde factuur — zie het uitgewerkte voorbeeld hieronder.
{% endhint %}

De laatste rij, **Unclassified**, betreft documenten die nog geen documenttype hebben. Ze is altijd ingeschakeld, biedt alleen **Everyone** en **Owner** (standaard **Owner**) en heeft geen goedkeuringskolommen.

<figure><img src="../../../../../.gitbook/assets/access-control-unclassified-20261207-nl.png" alt="Onderkant van de toegangscontrolematrix met de rij Niet geclassificeerd, die is ingeschakeld en in vijf kolommen alleen het bereik Eigenaar biedt"><figcaption><p>De rij **Unclassified** (in de interface **Niet geclassificeerd**) aan het einde van de matrix.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/access_control_matrix.png" alt="Toegangscontrolematrix van een groep"><figcaption><p>De matrix met machtigingen per documenttype. Hier is het type <strong>Invoice</strong> ingeschakeld en hebben de acties verschillende toegangsbereiken; de andere typen zijn uitgeschakeld.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/access_control_scope_dropdown.png" alt="Vervolgkeuzelijst toegangsbereiken"><figcaption><p>Elke actiekolom biedt dezelfde vijf toegangsbereiken.</p></figcaption></figure>

### Goedkeuring vereist ook Bewerken

Het goedkeuren van een document veroorzaakt op de achtergrond **twee acties**: DocBits **slaat** eerst het document op en zet het daarna op de goedgekeurde status. De opslagstap vereist de machtiging **Edit**, dus de twee machtigingen zijn gekoppeld.

Een gebruiker die alleen **First Approval** of **Second Approval** krijgt — maar *niet* **Edit** — kan bij de opslagstap een machtigingsfout krijgen en het document mogelijk niet goedkeuren.

{% hint style="warning" %}
Telkens wanneer u **First Approval** of **Second Approval** verleent, verleen dan ook **Edit** (en **Bekijken**) voor hetzelfde documenttype. Een goedkeuringsmachtiging op zichzelf is niet voldoende.
{% endhint %}

## Machtigingen op veldniveau

Klik op de naam van een ingeschakeld documenttype om eronder het paneel **Veldmachtigingen** te openen. Het paneel heeft een eigen knop **Save** en een knop **Close**; de knop **Save** bovenaan de pagina slaat alleen de bovenstaande matrix op, dus sla beide op als u beide hebt gewijzigd. Velden staan standaard op **Lezen/Schrijven**. Velden zijn georganiseerd in tabbladen (bijvoorbeeld *Table Columns*, *Factuurgegevens*, *Betalingsgegevens*, *Belastingen en bedragen*). Elk veld heeft zijn eigen toegangsniveau:

| Niveau | Effect op het veld |
|--------|--------------------|
| **Lezen/Schrijven** | Het veld is zichtbaar **en** bewerkbaar. |
| **Read Only** | Het veld is zichtbaar maar **kan niet worden bewerkt** (grijs). |
| **Goedkeuring** | Het veld is gemarkeerd als onderworpen aan goedkeuring. |
| **Geen toegang** | Het veld is **volledig verborgen** — de gebruiker ziet het nooit. |

{% hint style="info" %}
Veldregels gelden gelijk voor **alle** leden van de groep — ze hangen niet af van eigenaar/toegewezene. Gebruik ze om gevoelige velden (bijvoorbeeld een korting of een totaalbedrag) voor een hele groep te verbergen of te vergrendelen.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/access_control_field_permissions.png" alt="Paneel Veldmachtigingen"><figcaption><p>Het paneel 'Veldmachtigingen' voor het type Invoice. <code>CUSTOMER_DISCOUNT</code> is verborgen (Geen toegang) terwijl de andere velden op Lezen/Schrijven blijven.</p></figcaption></figure>

## Uitgewerkt voorbeeld: wat Toegangscontrole doet bij een echte factuur

Stel dat u een groep **AP_CLERK** aanmaakt voor uw crediteurenadministratie en het documenttype **Invoice** als volgt configureert:

**Documenttype-machtigingen voor Invoice**

| Actie | Bereik |
|-------|--------|
| Ingeschakeld | Aan |
| Lijst | Everyone |
| Bekijken | Everyone |
| Bewerken | Owner & Assignee |
| Verwijderen | No Access |
| Bulkupdate | No Access |
| Eerste Goedkeuring | Assignee |
| Tweede Goedkeuring | No Access |

**Veldmachtigingen voor Invoice**

| Veld | Niveau |
|------|--------|
| `TOTAL_AMOUNT` | Alleen-lezen |
| `CUSTOMER_DISCOUNT` | Geen toegang |
| *(alle andere velden)* | Lezen/Schrijven |

Volg nu één concreet document — de factuur **INV-4711**, die **Maria heeft geüpload** en die is **toegewezen aan Maria**. Zowel Maria als haar collega Tom zitten in de groep **AP_CLERK**.

**Maria (eigenaar *en* toegewezene van INV-4711):**

* Ziet INV-4711 in de dashboardlijst *(Lijst = Everyone)*.
* Opent het *(Bekijken = Everyone)*.
* Bewerkt de leveranciersnaam en regels *(Bewerken = Owner & Assignee — zij is de eigenaar)*.
* Ziet `TOTAL_AMOUNT`, maar het veld is grijs en ze kan het niet wijzigen *(Alleen-lezen)*.
* Ziet het veld `CUSTOMER_DISCOUNT` nooit *(Geen toegang)*.
* De knop **Delete** is verborgen *(Verwijderen = No Access — niemand in de groep mag verwijderen)*.
* Kan de **eerste goedkeuring** verlenen *(Eerste Goedkeuring = Assignee — zij is de toegewezene)*.

**Tom (zelfde groep, maar heeft INV-4711 *niet* geüpload en het is *niet* aan hem toegewezen):**

* Ziet het in de lijst en opent het *(Lijst en Bekijken = Everyone)*.
* Kan niets bewerken — het document opent **alleen-lezen** *(Bewerken = Owner & Assignee — Tom is geen van beide)*.
* Ziet exact dezelfde veldzichtbaarheid als Maria: `TOTAL_AMOUNT` vergrendeld, `CUSTOMER_DISCOUNT` verborgen *(veldregels gelden voor de hele groep)*.
* Kan de eerste goedkeuring niet verlenen *(Eerste Goedkeuring = Assignee — niet Tom)*.
* Kan niet verwijderen *(No Access)*.

**Wat dit voorbeeld laat zien**

* **Everyone** opent een document voor alle groepsleden; **Owner / Assignee** beperkt een actie tot de personen die met dat specifieke document verbonden zijn.
* **No Access** verwijdert een actie (Verwijderen) of verbergt een veld (`CUSTOMER_DISCOUNT`) voor de hele groep.
* **Read Only** houdt een veld zichtbaar ter referentie (`TOTAL_AMOUNT`) maar voorkomt wijzigingen.
* Twee personen in **dezelfde groep** kunnen **verschillende rechten op dezelfde factuur** hebben, puur door wie hem heeft geüpload en aan wie hij is toegewezen.

**Welke groep ziet facturen?** · [Verbindingen en rechten](../../../../../practice/50-cases.md#set-4)
