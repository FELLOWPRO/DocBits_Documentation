# IDM ACL Updater

## Overzicht

Een ACL (Access Control List) in Infor IDM bepaalt wie een document mag zien of ermee mag werken. De module IDM ACL Updater beheert de ACL's van documenten die DocBits naar Infor IDM exporteert. Ze bewaart een koppeling van een Infor-documenttype en de oude ACL-status naar de nieuwe ACL-status, zodat het geëxporteerde document de juiste toegangsrechten krijgt.

Een koppeling kan bijvoorbeeld bepalen dat documenten van een IDM-documenttype met de ACL-status "A" na de export de status "B" krijgen (de waarden zijn illustratief; gebruik de ACL-namen die in uw IDM zijn gedefinieerd).

## Activatie-instructies

Om de ACL-Updater module te activeren, volg je deze stappen:

1. Ga naar **Settings → Document Processing → Module → Document Integration** (zijbalkgroep **Documentverwerking**).
2. Activeer de **IDM ACL Updater** door de bijbehorende schuifregelaar in te schakelen.

Zodra de module is geactiveerd, kun je een **ION Mapping File** selecteren om te gebruiken.

<figure><img src="../../../../.gitbook/assets/IDM-ACL-UPDATER1_nl.png" alt=""><figcaption></figcaption></figure>

### ACL-informatie toevoegen

Om ACL-informatie toe te voegen, klik je op de **Toevoegen** knop. Je kunt vervolgens de volgende details opgeven:

* **IDM Document Type**
* **Current IDM ACL status**
* **New IDM ACL status**

<figure><img src="../../../../.gitbook/assets/IDM-ACL-UPDATER2.png" alt="" width="563"><figcaption></figcaption></figure>

{% hint style="warning" %}
Een onjuiste koppeling geeft geëxporteerde documenten de verkeerde toegangsrechten in Infor IDM. Test een koppeling eerst met een niet-kritiek documenttype.
{% endhint %}

**Gerelateerde handleidingen** · [Module](README.md)
