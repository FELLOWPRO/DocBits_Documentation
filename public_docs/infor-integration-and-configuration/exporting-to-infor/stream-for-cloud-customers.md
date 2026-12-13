# Gegevensstroom voor cloudklanten

#### Streaminstellingen inschakelen in DocBits <a href="#to-enable-stream-settings-in-docbits" id="to-enable-stream-settings-in-docbits"></a>

Ga naar **Settings → Document Processing → Module → Document Integration** en open de kaart **BOD Connection Stream** (gemarkeerd met "Cloud only feature").

<figure><img src="../../.gitbook/assets/docbits_bod_connection_stream.png" alt="Instelling BOD Connection Stream uitgeschakeld, met de opmerking Cloud only feature"><figcaption></figcaption></figure>

Als u **BOD Connection Stream** inschakelt, opent een bevestigingsdialoog; bevestig die om de verbinding aan te maken. DocBits toont daarna een **Stream Name**. Het veld is alleen-lezen; kopieer de naam met het kopieerpictogram ernaast. Ga vervolgens in Infor naar _→ OS → ION → Data Flows._ Stel hier een nieuwe gegevensstroom in die de Stream Name gebruikt. Deze moet er ongeveer als volgt uitzien:

<figure><img src="../../.gitbook/assets/docbits_bod_stream_cloud.png" alt="ION-gegevensstroomdiagram van een M3-stap via Clean Line Numbers naar een DocBits Sandbox-stap"><figcaption></figcaption></figure>

**Gerelateerde handleidingen** · [Exporteren naar Infor](README.md)
