# Regelausführungsprotokolle

Die **Regelausführungsprotokolle** zeigen, was Ihre Regeln mit einem Dokument gemacht haben. Für jede Auswertung einer Regel, die ihre Ausführung aufzeichnet, hält das Protokoll das Ergebnis, das Dokument, die Regel und den Grund fest. Damit finden Sie heraus, warum eine Validierungsregel ausgelöst wurde oder stumm blieb, warum eine Transformationsregel einen Wert geändert hat oder übersprungen wurde und warum eine Layout-Auswahlregel ein Layout gewählt hat oder nicht.

Dieselbe Seite bedient drei Arten von Regeln:

* [Benutzerdefinierte Validierungsregeln](custom-validation-rules.md)
* [Transformationsregeln](transformation-rules/README.md)
* [Layout-Auswahlregeln](layout-manager/layout-selection-rules.md)

## Wann eine Regel protokolliert wird

Eine Regel schreibt nur dann Protokolleinträge, wenn ihre Option **Log execution** eingeschaltet ist. Die Option wird je Regel gesetzt und ist **standardmäßig aus**, sodass eine neue Regel keine Spur hinterlässt, bis Sie sie einschalten. Ist sie eingeschaltet, wird jede Auswertung dieser Regel aufgezeichnet, auch die Auswertungen, in denen die Regel nicht zutraf. Bei Regeln, die je Tabellenzeile laufen, kann ein Eintrag je Zeile geschrieben werden.

{% hint style="warning" %}
Schalten Sie **Log execution** ein, solange Sie eine Regel analysieren, und danach wieder aus. Die Protokolltabelle wächst mit jeder Auswertung. Wir haben keine automatische Aufbewahrungsfrist und keine automatische Bereinigung für diese Einträge gefunden, und die Seite bietet keine Möglichkeit, sie zu löschen. Eine dauerhaft protokollierte Regel bei einem Dokumenttyp mit hohem Volumen erzeugt sehr viele Einträge.
{% endhint %}

## Die Protokolle öffnen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie auf der Karte des Dokumenttyps **Logs**.

Der Link **Logs** erscheint auf der Karte nur, wenn für den Dokumenttyp mindestens eine der Regelfunktionen aktiv ist: Layouts verwalten, Benutzerdefinierte Validierungsregeln oder Transformationsregeln. Schalten Sie sie in den **Weiteren Einstellungen** des Dokumenttyps ein (Zahnradsymbol). Die Protokolle gehören immer zu einem Dokumenttyp: Jede Suche ist auf den Dokumenttyp der Seite begrenzt.

Administratoren haben einen zweiten Zugang vom **Dashboard** aus. Die Zeilenaktion **Regelausführungsprotokolle** eines Dokuments öffnet dieselbe Liste in einem Vollbilddialog. Dokument und Dokumenttyp sind bereits ausgefüllt, die Suche ist auf **Document** und der Regeltyp auf **Validation** gestellt; ändern Sie den Regeltyp, um die anderen Regeln für dasselbe Dokument zu sehen. Die Aktion wird nur angezeigt, wenn für den Dokumenttyp eine der Regelfunktionen aktiv ist.

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-dashboard-dialog-20261207-de.png" alt="Der Dialog Regelausführungsprotokolle, aus einem Dokument im Dashboard geöffnet, mit ausgefüllten Filtern"><figcaption><p>Dieselbe Liste als Vollbilddialog, geöffnet über die Zeilenaktion Regelausführungsprotokolle im Dashboard.</p></figcaption></figure>

Die Seite ist schreibgeschützt. Sie erlaubt weder, Einträge zu exportieren, noch sie zu ändern oder zu löschen.

## Suchen und filtern

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-page-20261207-de.png" alt="Die Seite Regelausführungsprotokolle mit den Suchfiltern Finden durch, Regeltyp, Ergebnis, Ausgeführt, Von Datum und Miteinander ausgehen über der Tabelle der Protokolleinträge"><figcaption><p>Die Seite Regelausführungsprotokolle: oben die Filter, darunter eine Zeile pro Auswertung. Solange nicht gesucht wurde, nennt die Tabelle, was einzugeben ist.</p></figcaption></figure>

Der Kopf zeigt den Titel, den Dokumenttyp und nach einer gültigen Suche die Anzahl der Protokolleinträge. Die Aktualisieren-Schaltfläche lädt die Liste neu.

DocBits listet nicht alle Einträge eines Dokumenttyps auf einmal auf. Sie legen zuerst fest, wonach gesucht wird.

