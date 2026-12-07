# OCR-Einstellungen

## Überblick

OCR (optische Zeichenerkennung, Optical Character Recognition) wandelt gescannte Seiten in Text um. Diese Einstellungen steuern, wie streng DocBits die Scanqualität prüft, ob es Text liest, der bereits in einem PDF eingebettet ist, welche OCR-Version es verwendet und wie Kopffelder und Tabellen extrahiert werden. Sie gelten für die gesamte Organisation und werden von Administratoren genutzt, wenn Dokumente schlecht gelesen werden oder sich Extraktionsergebnisse nach einem OCR-Update ändern. Änderungen wirken sich auf Dokumente aus, die danach verarbeitet werden.

## Welche Einstellung für welches Problem?

| Beobachtetes Problem | Einstellung | Was sie ändert | Risiko oder Nebenwirkung |
| --- | --- | --- | --- |
| Schlechte Scans werden verarbeitet und liefern falsche Werte | Schwellenwert **OCR Quality** und der Umgang mit geringer Qualität | Dokumente unterhalb des Schwellenwerts werden trotzdem verarbeitet, warten auf Ihre Bestätigung oder brechen mit einem Fehler ab | Ein hoher Schwellenwert mit **Throw Error** stoppt betroffene Dokumente vollständig; sie werden nicht weiterverarbeitet |
| Schief eingescannte Seiten werden schlecht gelesen | **Use DESKEW if available** | Richtet gescannte Seiten vor dem Lesen aus | Ändert, wie Scans gelesen werden; Ergebnisse erneut gescannter oder neu verarbeiteter Dokumente können leicht abweichen |
| Digitale PDFs sind langsam oder werden anders gelesen als erwartet | **Use E-Text if Available** | Seiten mit eingebettetem Text verwenden diesen Text; andere Seiten werden per OCR gelesen | Ausschalten schickt jede Seite durch OCR, was langsamer ist und Werte verändern kann |
| Tabellenspalten oder Beträge sind falsch | **Use AI Data for Tables if Available** | Tabellenzellen von per OCR gelesenen Dokumenten werden mit dem KI-erkannten Text gefüllt | Der Tabelleninhalt kann sich bei per OCR gelesenen Dokumenten ändern; gilt nicht für Dokumente, die aus eingebettetem Text gelesen werden |
| Kopffelder fehlen oder sind falsch | **Use Rules Extraction** und **Use AI Extraction** | Welche Methoden Kopffelder finden, in der Reihenfolge erst Regeln, dann KI | Das Ausschalten einer Methode nimmt sie aus der Kopffeld-Extraktion heraus |
| Bestehende Extraktionsregeln greifen nach einem OCR-Update nicht mehr, oder Sie richten eine neue Organisation ein | **AI OCR Version** (**Nexus** oder **Nexus Classic**) | Wie Text wie `D-64372` in Elemente zerlegt wird; siehe die Erklärung unter [Allgemeine OCR-Einstellungen](#allgemeine-ocr-einstellungen) | Ein Versionswechsel kann die Werte danach verarbeiteter Dokumente ändern |

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR & E-Text Explained: Settings, Quality & Header Extraction
{% endembed %}

## OCR-Einstellungen öffnen

So öffnen Sie die OCR-Einstellungen:

*   Navigieren Sie zu **Einstellungen** → **Dokumentenverarbeitung** → **OCR-Einstellungen**.

    <figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207-de.png" alt="Seitenleiste der Einstellungen mit aufgeklappter Gruppe Dokumentenverarbeitung und hervorgehobenen OCR-Einstellungen"><figcaption><p>OCR-Einstellungen in der Gruppe Dokumentenverarbeitung der Einstellungs-Seitenleiste.</p></figcaption></figure>

Die abgebildeten Werte, Versionen und Schalterstellungen sind Beispiele und keine allgemeine Empfehlung.

## OCR-Qualität

In diesem Bereich legen Sie mit dem Qualitätsregler die Mindestqualität für die OCR-Verarbeitung fest. Verschieben Sie den Regler nach links, um den Schwellenwert zu senken, oder nach rechts, um ihn zu erhöhen.

Wenn ein Dokument die festgelegte Qualität nicht erreicht, bietet DocBits drei Möglichkeiten:

* **Trotz geringer Qualität verarbeiten (Run Anyway):** Das Dokument wird unabhängig von seiner Qualität verarbeitet. Schlechte Scans können dann falsche Werte liefern.
* **Nach Bestätigung erneut ausführen (Run Again After Confirmation):** DocBits hält die Verarbeitung an und verlangt eine Bestätigung, bevor sie fortgesetzt wird.
* **Mit Fehlermeldung abbrechen (Throw Error):** Die Verarbeitung wird vollständig abgebrochen (mit Vorsicht verwenden: betroffene Dokumente werden nicht weiterverarbeitet). Eine Fehlermeldung weist darauf hin, dass das Dokument die erforderliche Qualität nicht erreicht.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-de.png" alt="OCR-Qualität mit dem eingestellten Mindestwert und der Auswahl, wie DocBits bei geringerer Dokumentqualität vorgeht."><figcaption><p>Der Qualitätsregler und der Umgang mit Dokumenten unterhalb des Schwellenwerts.</p></figcaption></figure>

## Allgemeine OCR-Einstellungen

<figure><img src="../../../.gitbook/assets/ocr-general-20261207-de.png" alt="Allgemeine OCR-Einstellungen mit den Schaltern E-Text verwenden und DESKEW verwenden sowie der Auswahl AI OCR Version"><figcaption><p>Die allgemeinen OCR-Einstellungen: E-Text, DESKEW und AI OCR Version.</p></figcaption></figure>

* **E-Text verwenden, falls verfügbar (Use E-Text if Available)**\
  E-Text ist der Text, der bereits in digital erzeugten („born-digital“) PDFs eingebettet ist. Wenn die Option aktiviert ist, prüft **DocBits** jede Seite: Seiten mit eingebettetem Text verwenden diesen Text statt OCR, während gescannte oder bildbasierte Seiten weiterhin per OCR gelesen werden. Das ist meist schneller, weil digitaler Text nicht erkannt werden muss. Ist der eingebettete Text eines PDFs unbrauchbar (zum Beispiel durch verstümmelte Zeichen), liest DocBits das Dokument stattdessen per OCR. Diese Einstellung ist standardmäßig eingeschaltet. Ausschalten schickt jede Seite durch OCR.
* **DESKEW verwenden, wenn verfügbar (Use DESKEW if Available)**\
  Diese Option korrigiert automatisch die Ausrichtung gescannter Dokumente. Das Geraderichten schiefer Bilder kann die OCR-Genauigkeit verbessern. Sie betrifft nur gescannte Seiten und kann ändern, wie diese gelesen werden.
*   **AI OCR Version**\
    Legt fest, welche Version der KI-Texterkennung von DocBits Ihre Dokumente liest. Neben den nummerierten Versionen (**1\_2**, **2\_0**, **2\_1**) können Sie **Nexus** oder **Nexus Classic** wählen.

    * **Nexus** ist die neue OCR-Version. Sie liest Text so, wie er gedruckt ist. Eine Dokumentnummer wie `D-64372` wird als ein einzelnes Element erkannt.
    * **Nexus Classic** liest dieselben Dokumente, behandelt Satzzeichen wie Bindestriche aber als eigene Elemente, sodass aus `D-64372` dann `D - 64372` wird.

    **Welche Version soll ich wählen?** Verwenden Sie für neue Einrichtungen **Nexus**. Wenn Sie bereits Extraktionsregeln haben, die mit einer früheren OCR-Version eingerichtet wurden, wählen Sie **Nexus Classic**. Ihre bestehenden Regeln funktionieren dann genau wie bisher, und Sie müssen sie nicht neu aufbauen.

    Sie können die Version auch wechseln, wenn die Ergebnisse nicht Ihren Erwartungen entsprechen oder Sie die OCR-Qualität untersuchen. Bewegen Sie den Mauszeiger über das Hilfesymbol neben **AI OCR Version**, um im Programm eine kurze Erklärung zu sehen. Ein Versionswechsel gilt für Dokumente, die danach verarbeitet werden, und kann die Werte ändern, die Extraktionsregeln finden.

    <figure><img src="../../../.gitbook/assets/ocr-version-nexus-de.png" alt="Allgemeine OCR-Einstellungen mit geöffneter Auswahl der AI OCR Version: 1_2, 2_0, 2_1, Nexus und Nexus Classic"><figcaption><p>Allgemeine OCR-Einstellungen mit geöffneter Auswahl der AI OCR Version: 1_2, 2_0, 2_1, Nexus und Nexus Classic</p></figcaption></figure>

## OCR-Einstellungen für Tabellen

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-de.png" alt="OCR-Einstellungen für Tabellen mit der Option, verfügbare KI-Daten für die Tabellenverarbeitung zu verwenden."><figcaption><p>OCR-Einstellungen für Tabellen mit der Option, verfügbare KI-Daten für die Tabellenverarbeitung zu verwenden.</p></figcaption></figure>

* **Verfügbare KI-Daten für Tabellen verwenden (Use AI Data for Tables if Available)**\
  Wenn die Option aktiviert ist, wird der Inhalt der Tabellenzellen (Spalten und Beträge) aus der KI-Texterkennung des Dokuments übernommen statt aus dem Text, den die Tabellenerkennung gefunden hat. Das gilt für Dokumente, die DocBits per OCR gelesen hat, etwa Scans. Bei Dokumenten, deren Text aus eingebettetem E-Text gelesen wurde, verwendet DocBits für Tabellen weiterhin den eingebetteten Text. Die Einstellung ist standardmäßig eingeschaltet. Wirken Tabellenwerte bei Scans falsch, vergleichen Sie das Ergebnis mit eingeschalteter und ausgeschalteter Einstellung an einigen typischen Dokumenten.

## OCR-Einstellungen für Kopffelder

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-de.png" alt="OCR-Einstellungen für Kopffelder mit regelbasierter Extraktion, KI-Extraktion und dem Hinweis zu ihrer Ausführungsreihenfolge."><figcaption><p>OCR-Einstellungen für Kopffelder mit regelbasierter Extraktion, KI-Extraktion und dem Hinweis zu ihrer Ausführungsreihenfolge.</p></figcaption></figure>

* **Regelbasierte Extraktion (Use Rules Extraction)**\
  DocBits verwendet Ihre vordefinierten Extraktionsregeln, um Kopffelder zu erkennen. Schalten Sie sie nur aus, wenn trainierte Regeln die Werte nicht bestimmen sollen.
* **KI-Extraktion (Use AI Extraction)**\
  DocBits erkennt und extrahiert Kopffelder mithilfe von KI. Schalten Sie sie nur aus, wenn KI-Werte für Kopffelder nicht verwendet werden sollen.

Sind beide Optionen aktiviert, extrahiert DocBits in dieser Reihenfolge: **Rules Extraction → AI Extraction**, also zuerst regelbasiert, danach per KI.

{% hint style="info" %}
Für beste Ergebnisse und ein konsistentes Verhalten aktivieren Sie beide Optionen. DocBits nutzt dann bei der Kopffeld-Extraktion regelbasierte und KI-basierte Methoden gemeinsam.
{% endhint %}

## Extraction Insights

Am Ende der Seite mit den OCR-Einstellungen enthält der Abschnitt **Extraction Insights** einen Schalter, **Show extraction insights panel**. Er ist standardmäßig ausgeschaltet und gilt für die gesamte Organisation.

Wenn Sie ihn einschalten, erhält die Seite der Feldvalidierung ein zusätzliches Symbol (Tooltip **Show extraction insights**), das den Bereich **Extraction insights** öffnet. Der Bereich erklärt, wie jedes Feld des geöffneten Dokuments extrahiert wurde, sodass Benutzer sehen, warum DocBits einen Wert gewählt hat:

* **Extraction method**: Eine Kennzeichnung an jedem Feld zeigt, wie der Wert gefunden wurde: **Trained rule**, **AI extracted**, **Calculated** (aus der Lieferantensuche berechnet) oder **From e-invoice** (direkt aus dem XML eines elektronischen Dokuments gelesen).
* **Confidence**: Jedes Feld zeigt eine Konfidenzstufe von **Low confidence** und **Worth checking** bis **Likely correct**, **Confident** und **Highly confident**. Mit **Sort by → Needs attention** listen Sie zuerst die Felder auf, die einen zweiten Blick verdienen.
* **Technical details**: **Show technical details** zeigt die zutreffende Regel, ihre Bewertung und die zugrunde liegenden Komponenten (**Label match**, **Context pattern**, **Coordinates**, **Final confidence**), den Trainingsverlauf und die konkurrierenden Kandidatenregeln.
* **Filter and sort**: Geben Sie in **Filter fields…** einen Text ein, um die Liste einzugrenzen, und sortieren Sie nach Dokumentreihenfolge, Feldname, Aufmerksamkeitsbedarf oder höchster Konfidenz.
* **Refresh**: Lädt die Insights des aktuellen Dokuments neu.
* **Clean up duplicates**: Erscheint, wenn Felder mehr als eine Regel haben. Nach Ihrer Bestätigung behält DocBits die gewinnende Regel jedes Felds und löscht die Duplikate. Ein Administrator kann gelöschte Regeln wiederherstellen.

Hat ein Dokument noch keine Extraktionsdaten, zeigt der Bereich **No extraction data available**.

{% hint style="info" %}
Der Bereich erklärt nur eine Extraktion, die bereits stattgefunden hat. Ein- oder Ausschalten ändert nicht, wie Dokumente verarbeitet werden.
{% endhint %}

Die Begrenzung der Seitenanzahl, die per OCR erkannt werden, gehört nicht zu dieser Seite. Es ist die Einstellung **Pages to process** unter [Klassifizierung und Extraktion](classification-and-extraction/README.md#dokumentverarbeitung).
