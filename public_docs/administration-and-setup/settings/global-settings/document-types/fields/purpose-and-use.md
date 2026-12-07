# Zweck und Verwendung

Die **Feldeinstellungen** steuern je Dokumenttyp, wie jedes Feld bei der Verarbeitung und Validierung behandelt wird: ob es gefüllt sein muss, ob Benutzer es sehen oder bearbeiten dürfen, ob eine Person es bestätigen muss und wie sicher die Erkennung sein muss, bevor ein Wert ohne Warnung akzeptiert wird.

Öffnen Sie die Seite unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Felder**.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-de.png" alt="Seite Feldeinstellungen des Dokumenttyps Rechnung mit den Erkennungsreglern oben und der Gruppe Details der Rechnung mit einer Zeile je Feld darunter"><figcaption><p>Feldeinstellungen des Dokumenttyps Rechnung: oben die Erkennungsregler, darunter eine Zeile je Feld.</p></figcaption></figure>

## Wann Sie Feldeinstellungen ändern

* Ein Wert fehlt regelmäßig oder ist falsch und Benutzer dürfen ein Dokument nicht ohne ihn abschließen können: Markieren Sie das Feld als **Erforderlich**.
* Ein Wert muss immer von einer Person geprüft werden, zum Beispiel ein Betrag, der ausgezahlt wird: Verwenden Sie **Überprüfung erforderlich**.
* Ein Wert wird nur zur Information angezeigt oder von einem Skript gefüllt: Verwenden Sie **Schreibgeschützt** oder **Versteckt**.
* Zu viele oder zu wenige Felder werden mit einer Warnung wegen niedriger Konfidenz oder niedrigem Abgleich markiert: Passen Sie die Schwellenwerte für **OCR** und **MATCH SCORE** an.

## Was Sie beachten sollten

* Eine Änderung gilt nur für den ausgewählten Dokumenttyp. Andere Dokumenttypen behalten ihre eigenen Einstellungen.
* Änderungen in den Feldzeilen werden angewendet, wenn Sie auf **Einstellungen speichern** klicken. **Standardeinstellungen wiederherstellen**, **Feld erstellen** und **Neue Gruppe erstellen** wirken sofort.
* Einstellungen wie **Erforderlich** und **Überprüfung erforderlich** ändern, was Benutzer tun müssen, bevor ein Dokument validiert werden kann. Prüfen Sie nach jeder Änderung einige echte Dokumente, idealerweise zuerst in einer Testorganisation.

Die Einzelheiten jeder Spalte beschreiben [Felder](README.md) und [Feldeigenschaften konfigurieren](configuring-field-properties-1.md).
