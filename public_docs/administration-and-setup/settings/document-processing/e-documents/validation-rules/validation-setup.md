# Validatie-instellingen en geaccepteerde versies

Op deze pagina leest u over de installatiewizard, de geaccepteerde XRechnung-versies en de geaccepteerde ZUGFeRD- / Factur-X-profielen van de pagina [Validatie van elektronische facturen](./) (**Instellingen → Documentverwerking → E-documenten → Validatie van elektronische facturen**, tabblad **Regels en beleid**). Alleen organisatiebeheerders kunnen deze instellingen wijzigen.

[De twaalf vragen van de validatiewizard](validation-questions.md)

## Validatie-instellingen

De kaart **Validatie-instellingen** toont uw huidige validatieprofiel en de status ervan (bijvoorbeeld **Opgeslagen** en _B2G — Overheidscurator_). Klik op **Antwoorden bewerken** om de installatiewizard te starten. De wizard heeft twee stappen: **Instellen** en **Beoordeling**.

In de stap **Instellen** kiest u een van vijf snelprofielen:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-nl.png" alt="Stap 1 Instellen van de validatiewizard met de vijf snelprofielen"><figcaption><p>Stap 1 van de wizard: de vijf snelprofielen.</p></figcaption></figure>

| Snelprofiel | Zakelijke situatie | Wat het instelt |
| --- | --- | --- |
| **B2G — Overheidscurator** | U ontvangt XRechnung-facturen als Duitse overheidsinstantie. | XRechnung 2.2, 2.3, 3.0 · XRECHNUNG. Blokkering en meldingen staan aan. |
| **B2B binnenlands — Standaard Duitse B2B** (**Standaard**) | Gewone zakelijke facturen (B2B) in Duitsland. | XRechnung 2.0–2.3, 3.0 · BASIC, EN 16931, EXTENDED, XRECHNUNG. Blokkering staat uit. |
| **B2B EU grensoverschrijdend** | Facturen van leveranciers in andere EU-landen. | Strengere identificatie- en belastingcontroles, soepelere bankcontroles (niet-Duitse IBAN's), blokkeert niet. |
| **Migratie / Testen** | U begint met e-facturen en wilt dat leveranciers zich aanpassen zonder dat u facturen kwijtraakt. | Bekijk het rapport terwijl de verwerking doorgaat. |
| **Op maat — beantwoord gedetailleerde vragen** | Geen van de bovenstaande past. | Begint bij de basis van B2B binnenlands en leidt u door gedetailleerde vragen (documentformaat, bankgegevens, belasting, identificatie, gedrag). |

In de stap **Beoordeling** ziet u wat de validator na het opslaan afdwingt: de regelcategorieën, de geaccepteerde versies en profielen en het blokkeer- en notificatiegedrag. Selecteer **Opslaan en toepassen** om het te activeren.

{% hint style="warning" %}
De wizard behoudt de handmatig ingestelde ernstniveaus. Controleer de versies, profielen, blokkering en meldingen voordat u opslaat. Eerdere rapporten blijven ongewijzigd. [Ernst van regels](validation-rule-severities.md)
{% endhint %}

Twijfelt u, begin dan met **B2B binnenlands — Standaard Duitse B2B** (het blokkeert niets) en schakel **Blokkeren** later per documenttype in, zie [Validatie voor elk documenttype](validation-per-document-type.md).

## Geaccepteerde XRechnung-versies

De kaart **Geaccepteerde XRechnung-versies** toont de XRechnung-versies. Elke versie heeft een badge **huidig**, **verouderd** of **EOL** (einde levensduur), zijn releasedatum en een opmerking. Vink de versies aan die u accepteert en selecteer **Opslaan**.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-nl.png" alt="De kaart Validatie-instellingen en de kaart Geaccepteerde XRechnung-versies met de selectievakjes per versie"><figcaption><p>Geaccepteerde XRechnung-versies.</p></figcaption></figure>

* **Doel:** versies weren die uw proces of ERP niet aankan of die verouderd zijn.
* `VAL-VERSION-NOT-ALLOWED`. Selecteer de versies van uw leveranciers. Bij een uitgesloten versie stopt de validatie vóór de schemacontrole.
* Met `3.0.2` selecteert u ook de versiefamilie `3.0`.
* **Alles accepteren:** accepteert elke versie, ook versies die later worden toegevoegd. Dit wordt direct opgeslagen, zonder **Opslaan**. Dit is de standaard als u nooit een beleid hebt ingesteld.
* **Minstens één item:** een lege selectie kunt u niet opslaan. Wilt u alles accepteren, gebruik dan **Alles accepteren**.
* Gebruik 4.0 Preview alleen voor tests. Bij `VAL-VERSION-NO-BUNDLE` heeft DocBits het schema en de bedrijfsregels niet gecontroleerd. [Codes in het validatierapport](validation-findings.md)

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

Een uitgesloten profiel levert `VAL-PROFILE-NOT-ALLOWED` op. De keuze geldt niet voor XRechnung UBL.

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-nl.png" alt="De kaart Geaccepteerde ZUGFeRD / Factur-X profielen met de selectievakjes per profiel"><figcaption><p>Geaccepteerde ZUGFeRD- en Factur-X-profielen.</p></figcaption></figure>

## Ernstniveaus

Elke validatieregel heeft een **ernst** die bepaalt wat er gebeurt wanneer de regel een melding oplevert. Dezelfde namen staan in de kaart **Wat betekenen deze ernstgraden?** op de pagina:

| Ernst | Effect |
| --- | --- |
| **Fatale fout** | Stopt de validatie onmiddellijk. Er wordt geen verdere controle uitgevoerd. Of het document wordt geblokkeerd, hangt ook af van de instelling **Blokkeren** van het documenttype. |
| **Fout** | Gaat de verwerking door terwijl het rapport een fout vermeldt? Controleer **Blokkeren** voor het documenttype. Als deze optie uitstaat, slaat DocBits de fout op en gaat de factuur verder. |
| **Waarschuwing** | Verschijnt in het validatierapport, maar het document gaat normaal door de verwerking. |
| **Informatie** | Alleen ter informatie vastgelegd. Het document wordt niet afgewezen of geblokkeerd. |

Volgende: [Ernst van regels](validation-rule-severities.md) en [Validatie voor elk documenttype](validation-per-document-type.md).
