# Voorbeelddocumenten voor modeltraining importeren

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-nl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-nl-light-20261029.png" alt="Schema van de importstappen: PDF-documenten voorbereiden, het formaat kiezen, ze in de trainingslijst importeren"></picture><figcaption><p>Voorbeelddocumenten voorbereiden, importeren en controleren</p></figcaption></figure>

Importeren voegt voorbeelddocumenten toe aan de trainingslijst van een documenttype. Geïmporteerde voorbeelden worden door **Model trainen** gebruikt samen met de trainingsvoorbeelden die DocBits automatisch uit uw verwerkte documenten verzamelt.

## De documenten voorbereiden

* Gebruik PDF-bestanden. Andere bestandstypen worden geweigerd met de melding dat alleen PDF-bestanden kunnen worden geüpload.
* Kies documenten die de lay-outs, talen en leveranciers vertegenwoordigen die u verwerkt. Meerdere verschillende voorbeelden zijn beter dan veel kopieën van dezelfde lay-out.
* Verwijder duplicaten. Een document dat al in de lijst staat, wordt geweigerd als "already uploaded".
* Houd documenten voor het testen gescheiden van de trainingsdocumenten. Zie [Het model testen](testing-the-model.md).

## De documenten importeren

1. Open **Instellingen → Documentverwerking → Documenttypen** en selecteer **Modeltraining** op de kaart van het documenttype.
2. Klik op **Importeren**. Het dialoogvenster **Documentuploader** opent.
3. Kies de **Bedrag & Datumnotatie** die bij de bestanden past. Die wordt opgeslagen als herkomst van het voorbeeld, en dat is wat DocBits leert voor de herkomst van uw documenten. `1.234,56` en `1,234.56` gebruiken bijvoorbeeld verschillende scheidingstekens, en `05/06/2026` wordt gelezen volgens het gekozen formaat.
4. Sleep de PDF-bestanden naar het dialoogvenster of selecteer ze met het uploadveld.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207-nl.png" alt="Dialoogvenster Documentuploader geopend vanuit Model Trainen met United States gekozen bij Bedrag & Datumnotatie, het gebied voor slepen en neerzetten en het uploadveld; geen bestanden geselecteerd"><figcaption><p>Het dialoogvenster <strong>Documentuploader</strong> met een gekozen formaat: kies eerst het bedrag- en datumformaat en dan de bestanden.</p></figcaption></figure>

Na het uploaden verschijnen de documenten in de trainingslijst. Wordt de upload geweigerd, dan noemt de melding de reden (verkeerd bestandstype of al geüpload).

## Volgende stap

Als de lijst genoeg gevarieerde documenten bevat, klikt u op de pagina [Modeltraining](README.md) op **Model trainen**. Er is geen vast minimumaantal documenten. De training geldt voor uw hele organisatie, niet alleen voor dit documenttype.
