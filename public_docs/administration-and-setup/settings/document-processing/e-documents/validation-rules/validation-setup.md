# Validatie-instellingen en geaccepteerde versies

Op deze pagina leest u over de installatiewizard, de geaccepteerde XRechnung-versies en de geaccepteerde ZUGFeRD- / Factur-X-profielen van de pagina [Validatie van elektronische facturen](./) (**Instellingen → Documentverwerking → E-documenten → Validatie van elektronische facturen**, tabblad **Regels en beleid**). Alleen organisatiebeheerders kunnen deze instellingen wijzigen.

Met deze kaarten bepaalt u **welke e-facturen u überhaupt accepteert** en **hoe streng DocBits ze beoordeelt**. Door dit één keer, aan het begin, te doen voorkomt u beide uitersten: facturen afwijzen van leveranciers die u wilt behouden, of facturen doorlaten die uw proces niet aankan.

## Validatie-instellingen

De kaart **Validatie-instellingen** toont uw huidige validatieprofiel en de status ervan (bijvoorbeeld **Opgeslagen** en _B2G — Overheidscurator_). Klik op **Antwoorden bewerken** om de installatiewizard te starten. De wizard heeft twee stappen: **Instellen** en **Beoordeling**.

In de stap **Instellen** kiest u een van vijf snelprofielen:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-nl.png" alt="Stap 1 Instellen van de validatiewizard met de vijf snelprofielen"><figcaption><p>Stap 1 van de wizard: de vijf snelprofielen.</p></figcaption></figure>

