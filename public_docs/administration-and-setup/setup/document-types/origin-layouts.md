# Lay-outs per oorsprong

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits Origin-instelling uitgelegd: Landstandaarden voor datum- en nummerformaten
{% endembed %}

DocBits blinkt uit in het aanpassen van documentlay-outs op basis van hun geografische oorsprong, terwijl elementen zoals valutaformaten worden gestandaardiseerd op basis van de browserinstellingen van de gebruiker. Laten we verkennen hoe u de Layout Builder kunt gebruiken om lay-outs aan te passen voor verschillende oorsprongen, zoals de VS en Duitsland.

{% hint style="info" %}
Deze pagina beschrijft de op oorsprong gebaseerde builder. Hij wordt gebruikt voor documenttypen waarvoor **Manage Layouts** is uitgeschakeld: de koppeling **Layouts** op de kaart van het documenttype opent **Layouts & Selection Rules** en de lay-outs openen in deze builder, met links boven een oorsprongselector. Is **Manage Layouts** ingeschakeld, dan kiezen selectieregels de lay-out en is de oorsprong slechts één voorwaarde onder vele; zie [Lay-outselectieregels](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md).
{% endhint %}

<figure><img src="../../../.gitbook/assets/s150-origin_layout_1-nl.png" alt="Lay-outbouwer met Nederlandstalige bediening."><figcaption><p>Lay-outbouwer met Nederlandstalige bediening.</p></figcaption></figure>

## **Begrijpen van op oorsprong gebaseerde aanpassing**

* Valuta- en formaatstandaardisatie: Ongeacht de valuta of het formaat van het originele document, converteert DocBits deze elementen naar een gestandaardiseerd ISO-formaat op de server, in overeenstemming met de browserinstellingen van de gebruiker.
* Geografische lay-outaanpassing: Het systeem maakt aanpassing van documentlay-outs mogelijk op basis van hun geografische oorsprong. Dit betekent dat u specifieke velden en formaten kunt definiëren voor documenten uit verschillende landen.

## **Voorbeeld: VS vs. Duitsland Lay-outs**

* VS-lay-out: Voor een Amerikaanse factuur kunt u velden voor stadsbelasting (city tax) opnemen, in overeenstemming met de gangbare belastingstructuur in de VS.
* Duitsland-lay-out: Daarentegen kan een Duitse factuurlay-out het veld voor stadsbelasting weglaten, aangezien dit geen standaardheffing is in Duitsland.

## **Gebruik van de Layout Builder**

* Origin Layout selecteren: Kies in de Layout Builder de oorsprong in de selector linksboven. Dit laadt de lay-out van die oorsprong; is er nog geen, dan maakt DocBits haar aan. DocBits vraagt eerst om bevestiging als u niet-opgeslagen wijzigingen hebt.
* Velden aanpassen: Pas de lay-out aan door velden toe te voegen of te verwijderen. Neem bijvoorbeeld 'City Tax' op voor een VS-lay-out.
* Toepassen en testen: Pas na aanpassing de lay-out toe op uw documenten en test om nauwkeurigheid te garanderen.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/origin_layout_2.svg)

## **Tips voor effectieve aanpassing**

* Regionale verschillen begrijpen: Maak uzelf vertrouwd met de belasting- en formaatsnuances van verschillende regio's.
* Consistente updates: Werk uw lay-outs regelmatig bij om eventuele wijzigingen in regionale regelgeving weer te geven.
* Gebruikersfeedback: Gebruik feedback van gebruikers in verschillende regio's om lay-outs verder te verfijnen.

## Standaardlay-out toepassen op meerdere Origins

Wanneer u de standaardlay-out op meerdere oorsprongen wilt toepassen, selecteert u het pictogram **Apply Default layout to Origins** in de kop van de builder.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_3-nl.png" alt="Bronselectie; geconfigureerde bronnamen blijven ongewijzigd."><figcaption><p>Bronselectie; geconfigureerde bronnamen blijven ongewijzigd.</p></figcaption></figure>

Er verschijnt een pop-up waarin u de oorsprongen kunt selecteren waarop u de standaardlay-out wilt toepassen. U kunt **Alles selecteren** of **Alles deselecteren** gebruiken om uw selectie snel te beheren. De pop-up toont het aantal momenteel geselecteerde oorsprongen.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_4-nl.png" alt="Venster om de standaardlay-out op bronnen toe te passen. De knop Solliciteer bij betekent hier de lay-out toepassen."><figcaption><p>Venster om de standaardlay-out op bronnen toe te passen. De knop Solliciteer bij betekent hier de lay-out toepassen.</p></figcaption></figure>

Nadat u uw selectie hebt gemaakt, klikt u op **Toepassen op oorsprongen**. Een succesbericht bevestigt dat de oorsprongen zijn bijgewerkt.
