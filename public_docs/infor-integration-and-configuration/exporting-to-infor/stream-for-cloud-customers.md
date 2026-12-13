# Stream für Cloud-Kunden

#### Stream-Einstellungen in DocBits aktivieren <a href="#to-enable-stream-settings-in-docbits" id="to-enable-stream-settings-in-docbits"></a>

Gehen Sie zu **Einstellungen → Modul → Document Integration** (Seitenleistengruppe **Dokumentenverarbeitung**) und öffnen Sie die Karte **BOD Connection Stream** (gekennzeichnet mit „Cloud only feature“).

<figure><img src="../../.gitbook/assets/image (223).png" alt="Ausgeschaltete Einstellung BOD Connection Stream mit dem Hinweis Cloud only feature"><figcaption></figcaption></figure>

Wenn Sie **BOD Connection Stream** einschalten, öffnet sich ein Bestätigungsdialog; bestätigen Sie ihn, um die Verbindung anzulegen. DocBits zeigt dann einen **Stream Name** an. Das Feld ist schreibgeschützt; kopieren Sie den Namen mit dem Kopiersymbol daneben. Wechseln Sie nun zu Infor _→ OS  → ION  → Data Flows._ Dort müssen Sie einen neuen Data Flow einrichten, der den Stream Name verwendet. Er sollte etwa wie folgt aussehen:

<figure><img src="../../.gitbook/assets/image (225).png" alt="ION-Data-Flow-Diagramm von einem M3-Schritt über Clean Line Numbers zu einem DocBits-Sandbox-Schritt"><figcaption></figcaption></figure>

**Passende Anleitungen** · [Export nach Infor](README.md)
