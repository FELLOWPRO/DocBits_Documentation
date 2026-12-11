# Goedkeuringen en toegangsniveaus

De DocBits-assistent kan meer dan antwoorden. Hij kan een agent aanmaken, een automatisering instellen of een formulier invullen. Voordat hij iets wijzigt, vraagt hij het u, tenzij u iets anders hebt gekozen. Deze pagina legt de drie toegangsniveaus uit en hoe u een wijziging goedkeurt of afwijst.

De assistent handelt als u. Hij ziet en wijzigt precies wat uw rol in de werkruimte toestaat. Het toegangsniveau beperkt dit alleen verder en verruimt het nooit.

## De drie toegangsniveaus

| Niveau | Wat de assistent doet |
| --- | --- |
| **Alleen-lezen** | Kijkt, wijzigt nooit iets. |
| **Vraag eerst** | Vraagt u om toestemming vóór elke wijziging of verwijdering. |
| **Auto** | Voert herstelbare wijzigingen direct uit. Vóór een verwijdering vraagt hij nog steeds toestemming. |

## Uw niveau kiezen

1. Open **Company Brain** → **Instellingen** en blijf op **My settings**.
2. Open het tabblad **Assistant**.
3. Kies onder **Uw voorkeuren** het **Toegangsniveau**.

U kunt het niveau ook wijzigen onder het invoerveld van de assistent.

<figure><img src="../../.gitbook/assets/cb-access-level-nl.png" alt="Company Brain Instellingen, tabblad Assistant, My settings: de melding dat de assistent alleen kan doen wat u kunt, en het toegangsniveau met de keuzes Alleen-lezen, Vraag eerst en Auto"><figcaption><p>Het toegangsniveau onder Instellingen, Assistant. In dit voorbeeld heeft de werkruimtebeheerder het beperkt tot "Vraag eerst", dus Auto is niet beschikbaar.</p></figcaption></figure>

Op dezelfde pagina kiest u waar de assistent opent (**Toegangspunt**: **Paginarand** of **Alleen het opdrachtpalet**) en de **Indeling** (**aangemeerd** of **Drijvend**). Het opdrachtpalet kan de assistent altijd openen.

### Het plafond van uw beheerder

Een werkruimtebeheerder stelt het **Hoogste toegangsniveau** in dat leden mogen kiezen, onder **Werkruimte** op dezelfde pagina. Heeft uw beheerder het beperkt tot "Vraag eerst", dan is **Auto** niet beschikbaar en zegt de pagina dat. Bij het plafond **Alleen-lezen** wijzigt de assistent niets in de werkruimte. Beheerders kunnen de assistent ook een naam geven die elk lid ziet (**Naam van de assistent**).

## Een wijziging goedkeuren of afwijzen

Bij het niveau **Vraag eerst** pauzeert een wijziging en toont de chat een goedkeuringskaart met de kop **Approval** of **Needs your review**. De kaart noemt wat de assistent wil doen en de bijbehorende argumenten.

* **Approve & run** voert de wijziging uit.
* **Reject** verwerpt haar.
* **Allow this for the rest of the conversation** keurt hetzelfde soort wijziging goed voor het lopende gesprek.

Meerdere openstaande verzoeken verschijnen na elkaar in een balk met **Previous** en **Next**. Een verzoek waar niemand op antwoordt, wacht op de achtergrond. U kunt later antwoorden.

De namen op de goedkeuringskaart staan hier zoals in de Engelse interface. In het Nederlandse scherm hebben wij de kaart niet gecontroleerd.

## Goedkeuringen in automatiseringen

Een automatisering draait zonder u en kan dus geen vragen stellen. Bij het niveau **Vraag eerst** pauzeert elke wijziging de uitvoering en meldt u dat ("Automation needs approval"). Bij het niveau **Auto** worden omkeerbare wijzigingen direct uitgevoerd, en verwijderingen en vergelijkbare acties pauzeren de uitvoering nog steeds. Bij het niveau **Alleen-lezen** leest de automatisering alleen.

* Het veld **Approval wait** begrenst hoe lang een uitvoering wacht. Een uitvoering die na die tijd nog wacht, mislukt.
* **Standing approvals** noemen de aanroepen die u voor latere uitvoeringen hebt toegestaan. Elk geldt voor specifieke bronnen. Ze vervallen wanneer de agentconfiguratie van de automatisering, uw rol of het toegangsplafond verandert, wanneer ze verlopen of wanneer ze lang ongebruikt blijven. Tools die altijd goedkeuring vereisen, verschijnen er nooit.

Zie [Automatiseringen](automations.md).

## Wat goedkeuringen niet dekken

Een goedkeuring regelt wijzigingen die de assistent aanbrengt. Ze controleert niet of een antwoord klopt. Open de bron van elk antwoord voordat u handelt. Zie [Chatten met bronnen](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->
