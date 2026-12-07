# Nieuwe velden met toeslagen

Sommige bedragen op een document zijn geen gewone factuurregels, zoals vracht, een brandstoftoeslag of een extra vergoeding. DocBits kan ze in een **eigen veld** vastleggen en dat veld koppelen aan een **kostenelement**, zodat het bedrag als de juiste toeslag in uw ERP aankomt in plaats van als generieke regel.

Deze pagina laat zien hoe u zo'n veld aan een documenttype toevoegt. Velden in het algemeen worden beschreven onder [Velden](README.md) en [Velden toevoegen en bewerken](adding-and-editing-fields.md).

## Stap 1 — Open de veldinstellingen van het documenttype

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Klik op de kaart van het documenttype op **Fields**.

De pagina **Field Settings** van dat documenttype opent. Bovenaan staan de schuifregelaars **OCR** en **MATCH SCORE** en **Restore defaults**, en daaronder de velden, gegroepeerd naar onderdeel van het document: *Invoice details*, *Payment details*, *Purchase order* enzovoort. Elke groep heeft een eigen knop **Create field**.

<figure><img src="../../../../../.gitbook/assets/field-settings-overview.png" alt="De pagina Field Settings van een documenttype"><figcaption><p>De veldgroepen van een documenttype, elk met een eigen knop Create field</p></figcaption></figure>

Elke rij is één veld. Naast de veldnaam vindt u de schakelaars **REQUIRED**, **Read Only**, **Hidden** en **FORCE VALIDATION**, de keuze **Use AI** en de drempels **OCR** en **MATCH SCORE**.

## Stap 2 — Maak het veld aan en schakel de toeslag in

1. Klik op **Create field** in de groep waartoe het nieuwe veld behoort, bijvoorbeeld *Invoice details*.
2. Voer in de dialoog **Document field details** de **Name** in: de technische naam van het veld. Deze moet met een letter beginnen, mag alleen letters, cijfers en underscores bevatten (maximaal 64 tekens), moet uniek zijn en kan later niet worden gewijzigd.
3. Voer de **Title** in: de naam die gebruikers in de interface zien.
4. Kies het gegevenstype onder **Select field type**. Ook dit kan niet worden gewijzigd nadat het veld is aangemaakt.
5. Vink **Enable charges element** aan. De keuzelijst **Please select costing mapping** verschijnt.
6. Kies het toeslagtype waartoe het bedrag behoort. De kostenkoppeling is vereist wanneer het toeslagelement is aangevinkt.

<figure><img src="../../../../../.gitbook/assets/field-charges-dialog.png" alt="De dialoog Document field details met Enable charges element aangevinkt"><figcaption><p>Het aanvinken van Enable charges element opent de keuzelijst voor de kostenkoppeling</p></figcaption></figure>

{% hint style="info" %}
De lijst met kostenelementen maakt geen deel uit van de veldinstellingen: ze komt uit uw stamgegevens en wordt alleen gevuld wanneer tabelextractie voor kostenelementen voor uw organisatie is ingeschakeld. De toeslagen die u wilt koppelen, moeten zijn geconfigureerd voordat u het veld aanmaakt: zie [Tabelextractie voor kostenelement](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Stap 3 — Opslaan

1. Klik in de dialoog op **Save**. Het veld wordt direct aangemaakt en verschijnt in zijn groep; **Back** sluit de dialoog zonder het aan te maken.
2. **Save Settings** is alleen nodig voor latere wijzigingen in de veldrijen.

Vanaf nu wordt het veld met het document geëxtraheerd en draagt het zijn toeslagtype.

## Effect en beperkingen

* Het bedrag van het veld wordt doorgegeven met het toeslagtype dat u hebt gekozen, in plaats van als generieke regel. De kostenelementen komen uit uw stamgegevens; is de keuzelijst leeg, configureer ze dan eerst (zie de hint hierboven).
* Naam en gegevenstype kunnen daarna niet meer worden gewijzigd. Kies de kostenkoppeling zorgvuldig wanneer u het veld aanmaakt.

Het bewerken van velden, groepen, zoeken, **OCR** en **MATCH SCORE** per veld en **Master Data Settings** worden beschreven in [Velden](README.md) en [Velden toevoegen en bewerken](adding-and-editing-fields.md).