| Snelprofiel | Zakelijke situatie | Wat het instelt |
| --- | --- | --- |
| **B2G — Overheidscurator** | U ontvangt XRechnung-facturen als Duitse overheidsinstantie. | Strengste controles, accepteert XRechnung-versies 2.2 en nieuwer en alleen het profiel XRECHNUNG, blokkeert ongeldige facturen en meldt dit aan de leverancier. |
| **B2B binnenlands — Standaard Duitse B2B** (**Standaard**) | Gewone zakelijke facturen (B2B) in Duitsland. | Standaard ernstniveaus (KoSIT-standaard), accepteert XRechnung 2.x en nieuwer en de profielen die aan EN 16931 voldoen, blokkeert niet. |
| **B2B EU grensoverschrijdend** | Facturen van leveranciers in andere EU-landen. | Strengere identificatie- en belastingcontroles, soepelere bankcontroles (niet-Duitse IBAN's), blokkeert niet. |
| **Migratie / Testen** | U begint met e-facturen en wilt dat leveranciers zich aanpassen zonder dat u facturen kwijtraakt. | Elke overtreding is alleen een waarschuwing, er wordt niets geblokkeerd. |
| **Op maat — beantwoord gedetailleerde vragen** | Geen van de bovenstaande past. | Begint bij de basis van B2B binnenlands en leidt u door gedetailleerde vragen (documentformaat, bankgegevens, belasting, identificatie, gedrag). |

In de stap **Beoordeling** ziet u wat de validator na het opslaan afdwingt: de regelcategorieën, de geaccepteerde versies en profielen en het blokkeer- en notificatiegedrag. Selecteer **Opslaan en toepassen** om het te activeren.

{% hint style="warning" %}
De wizard doet meer dan ernstniveaus instellen. Hij **vervangt ook de geaccepteerde versies en profielen, de blokkeerinstelling en de instelling voor leveranciersnotificatie**, en hij **vervangt elke handmatige ernstwijziging** die u in de [regeltabel](validation-rule-severities.md) hebt aangebracht. DocBits toont een waarschuwing voordat u opslaat. Noteer eerst uw handmatige wijzigingen als u ze wilt kunnen herstellen. Reeds opgeslagen [validatierapporten](validation-report.md) blijven ongewijzigd.
{% endhint %}

Twijfelt u, begin dan met **B2B binnenlands — Standaard Duitse B2B** (het blokkeert niets) en schakel **Blokkeren** later per documenttype in, zie [Validatie voor elk documenttype](validation-per-document-type.md).

## Geaccepteerde XRechnung-versies

De kaart **Geaccepteerde XRechnung-versies** toont de XRechnung-versies. Elke versie heeft een badge **huidig**, **verouderd** of **EOL** (einde levensduur), zijn releasedatum en een opmerking. Vink de versies aan die u accepteert en selecteer **Opslaan**.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-nl.png" alt="De kaart Validatie-instellingen en de kaart Geaccepteerde XRechnung-versies met de selectievakjes per versie"><figcaption><p>Geaccepteerde XRechnung-versies.</p></figcaption></figure>

* **Doel:** versies weren die uw proces of ERP niet aankan of die verouderd zijn.
* **Effect:** een factuur waarvan de versie niet is aangevinkt, wordt vóór elke andere controle afgewezen met de bevindingscode `VAL-VERSION-NOT-ALLOWED`. Deze controle geldt voor het documenttype Invoice.
* **Vergelijking:** versies worden vergeleken op hoofd- en subversienummer (bijvoorbeeld 3.0). Een XRechnung-factuur vermeldt het patchnummer niet; door `3.0.2` aan te vinken accepteert u dus ook facturen van de 3.0-familie.
* **Alles accepteren:** accepteert elke versie, ook versies die later worden toegevoegd. Dit wordt direct opgeslagen, zonder **Opslaan**. Dit is de standaard als u nooit een beleid hebt ingesteld.
* **Minstens één item:** een lege selectie kunt u niet opslaan. Wilt u alles accepteren, gebruik dan **Alles accepteren**.
* **Previewversies** zoals 4.0 Preview worden getoond, maar niet aangevinkt. Vink ze alleen aan voor tests met leveranciers die de nieuwe versie al sturen.
* **Risico:** verwijdert u een versie die een leverancier nog stuurt, dan worden zijn facturen afgewezen. Controleer uw leveranciersbestand voordat u een **huidige** versie uitvinkt.

## Geaccepteerde ZUGFeRD- / Factur-X-profielen

De kaart **Geaccepteerde ZUGFeRD / Factur-X profielen** werkt als de versiekaart. De profielen beschrijven hoeveel gegevens een factuur bevat, van minimaal tot uitgebreid:

| Profiel | Betekenis |
| --- | --- |
| **MINIMUM** | Alleen de basisgegevens van de kop. Badge **niet EN 16931**. |
| **BASIC WL** | Kopgegevens zonder factuurregels. Badge **niet EN 16931**. |
| **BASIC** | Kopgegevens en factuurregels. |
| **EN 16931 / COMFORT** | De volledige Europese standaard. |
| **EXTENDED** | Standaard plus uitbreidingen. |
| **XRECHNUNG (CIUS)** | De Duitse variant voor de overheid. |

Een document dat een profiel buiten uw selectie opgeeft, wordt afgewezen met `VAL-PROFILE-NOT-ALLOWED`. Gewone XRechnung-UBL-bestanden worden hierdoor niet getroffen. Selecteer **Alles accepteren** of vink de profielen aan en selecteer **Opslaan**. Accepteer de profielen die uw leveranciers daadwerkelijk sturen en die uw proces aankan. De profielen met de badge **niet EN 16931** bevatten niet alle gegevens van de Europese standaard; documenten in deze profielen moeten mogelijk handmatig worden aangevuld.

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-nl.png" alt="De kaart Geaccepteerde ZUGFeRD / Factur-X profielen met de selectievakjes per profiel"><figcaption><p>Geaccepteerde ZUGFeRD- en Factur-X-profielen.</p></figcaption></figure>

## Ernstniveaus

Elke validatieregel heeft een **ernst** die bepaalt wat er gebeurt wanneer de regel een melding oplevert. Dezelfde namen staan in de kaart **Wat betekenen deze ernstgraden?** op de pagina:

| Ernst | Effect |
| --- | --- |
| **Fatale fout** | Stopt de validatie onmiddellijk. Er wordt geen verdere controle uitgevoerd. Of het document wordt geblokkeerd, hangt ook af van de instelling **Blokkeren** van het documenttype. |
| **Fout** | Het document wordt afgewezen. Andere bevindingen van hetzelfde document worden nog steeds getoond en de leverancier wordt gemeld als dat is ingeschakeld. Staat **Blokkeren** voor het documenttype uit, dan wordt het document niet gestopt. |
| **Waarschuwing** | Verschijnt in het validatierapport, maar het document gaat normaal door de verwerking. |
| **Informatie** | Alleen ter informatie vastgelegd. Het document wordt niet afgewezen of geblokkeerd. |

Volgende: [Ernst van regels](validation-rule-severities.md) en [Validatie voor elk documenttype](validation-per-document-type.md).
