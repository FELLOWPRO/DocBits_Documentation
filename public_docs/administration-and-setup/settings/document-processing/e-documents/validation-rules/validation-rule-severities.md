# Ernst van regels

> Sommige interfaceteksten zijn in deze versie nog Engels of onjuist vertaald. De handleiding legt de betekenis uit; de schermafbeeldingen tonen de ongewijzigde interface.

Elke validatieregel heeft een ernstniveau. U kunt de ernst van elke regel voor uw organisatie wijzigen. Deze pagina hoort bij [Validatie van elektronische facturen](./). Alleen organisatiebeheerders kunnen de ernst wijzigen.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-nl.png" alt="Regeltabel met de werkelijke interfacelabels. Sommige interfaceteksten zijn in deze versie nog Engels of onjuist vertaald. De handleiding legt de betekenis uit; de schermafbeeldingen tonen de ongewijzigde interface."><figcaption><p>Regeltabel met de werkelijke interfacelabels. Sommige interfaceteksten zijn in deze versie nog Engels of onjuist vertaald. De handleiding legt de betekenis uit; de schermafbeeldingen tonen de ongewijzigde interface.</p></figcaption></figure>

De regeltabel somt elke validatieregel op. Filter op **Layer** (de controlegroep waartoe een regel behoort), **Profile** (het e-factuurprofiel) of **Version**, of zoek op code of veld. Voor elke regel kunt u de **Severity** in de vervolgkeuzelijst overschrijven om ze af te stemmen op het beleid van uw organisatie. Verlaagt u een regel bijvoorbeeld van `ERROR` naar `WARNING`, dan stopt een bevinding van die regel het document niet meer; ze verschijnt alleen in het validatierapport.

De betekenis van **FATAL**, **ERROR**, **WARNING** en **INFO** staat op [Validatie-instellingen en geaccepteerde versies](validation-setup.md#geaccepteerde-profielen-en-het-ernstmodel). Een gewijzigde ernst ziet u ook in het [validatierapport](validation-report.md) in de kolom **Your organisation**.

{% hint style="warning" %}
Verlaag een regel alleen als u zeker weet dat de bevinding voor uw proces onschuldig is. De regels komen uit de officiële standaarden. Als u de ernst van een regel verlaagt, worden facturen die de standaard schenden toch geaccepteerd; dat kan van belang zijn als de factuur juridisch geldig moet zijn, bijvoorbeeld voor fiscale doeleinden.
{% endhint %}

De ernstniveaus die de standaarden definiëren, zijn de standaardwaarden. De overschrijvingen die u instelt, gelden alleen voor uw organisatie en elke wijziging wordt vastgelegd in het [wijzigingslogboek](validation-change-log.md).
