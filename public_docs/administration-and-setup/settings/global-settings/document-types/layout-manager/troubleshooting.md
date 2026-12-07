# Probleemoplossing

## Veelvoorkomende problemen oplossen

### Velden komen niet overeen met de gescande documenten:

* Vergelijk de lay-out met het voorbeelddocument: open de lay-out in de **Layout Builder** en gebruik **Document** boven het canvas om het gescande document naast de velden te tonen.
* Controleer of het veld dat u op het canvas ziet het veld is dat u bedoelt. Selecteer het en lees de grijze **Field Name** in het paneel **Properties** — twee velden kunnen vergelijkbare labels hebben, en de technische naam is de naam die wordt vastgelegd.
* Controleer of het veld staat waar mensen het verwachten. **Structure** toont de lay-out als boomstructuur in de volgorde waarin hij op het document verschijnt; selecteer daar een rij om hetzelfde element op het canvas te selecteren, en sleep groepen en velden op het canvas om ze te herordenen.
* Ontbreekt een veld op het scherm, open dan **Fields**, zet het filter op **Unused** en sleep het veld naar de groep waar het hoort.

### Een veld kan niet worden ingevoerd of is niet zichtbaar op het document:

* Selecteer het veld en controleer de **Properties**: **Readonly** houdt het veld zichtbaar maar niet bewerkbaar, **Hidden** houdt het buiten de lay-out. Beide worden per lay-out ingesteld, zodat hetzelfde veld zich op de schermen voor validatie, goedkeuring, afwijzen en beoordelen anders kan gedragen.
* **Element width** bepaalt hoeveel van de rij een veld inneemt — 25, 33, 50, 66, 75 of 100 procent van de breedte.

### Gegevens worden niet correct geëxtraheerd:

* De Layout Builder bepaalt alleen welke velden worden getoond en in welke volgorde. Extractie, OCR en matching worden op het veld zelf geconfigureerd: ga naar **Instellingen → Documentverwerking → Documenttypen**, zoek het documenttype en selecteer **Fields**.
* Controleer de vastleggingskwaliteit op het voorbeelddocument in de voorvertoning **Document** voordat u de lay-out wijzigt — een veld dat daar verkeerd wordt vastgelegd, is een probleem van de veldinstellingen of het model, niet van de lay-out.

### Onjuiste gegevensvalidatie:

* Validatieregels maken geen deel uit van de lay-out. Controleer ze in de instellingen **Validation Rules** van het documenttype en in de **Fields**-instellingen van het betreffende veld.
* In de lay-out veranderen **Readonly**, **Hidden** en een **Label** alleen wat de gebruiker ziet; ze kunnen een waarde niet geldig of ongeldig maken.

### De lay-out kan niet worden opgeslagen:

* Een dialoog toont wat er mis is: de lay-out heeft geen naam, een veld wordt tweemaal gebruikt, een groep is leeg, of een veld bestaat niet meer in de Fields-instellingen van het documenttype. Selecteer een vermelding om naar het element te springen en het te herstellen. Bij ontbrekende velden verwijdert **Remove missing fields (and save)** de betreffende elementen en slaat op; plaats het veld daarna opnieuw onder zijn nieuwe naam. Zie [Wijzigingen opslaan en toepassen](save-and-apply-changes.md).
* **Save** is grijs zolang er niets is gewijzigd. Een lay-out **System default** heeft helemaal geen knop **Save** — kloon hem eerst.

### Een lay-outwijziging bereikt de documenten niet:

* Selecteer **Save** in de kopbalk van de Layout Builder — een lay-out wordt alleen bewaard wanneer u opslaat.
* Elk scherm heeft eigen lay-outs en eigen regels: de tabbladen **Field Validation**, **Approval**, **Reject** en **Review** bevatten afzonderlijke lay-outs, zodat een regel op het goedkeuringsscherm het validatiescherm nooit wijzigt.
* Controleer of het document deze lay-out echt krijgt. Open **Selection rules** voor het scherm en kijk naar de regel die bij de herkomst van het document past — regels worden op prioriteit beoordeeld en de eerste treffer wint. De rij **FALLBACK** is de lay-out die wordt gebruikt als geen enkele regel past.
* De lay-out **System default** kan worden bekeken maar niet gewijzigd. Selecteer **Clone** op de kaart, bewerk de kopie en laat een selectieregel ernaar verwijzen.

### Documentlay-outs zijn onduidelijk of inefficiënt:

* Groepeer gerelateerde velden in plaats van alles in één blok op te sommen, en zet de velden die mensen het eerst nodig hebben bovenaan in elke groep.
* Houd velden die bij elkaar horen naast elkaar met **Element width**, en gebruik **Tab index** om de volgorde in te stellen waarin het toetsenbord door de velden gaat.
* Gebruik de weergave **Table** van het canvas voor regelitems — een lange tabel met regelitems leest gemakkelijker als de belangrijke kolommen vooraan staan.
