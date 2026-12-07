# Verloop van documenten

**Verloop van documenten** (Documents Expiry) bepaalt hoe lang DocBits uw documenten bewaart. Na de periode die u kiest, verwijdert DocBits de documenten automatisch. De instellingen gelden voor de hele organisatie en alleen beheerders kunnen ze wijzigen. Gebruik ze om aan uw eigen bewaarregels en eisen voor gegevensbescherming te voldoen en om de hoeveelheid opgeslagen gegevens beheersbaar te houden.

{% hint style="warning" %}
Het verwijderen gebeurt automatisch en geldt voor elk document dat ouder is dan de gekozen periode. Het geldt ook **met terugwerkende kracht**: wanneer u een periode opslaat, worden documenten die al ouder zijn dan die periode verwijderd bij de volgende run van de opschoning, die binnen enkele minuten volgt en geen voorafgaande waarschuwing geeft. Bij **Delete document after** geldt dit ook voor documenten die nog in behandeling zijn, bijvoorbeeld in controle, in goedkeuring of in afwachting van export.

De verwijderde documenten worden als verwijderd gemarkeerd (soft delete). De applicatie biedt geen mogelijkheid om ze te herstellen. Stem de periodes af met de afdelingen die de documenten nodig hebben en zorg ervoor dat de geëxporteerde kopie in uw ERP of archief volledig is voordat documenten verlopen.
{% endhint %}

## Waar vindt u het

**Settings → Document Processing → Documents Expiry**. De pagina heet **General Document Settings** en bevat één inklapbare kaart, **Documents Expiry**, die standaard geopend is. De pagina is alleen beschikbaar voor beheerders.

Er is geen knop **Save**. Wanneer u een vervolgkeuzelijst wijzigt, wordt de waarde direct opgeslagen en verschijnt de melding *Saved Successfully!*.

<figure><img src="../../../.gitbook/assets/document_expiry_settings_overview.png" alt="Instellingen voor het verlopen van documenten"><figcaption><p>De twee bewaarinstellingen van Verloop van documenten.</p></figcaption></figure>

## De twee instellingen

| Instelling | Geldt voor |
| --- | --- |
| **Delete document after** | Documenten in het algemeen, in elke status. |
| **Delete finished document after** | Documenten die klaar zijn: die met de status geclassificeerd, fout, exportfout, e-factuurvalidatie mislukt of voltooid. Documenten met de status **geëxporteerd** vallen **niet** onder deze instelling. |

Beide periodes lopen vanaf het **uploaden** van het document, niet vanaf de laatste wijziging of de voltooiing. De twee instellingen zijn onafhankelijk van elkaar: als beide zijn ingesteld, wordt een voltooid document verwijderd zodra het ouder is dan de kortste van de twee periodes.

Gebruik de tweede instelling als voltooide documenten eerder moeten worden verwijderd dan documenten die nog in behandeling zijn. Kies voor elke instelling een periode in de vervolgkeuzelijst:

<figure><img src="../../../.gitbook/assets/document_expiry_options.png" alt="Opties voor het verlopen van documenten"><figcaption><p>De beschikbare bewaarperiodes.</p></figcaption></figure>

| Optie | Betekenis |
| --- | --- |
| *(leeg)* | Geen automatische verwijdering door deze instelling. |
| **Standaard** | Geen automatische verwijdering door deze instelling. |
| **48 uur** | Documenten worden na 48 uur verwijderd. |
| **1 week** | Documenten worden na één week verwijderd. |
| **2 weken** | Documenten worden na twee weken verwijderd. |
| **4 weken** | Documenten worden na vier weken verwijderd. |

## Waar u rekening mee moet houden

* **Export is geen bewaring.** Een geslaagde export betekent niet dat het document in DocBits al is verwijderd. Het verwijderen van een document in DocBits verwijdert de kopie in uw ERP of archief niet.
* **Back-ups hebben hun eigen schema.** Het verwijderen van een document in DocBits verwijdert back-upkopieën niet op hetzelfde moment. Ze verlopen wanneer de bewaartermijn van de betreffende back-up eindigt.
* **Andere gegevens volgen andere regels.** Tijdelijke OCR-bestanden, logs en back-ups worden niet door deze instelling beheerd. De pagina [Gegevensopslag, retentie en verwijdering](../../../security/data-storage-and-retention.md) legt de verschillen uit.
* **De kortste periode is 48 uur.** De vervolgkeuzelijst biedt geen kortere periode.
* **Controleer de effectieve waarden.** **Standaard** en de lege optie verwijderen zelf niets. Kies een van de periodes als documenten moeten worden verwijderd.
* **Test eerst.** Kies eerst een lange periode en verkort die pas wanneer u zeker weet dat niemand de documenten nog nodig heeft.
