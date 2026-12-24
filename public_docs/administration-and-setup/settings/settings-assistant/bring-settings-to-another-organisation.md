---
description: >-
  Documenttypen, veldinstellingen en regels van een testorganisatie naar een
  andere overdragen, met vergelijking, proefrun en rapport.
---

# Instellingen naar een andere organisatie overdragen

U hebt alles in een testorganisatie ingericht en getest. De Instellingenassistent neemt deze instellingen mee in een bestand, vergelijkt ze met de doelorganisatie en draagt alleen over wat u selecteert.

## Voordat u begint

* U bent beheerder in beide organisaties.

## Wat wordt overgedragen

| Wel overgedragen | Niet overgedragen |
|---|---|
| Documenttypen | Inloggegevens en exportdoelen |
| Instellingen van bestaande velden en tabelkolommen | Nieuwe velden en nieuwe tabelkolommen |
| Regels, en of regels zijn in- of uitgeschakeld | Gebruikers, groepen en single sign-on |
| | Documenten en lay-outsjablonen |
| | Lookup-instellingen en instellingen voor afzonderlijke leveranciers |
| | Verwijderingen: wat in de bron ontbreekt, blijft in het doel bestaan |

## Voorbeeld: van de testorganisatie naar de live-organisatie

### 1. Het bestand downloaden

Open in de testorganisatie de Instellingenassistent, typ `/transport` en klik op **Bestand downloaden**. De eerste regel toont waar u bent.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224-nl.png" alt="Overdracht in Muster GmbH Test met de knop Bestand downloaden"><figcaption><p>De bronorganisatie.</p></figcaption></figure>

### 2. De richting controleren

Schakel over naar de doelorganisatie, open dezelfde pagina en klik op **Transportbestand kiezen**. De assistent toont bron en doel. Klik op **Ja, vergelijken** als de richting klopt.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224-nl.png" alt="Vraag of de richting klopt, van Muster GmbH Test naar Muster GmbH Live"><figcaption><p>Er verandert niets voordat u bevestigt.</p></figcaption></figure>

### 3. De verschillen selecteren

De lijst toont alleen wat verschilt. **Nieuw** bestaat nog niet in het doel, **Gewijzigd** heeft andere waarden en **Hier nieuwer** is in het doel later gewijzigd dan in de bron. **Hier nieuwer** is niet aangevinkt, zodat niets nieuwers per ongeluk wordt overschreven. Open een item om de waarden te vergelijken.

Vink aan wat u wilt overdragen, maximaal 200 items tegelijk. Als een item alleen voor tests is, kiest u **Alleen testgegevens**, dan wordt het weggelaten. Een item dat niet kan worden overgedragen, toont de reden, bijvoorbeeld dat een veld in het doel niet bestaat.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224-nl.png" alt="Verschillen tussen de twee organisaties met de status van elke instelling"><figcaption><p>De verschillen tussen de twee organisaties.</p></figcaption></figure>

### 4. De proefrun starten

Klik op **Proefrun starten**. De assistent somt op wat wordt gemaakt en gewijzigd. Hij waarschuwt u als iets nieuwers wordt overschreven, als regels die al in het doel bestaan gaan werken of als een overgedragen regel geen effect heeft omdat regels daar zijn uitgeschakeld.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224-nl.png" alt="Resultaat van de proefrun met de instellingen die worden gemaakt en gewijzigd"><figcaption><p>De proefrun verandert niets.</p></figcaption></figure>

### 5. Overdragen

Klik op **Nu overdragen**. In productie bevestigt u eerst de doelorganisatie. De assistent leest elke instelling terug en toont hoeveel er juist zijn.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224-nl.png" alt="Voltooide overdracht met het aantal teruggelezen instellingen en de knoppen Overdracht ongedaan maken en Rapport (PDF)"><figcaption><p>De overdracht met het rapport.</p></figcaption></figure>

**Rapport (PDF)** bevat bron, doel, datum, beslissingen en resultaten, bijvoorbeeld voor uw wijzigingsdocumentatie.

## Een overdracht ongedaan maken

Klik op **Overdracht ongedaan maken**. Een instelling die iemand sindsdien heeft gewijzigd, blijft behouden en de assistent noemt deze.

## Verwante pagina's

* [Instellingenassistent: wat de chat kan doen](settings-assistant-chat.md)
