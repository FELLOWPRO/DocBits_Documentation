# Prüfung je Dokumenttyp

Administratoren legen für jeden Dokumenttyp fest, ob DocBits eingehende E-Rechnungen prüft und ob eine fehlgeschlagene Prüfung das Dokument blockiert. Jede Änderung wird bestätigt und im [Änderungsprotokoll](validation-change-log.md) festgehalten.

> Nur **Organisationsadministratoren** können diese Einstellungen ändern.

## Die Tabelle

Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → E-Dokumente → E-Rechnungs-Prüfung**. Der Tab **Regeln und Richtlinie** beginnt mit der Tabelle **Prüfung je Dokumenttyp**.

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-de.png" alt="Die Tabelle Prüfung je Dokumenttyp mit den Schaltern Aktiviert und Blockierend und den akzeptierten Versionen und Profilen der Zeile Invoice"><figcaption><p>Die Tabelle mit den Schaltern Aktiviert und Blockierend.</p></figcaption></figure>

Die Tabelle hat vier Spalten: **Dokumenttyp**, **Aktiviert**, **Blockierend** und **Akzeptierte Versionen Und Profile**. Dokumenttypen werden mit ihren Anzeigenamen angezeigt, zum Beispiel Rechnung oder Gutschrift.

| Schalter | Was er bewirkt |
| --- | --- |
| **Aktiviert** | DocBits prüft jede eingehende E-Rechnung dieses Dokumenttyps und speichert einen [Prüfbericht](validation-report.md). |
| **Blockierend** | Bei eingeschalteter Prüfung können Sie die Verarbeitung bei fachlichen Fehlern stoppen. Warnungen allein halten die Rechnung nicht auf. |

Beide Schalter zeigen **Ein** oder **Aus**. Die Spalte **Akzeptierte Versionen Und Profile** zeigt die akzeptierten XRechnung-Versionen und ZUGFeRD-/Factur-X-Profile, die für den Dokumenttyp gelten, so wie sie unter [Validierungs-Setup und akzeptierte Versionen](validation-setup.md) festgelegt sind. Hat ein Dokumenttyp Einstellungen für Untertypen, zeigt die Tabelle daneben den Hinweis „Einstellungen für Untertypen haben Vorrang vor dieser Richtlinie.“

## Beispiel mit fehlender Käuferreferenz

Eine XRechnung enthält keine Käuferreferenz. Für dieses Beispiel gilt `BR-DE-15` als Fehler. Alle übrigen Prüfungen bestehen.

| Aktiviert | Blockierend | Was mit der Rechnung passiert |
| --- | --- | --- |
| Aus | Aus | DocBits überspringt die E-Rechnungsprüfung. |
| Ein | Aus | Der Fehler steht im Bericht. Die Rechnung läuft weiter. |
| Ein | Ein | Die E-Rechnungsprüfung stoppt die Verarbeitung. Öffnen Sie die [Fehleransicht](validation-error-screen.md). |

Wenn ein Untertyp anders reagiert als erwartet, prüfen Sie zuerst dessen eigene Einstellungen. Kontrollieren Sie auch die [Antworten im Assistenten](validation-questions.md). Im Modus **Nur protokollieren** blockiert die Prüfung keine Rechnung.

## Eine Einstellung ändern

1. Wählen Sie den Schalter, den Sie ändern möchten.
2. DocBits zeigt **Änderung der Prüfung bestätigen** mit dem Dokumenttyp und der Änderung, zum Beispiel _Rechnung: Blockierend → Ein_, und eine Zeile, die sagt, was geschieht, zum Beispiel dass neue Dokumente dieses Typs geprüft werden.

<figure><img src="../../../../../.gitbook/assets/einvoice-confirm-dialog-20261207-de.png" alt="Der Dialog Änderung der Prüfung bestätigen für Invoice: Blockierend zu Aus, mit den Schaltflächen Abbrechen und Änderung bestätigen"><figcaption><p>Jede Änderung braucht eine Bestätigung</p></figcaption></figure>

3. Lesen Sie den Hinweis: **Bereits gespeicherte Prüfberichte bleiben unverändert.** Die Änderung gilt nur für neue Prüfungen, auch bei einem Neustart der Verarbeitung eines Dokuments.
4. Wählen Sie **Änderung bestätigen** oder **Abbrechen**, um die alte Einstellung zu behalten.

Fehlt Ihnen die Berechtigung, zeigt DocBits eine Meldung, dass ein Organisationsadministrator erforderlich ist, und nichts ändert sich.

## Verwandte Seiten

* [E-Rechnungs-Prüfung](./)
* [Änderungsprotokoll](validation-change-log.md)
* [Validierungs-Setup und akzeptierte Versionen](validation-setup.md)
* [Prüfbericht](validation-report.md)
* [E-Rechnungs-Validierung aktivieren oder deaktivieren](../#e-rechnungs-validierung-aktivieren-oder-deaktivieren)
