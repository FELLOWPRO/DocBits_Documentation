# Ernst van regels

Elke validatieregel heeft een ernstniveau. U kunt de ernst van elke regel voor uw organisatie wijzigen, bijvoorbeeld om een kleine opmaakkwestie van een goede leverancier te tolereren. Deze pagina hoort bij [Validatie van elektronische facturen](./). Alleen organisatiebeheerders kunnen de ernst wijzigen.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207-nl.png" alt="De kaart Wat betekenen deze ernstgraden? gevolgd door de regeltabel met filters, de link om aanpassingen te resetten en de keuzelijst Ernst per regel"><figcaption><p>De uitleg van de ernstniveaus en de regeltabel met de keuzelijst Ernst per regel.</p></figcaption></figure>

## De regeltabel

De regeltabel onderaan het tabblad **Regels en beleid** somt elke validatieregel op (meer dan 1.600). Beperk haar met de filters:

| Filter | Gebruik |
| --- | --- |
| **Laag** | De groep controles waartoe een regel behoort, bijvoorbeeld _PDF format L0_. |
| **Profiel** | Het e-factuurprofiel waarop de regel van toepassing is. |
| **Versie** | De versie van de standaard waarop de regel van toepassing is. |
| **Zoekcode of veld** | Zoek een regel op zijn code of op het factuurveld dat hij controleert. |

Elke rij toont **Laag**, **Code**, **Profiel**, **Versie**, **Veld** en de **Ernst**. Open de pijl **Details** aan het begin van de rij om te lezen wat de regel controleert.

## Een ernst wijzigen

Selecteer een nieuwe waarde in de vervolgkeuzelijst **Ernst** van de regel. De opties zijn **Fatale fout**, **Fout**, **Waarschuwing** en **Informatie**. Onder de vervolgkeuzelijst toont de tabel de **Default**-ernst van de regel, zodat u altijd ziet waar u naar terugkeert.

* **Doel:** de strengheid van afzonderlijke regels afstemmen op uw proces en uw leveranciers.
* **Effect:** de wijziging geldt alleen voor uw organisatie en voor nieuwe controles. Verlaagt u een regel bijvoorbeeld van **Fout** naar **Waarschuwing**, dan stopt een bevinding van die regel het document niet meer; ze verschijnt alleen in het validatierapport. Reeds opgeslagen rapporten blijven ongewijzigd.
* **Minimumniveau:** sommige regels kunnen niet lager dan **Fatale fout** of **Fout**. De tabel toont dan de hint "Minimumniveau Fatale fout: een lager niveau zou betekenen dat een niet-gecontroleerd document als geldig wordt beschouwd." Deze regels stoppen de controle zelf; een lager niveau zou een niet gecontroleerd document laten doorgaan.
* **Standaard:** de ernstniveaus die de standaarden definiëren. Elke gewijzigde regel wordt vastgelegd in het [wijzigingslogboek](validation-change-log.md).

## Terugzetten

De rode link **Alle regelaanpassingen resetten (n)** boven de tabel zet elke gewijzigde regel terug naar de standaardwaarde. `n` is het aantal regels dat u hebt gewijzigd. Gebruik haar als de instellingen onoverzichtelijk zijn geworden. Verwijderde aanpassingen verschijnen in het [wijzigingslogboek](validation-change-log.md) met de actie **Override verwijderd**.

{% hint style="warning" %}
Verlaag een regel alleen als u zeker weet dat de bevinding voor uw proces onschuldig is. De regels komen uit de officiële standaarden. Als u de ernst van een regel verlaagt, worden facturen die de standaard schenden toch geaccepteerd; dat kan van belang zijn als de factuur juridisch geldig moet zijn, bijvoorbeeld voor fiscale doeleinden.
{% endhint %}

## Betekenis van de ernstniveaus

De betekenis van **Fatale fout**, **Fout**, **Waarschuwing** en **Informatie** staat op [Validatie-instellingen en geaccepteerde versies](validation-setup.md#ernstniveaus) en in de kaart **Wat betekenen deze ernstgraden?** op de pagina. Een gewijzigde ernst ziet u ook in het [validatierapport](validation-report.md) in de kolom **Your organisation**.

De wizard behoudt de handmatig ingestelde ernstniveaus. Controleer de versies, profielen, blokkering en meldingen voordat u opslaat. Eerdere rapporten blijven ongewijzigd. [Validatie-instellingen en geaccepteerde versies](validation-setup.md)
