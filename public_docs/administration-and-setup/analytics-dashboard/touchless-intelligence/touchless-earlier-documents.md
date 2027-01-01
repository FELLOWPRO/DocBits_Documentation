# Eerdere documenten opnemen

DocBits legt een Touchless-resultaat vast **terwijl een document door de verwerking loopt**. Een document dat was afgerond voordat Touchless Intelligence werd ingeschakeld, heeft nog geen resultaat en ontbreekt daarom in elk cijfer van het rapport. De scan die hier wordt beschreven, reconstrueert die resultaten uit de documentgeschiedenis, zodat het rapport ook de tijd vóór de inschakeling van de functie omvat.

U hebt dit maar één keer nodig. Na de scan krijgt elk nieuw document zijn resultaat direct.

## De scan starten

Een beheerder start de scan in de instellingen, niet in het rapport:

1. Open **Settings → Document Processing → Module → Dashboards & Analytics**.
2. Controleer of **Analytics dashboard** aan staat. De scankaart verschijnt alleen als de instelling aan staat.
3. Selecteer in de kaart **Neem eerdere documenten op in het Touchless-rapport** de knop **Scan eerdere documenten**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-status-nl.png" alt="Scan van eerdere documenten met de status Nog niet uitgevoerd"><figcaption><p>De scan is nog niet gestart. Ziet u alleen de status, vraag dan een beheerder om de scan via de module-instellingen te starten.</p></figcaption></figure>

De scan beslaat de **laatste 12 maanden**. Hij leest alleen de documentgeschiedenis en voegt rapportgegevens toe. Hij wijzigt geen document en geen instelling. Als u de scan niet mag starten, antwoordt DocBits met de melding **Je hebt geen toestemming om de scan te starten.**

## Wat u ziet terwijl de scan loopt

| Weergave | Betekenis |
| --- | --- |
| **Nog niet uitgevoerd** | De scan is nooit gestart. |
| **Scannen…** | Documenten worden gelezen. Een balk en een percentage tonen de voortgang en een regel zoals **1.200 van 4.000 documenten gescand** geeft de aantallen. |
| **Gescand – de resultaten berekenen** | Alle documenten zijn gelezen. De regel **De berekening van de documenten 120 is nog gaande** telt af terwijl de rapportcijfers worden afgeleid. |
| **Voltooid** | Klaar. De regel **250 eerdere documenten maken deel uit van het rapport** noemt hoeveel documenten zijn toegevoegd. |
| **Geannuleerd – reeds gescande documenten worden bewaard** | U hebt **Scan annuleren** geselecteerd. Wat al was gescand, gaat niet verloren. |
| **Het programma reageert niet meer – je kunt het opnieuw starten** | De scan is gestopt, bijvoorbeeld omdat een service opnieuw is gestart. Selecteer **Doorgaan met scannen**. |
| **Mislukt** | De scan kon niet worden voltooid. Selecteer **Doorgaan met scannen** om het opnieuw te proberen. |

**Scan annuleren** is beschikbaar zolang de scan loopt. **Doorgaan met scannen** verschijnt na een annulering, een mislukking of een stop, zolang er nog documenten ontbreken, en gaat verder waar de scan eindigde. Als elk document van de 12 maanden zijn resultaat heeft, valt er niets meer te starten.

Verschijnt de regel **12 documenten konden niet worden gescand**, dan kon DocBits het resultaat van die documenten niet reconstrueren. Ze worden apart geteld en stoppen de scan niet. Is het aantal groot, neem dan contact op met DocBits-support en geef het aantal door.

## Hoe een resultaat wordt gereconstrueerd

DocBits speelt de vastgelegde geschiedenis van elk document opnieuw af door **dezelfde regels waarmee een live document wordt beoordeeld**. Een gereconstrueerd document en een live document worden dus door één set regels in de uitkomsten ingedeeld (Pure touchless, alleen goedkeuring, handmatige ingreep, procesuitzonderingen). DocBits bewaart een gereconstrueerd resultaat met de markering dat het is gereconstrueerd, zodat het te onderscheiden is van een live waarneming.

### Wat de geschiedenis niet kan tonen

* **Een correctie die de status nooit heeft gewijzigd.** Als een persoon een veld of een tabel heeft gecorrigeerd en de documentstatus niet veranderde, bevat de geschiedenis daar geen spoor van. Zo'n document kan touchless lijken terwijl het dat niet was.
* **Documenten zonder bruikbare geschiedenis.** Hiervoor gebruikt DocBits de gebruiker die het document het laatst heeft opgeslagen. Een verkeerde gok kan een document alleen als aangeraakt tellen, nooit als touchless.

Beschouw de cijfers over de gereconstrueerde periode als een **goede schatting, geen exacte telling**. Cijfers van na de scan zijn exact, omdat ze live worden vastgelegd. Vermeld bij een vergelijking van een periode vóór en na de inschakeling van de functie dat het eerdere deel is gereconstrueerd.

## Het rapport daarna lezen

Selecteer na **Voltooid** de periode **90D** in het rapport. De eerdere documenten zijn opgenomen in de kerncijfers en in de trend. Een document dat lang geleden is afgerond en als procesuitzondering wordt geteld met de reden **Vastgelopen in de pijplijn**, wordt uitgelegd in de sectie Vastgelopen in de pijplijn van [Het dashboard gebruiken](touchless-dashboard.md).

## Gerelateerde pagina's

* [Touchless Intelligence](.)
* [Het dashboard gebruiken](touchless-dashboard.md)
* [Metrieken en berekening](touchless-metrics.md)