| Filter | Was er bewirkt |
| --- | --- |
| **Finden durch** | Legt fest, wie Sie suchen: **Rule key**, **Rule ID** oder **Document**. |
| Suchfeld | Geben Sie den Wert ein. Seine Beschriftung folgt **Finden durch** (Regelschlüssel, Regel-ID oder Dokument-ID). Die Suche startet kurz, nachdem Sie aufgehört haben zu tippen. Ein Wert ist erforderlich. |
| **Regeltyp** | **All**, **Validation**, **Transformation** oder **Layout selection**. Bei einer Suche nach **Document** ist der **Regeltyp** erforderlich. |
| **Ergebnis** | Begrenzt die Liste auf ein Ergebnis, zum Beispiel **failed**. Siehe die Tabelle der Ergebnisse unten. |
| **Ausgeführt** | **All**, **Executed** oder **Not executed**. |
| **Von Datum** / **Miteinander ausgehen** | Begrenzt die Liste nach dem Zeitpunkt der Auswertung. **Miteinander ausgehen** ist die Beschriftung des Bis-Datums in der Oberfläche. Beide Tage sind vollständig eingeschlossen, von 00:00:00 bis 23:59:59 UTC. Liegt **Von Datum** nach dem Bis-Datum, zeigt die Seite einen Fehler. |

Solange Sie keinen Wert eingegeben haben, zeigt die Tabelle, was fehlt, zum Beispiel *Search for a rule key, rule ID or document* oder *Choose a rule type*. Wenn nichts passt, zeigt sie *No rule execution logs found*.

## Ergebnisse

Das **Ergebnis** hängt von der Art der Regel ab. Der Filter bietet alle Werte an, unabhängig vom Regeltyp.

| Regeltyp | Ergebnisse |
| --- | --- |
| Validierung | **passed**, **failed**, **skipped** |
| Transformation | **applied**, **no_change**, **skipped** |
| Layout-Auswahl | **matched**, **not_matched** |

**Ausgeführt** sagt Ihnen, ob die Logik der Regel gelaufen ist. Eine Regel, deren **Applies when**-Bedingung das Dokument ausschließt, wird als nicht ausgeführt protokolliert.

## Die Tabelle

Die neuesten Einträge stehen zuerst. Die Tabelle ist nicht sortierbar und hat keine Spaltenfilter. Sie können 10, 25 (Standard) oder 50 Einträge pro Seite anzeigen.

| Spalte | Bedeutung |
| --- | --- |
| **Executed At** | Wann die Regel ausgewertet wurde. |
| **Outcome** | Das Ergebnis, als farbige Beschriftung dargestellt. |
| **Rule** | Der Regelschlüssel und der Regeltyp. |
| **Scope** | Wo die Regel wirkt, zum Beispiel ein Kopffeld oder eine Tabellenspalte. |
| **Document ID** | Das Dokument und sein Dokumenttyp. Wird bei einer Suche nach Dokument ausgeblendet, weil jede Zeile zum selben Dokument gehört. |
| **Row** | Die Tabellenzeile, bei Regeln, die je Zeile laufen. |
| **Severity** | Der Schweregrad der Regel, bei Validierungsregeln. |

## Details eines Eintrags

Wählen Sie eine Zeile, um die Details rechts auf der Seite zu öffnen.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="Die Details eines Protokolleintrags einer übersprungenen Transformationsregel, mit der Bedingungsspur in den Log Details"><figcaption><p>Die Details eines Eintrags. Die Spur zeigt, dass die Regel <code>abcd</code> erwartete und im Dokument <code>911892112</code> fand.</p></figcaption></figure>

Die Details listen diese Felder auf: **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** und **created_by**. Bei Einträgen, die die Regel-Engine selbst geschrieben hat, steht als Ersteller **Rule engine**.

**Log Details** zeigt den vollständigen Datensatz als JSON. Hat die Regel eine **Applies when**-Bedingung, enthält der Datensatz die **Bedingungsspur**: ein Element je Bedingungszeile mit dem Operator, dem Feld, dem erwarteten Wert, dem tatsächlichen Wert des Dokuments und dem Ergebnis der Prüfung. Wie Sie sie lesen, steht unter [Die Bedingungsspur in den Protokollen lesen](rule-conditions-applies-when.md#die-bedingungsspur-in-den-protokollen-lesen).

## Typische Fragen

| Frage | So finden Sie die Antwort |
| --- | --- |
| Warum wurde bei einem Dokument ein Validierungsfehler angezeigt? | Suchen Sie nach **Document**, wählen Sie den **Regeltyp** **Validation**, filtern Sie das **Ergebnis** auf **failed** und öffnen Sie den Eintrag. |
| Warum hat eine Regel nicht gegriffen? | Filtern Sie **Ausgeführt** auf **Not executed** oder das **Ergebnis** auf **skipped** und lesen Sie die Bedingungsspur. |
| Hat meine Transformation etwas geändert? | Suchen Sie nach **Rule key** und vergleichen Sie **applied** und **no_change**. |
| Welches Layout wurde gewählt? | Wählen Sie den **Regeltyp** **Layout selection** und prüfen Sie, welche Regel **matched** zeigt. |

## Verwandte Seiten

* [Benutzerdefinierte Validierungsregeln](custom-validation-rules.md)
* [Transformationsregeln](transformation-rules/README.md)
* [Regelbedingungen (Applies when)](rule-conditions-applies-when.md)
* [Layout-Auswahlregeln](layout-manager/layout-selection-rules.md)

**Welche Regel hat das Feld markiert?** · [Fehleranalyse](../../../../practice/50-cases.md#set-6) · [Senior Consulting · eine Regel nachvollziehen](../../../../practice/50-cases.md#chat-3)
