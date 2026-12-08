# Regel-Schweregrade

Jede Validierungsregel hat einen Schweregrad. Sie können den Schweregrad jeder Regel für Ihre Organisation ändern, zum Beispiel um ein kleines Formatierungsproblem eines guten Lieferanten zu tolerieren. Diese Seite gehört zur [E-Rechnungs-Prüfung](./). Nur Organisationsadministratoren können die Schweregrade ändern.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207-de.png" alt="Die Karte Was bedeuten diese Schweregrade und darunter die Regeltabelle mit Filtern, dem Link zum Zurücksetzen und dem Schweregrad-Dropdown je Regel"><figcaption><p>Die Schweregrad-Erklärung und die Regeltabelle mit dem Schweregrad-Dropdown je Regel</p></figcaption></figure>

## Die Regeltabelle

Die Regeltabelle am Ende des Tabs **Regeln und Richtlinie** listet jede Validierungsregel auf (mehr als 1.600). Grenzen Sie sie mit den Filtern ein:

| Filter | Verwendung |
| --- | --- |
| **Prüfebene** | Die Prüfgruppe, zu der eine Regel gehört, zum Beispiel _PDF format L0_. |
| **Profil** | Das E-Rechnungs-Profil, für das die Regel gilt. |
| **Version** | Die Version des Standards, für die die Regel gilt. |
| **Code oder Feld suchen** | Eine Regel über ihren Code oder das geprüfte Rechnungsfeld finden. |

Jede Zeile zeigt **Prüfebene**, **Code**, **Profil**, **Version**, **Feld** und den **Schweregrad**. Öffnen Sie den Pfeil **Details** am Zeilenanfang, um zu lesen, was die Regel prüft.

## Einen Schweregrad ändern

Wählen Sie im Dropdown **Schweregrad** der Regel einen neuen Wert. Die Optionen sind **Kritischer Fehler**, **Fehler**, **Warnung** und **Hinweis**. Unter dem Dropdown zeigt die Tabelle den **Standard**-Schweregrad der Regel, sodass Sie immer sehen, worauf Sie zurückkehren würden.

* **Zweck:** die Strenge einzelner Regeln an Ihren Prozess und Ihre Lieferanten anpassen.
* **Wirkung:** Die Änderung gilt nur für Ihre Organisation und für neue Prüfungen. Stufen Sie eine Regel zum Beispiel von **Fehler** auf **Warnung** herab, stoppt ein Befund dieser Regel das Dokument nicht mehr; er erscheint nur noch im Prüfbericht. Bereits gespeicherte Berichte ändern sich nicht.
* **Mindeststufe:** Einige Regeln können nicht unter **Kritischer Fehler** oder **Fehler** gesenkt werden. Die Tabelle zeigt dann den Hinweis „Mindeststufe Kritischer Fehler: Eine niedrigere Stufe ließe ein ungeprüftes Dokument als gültig gelten.“ Diese Regeln stoppen die Prüfung selbst; eine niedrigere Stufe würde ein Dokument durchlassen, das nicht geprüft wurde.
* **Standard:** die von den Standards definierten Schweregrade. Jede geänderte Regel wird im [Änderungsprotokoll](validation-change-log.md) festgehalten.

## Zurücksetzen

Der rote Link **Alle Regelanpassungen zurücksetzen (n)** über der Tabelle setzt jede geänderte Regel auf ihren Standard zurück. `n` ist die Anzahl der Regeln, die Sie geändert haben. Nutzen Sie ihn, wenn die Einstellungen unübersichtlich geworden sind. Entfernte Anpassungen erscheinen im [Änderungsprotokoll](validation-change-log.md) mit der Aktion **Regelanpassung entfernt**.

{% hint style="warning" %}
Stufen Sie eine Regel nur herab, wenn Sie sicher sind, dass der Befund für Ihren Prozess harmlos ist. Die Regeln stammen aus den offiziellen Standards. Wenn Sie den Schweregrad einer Regel senken, werden Rechnungen akzeptiert, die gegen den Standard verstoßen; das kann relevant sein, wenn die Rechnung rechtlich gültig sein muss, zum Beispiel für steuerliche Zwecke.
{% endhint %}

## Bedeutung der Schweregrade

Die Bedeutung von **Kritischer Fehler**, **Fehler**, **Warnung** und **Hinweis** ist unter [Validierungs-Setup und akzeptierte Versionen](validation-setup.md#schweregrade) und in der Karte **Was bedeuten diese Schweregrade?** auf der Seite erklärt. Ein geänderter Schweregrad erscheint außerdem im [Prüfbericht](validation-report.md) in der Spalte **Ihre Organisation**.

Hinweis: Wenn Sie den Setup-Assistenten erneut ausführen, [ersetzt er alle manuellen Schweregrad-Änderungen](validation-setup.md#validierungs-setup).
