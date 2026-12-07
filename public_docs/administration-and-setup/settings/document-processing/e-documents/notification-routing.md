# Notificatierouting

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-nl.png" alt="Notificatieroutes"><figcaption><p>Validatiebevindingen koppelen aan agents</p></figcaption></figure>

Wanneer een binnenkomende e-factuur de validatie niet doorstaat, kan DocBits de leverancier op het probleem wijzen. Met **Notificatierouting** bepaalt u welke notificatie-agent (een AI Workforce-agent die het bericht opstelt) welk soort bevinding afhandelt, zodat bijvoorbeeld problemen met bankgegevens en problemen met het btw-nummer elk een passend bericht krijgen.

Open de pagina via **Settings** → **Document Processing** → **E-Documents** → **Notification Routing**. Ze heeft alleen effect wanneer **Validate incoming e-invoices** is ingeschakeld in de [instellingen van E-documenten](README.md).

Elke blokkerende bevinding activeert precies één agent: die waarvan het bevindingscodeprefix het specifiekst overeenkomt (het langste overeenkomende prefix). Een bevindingscode die met een prefix voor Duitse bedrijfsregels begint, wordt bijvoorbeeld afgehandeld door de route voor **Duitse bedrijfsregels**. Een bevinding die met geen enkele route overeenkomt, gaat naar de standaard leveranciersmelding-agent.

## Notificatieroutes

Kies wie elk type factuurprobleem afhandelt. Alles wat niet vermeld staat, gaat naar de standaardagent:

| Route | Bevindingen die het dekt |
|-------|--------------------------|
| **Colombiaanse bedrijfsregels** | Bevindingen van Colombia-specifieke bedrijfsregels. |
| **Duitse bedrijfsregels** | Bevindingen van Duitsland-specifieke bedrijfsregels. |
| **IBAN- / bankrekeningcontroles** | Bevindingen over betaalgegevens (IBAN-controlegetal, lengte, land). |
| **Btw-nummercontroles** | Bevindingen over het formaat van het btw-nummer. |
| **Al het overige** | De standaardterugval voor alles dat hierboven niet overeenkomt. |

Kies voor elke route de afhandelende agent in de vervolgkeuzelijst. **Geavanceerd (aangepaste coderegels)** maakt routering op een exacte bevindingscode mogelijk wanneer u fijnere controle nodig hebt dan met de bovenstaande routes.

{% hint style="warning" %}
Controleer de toewijzing voordat u haar wijzigt: wijst een route naar de verkeerde agent, dan ontvangen leveranciers een bericht dat niet bij het probleem past.
{% endhint %}

## Beschikbare agents

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-nl.png" alt="Register van beschikbare agents"><figcaption><p>Alleen-lezen register van AI Workforce-agents</p></figcaption></figure>

Het gedeelte **Beschikbare agents** is een alleen-lezen register van de AI Workforce-agents die met uw implementatie worden geleverd, bijvoorbeeld:

| Agent | Doel |
|-------|------|
| **Standaard leveranciersmelding** | Generieke leveranciersmelding-e-mail; de vangnetagent wanneer geen specifiekere agent overeenkomt. |
| **Banking Bot** | Gespecialiseerd sjabloon voor betaalgegevensbevindingen (IBAN/BIC-correcties). |
| **Tax Bot** | Leveranciersmelding specifiek voor het btw-nummer. |
| **Compliance Bot** | Notificatie-agent voor compliancegerelateerde bevindingen. |

Elke agent toont ook de bevindingscodeprefixen die hij standaard afhandelt.
