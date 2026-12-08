# Vertex Tax Verifizierung

Die Vertex Tax Verifizierung vergleicht die Steuer, die ein Lieferant auf einer Rechnung berechnet hat, mit der Steuer, die Vertex für dieselben Positionen berechnet. DocBits fordert die Berechnung bei Vertex an, zeigt dem Benutzer beide Beträge an und stoppt das Dokument, wenn die Steuer des Lieferanten zu hoch ist.

## So funktioniert es

1. Das Dokument erreicht den Auslösepunkt. Sie wählen ihn in den Vertex-Tax-Einstellungen: **Vor dem Export** (Standard) oder **Vor der Genehmigung**.
2. DocBits sendet die Rechnungspositionen an Vertex und erhält die berechnete Steuer.
3. DocBits schreibt das Ergebnis zurück ins Dokument: den **Vertex-Steuerbetrag** und den **Vertex-Steuersatz** pro Position sowie die Kopfsummen **Verkäufersteuer** (die auf der Rechnung berechnete Steuer), **Vertex Tax**, die Zwischensumme und die **Varianz**.
4. DocBits vergleicht die Verkäufersteuer mit der Vertex-Steuer:

| Situation | Ergebnis |
| --------- | -------- |
| Die Verkäufersteuer liegt um **mehr als die Varianzschwelle** über der Vertex-Steuer | Das Dokument wird abgelehnt. Sein Status wird **Vertex-Steuer abgelehnt**. |
| Die Verkäufersteuer ist höher, aber **innerhalb der Schwelle** | Das Dokument wird akzeptiert. |
| Die Verkäufersteuer entspricht der Vertex-Steuer | Das Dokument wird akzeptiert. |
| Die Verkäufersteuer ist **niedriger** als die Vertex-Steuer | Das Dokument wird akzeptiert und der fehlende Betrag wird abgegrenzt. |

Die Ergebnismeldung nennt die Beträge, zum Beispiel: *Rejected: vendor tax $380.00 exceeds Vertex calculated tax $140.00 by $240.00 (171.4%), above configured threshold of $25.00.*

Benutzer öffnen das Ergebnis über das Vertex-Symbol in der Dashboard-Zeile des Dokuments. Der Bildschirm **Vertex Tax Verifizierung** zeigt ein Banner (**Überprüfung fehlgeschlagen** mit der Meldung oder **Verifizierung erfolgreich**), die Felder des von Ihnen gestalteten Layouts und die Vertex-Tabellen mit der Steuer pro Position.

Der Bildschirm bietet außerdem die beiden Layout-Schaltflächen, die das Dokument weiterführen oder zurückgeben:

* Eine Schaltfläche **Approve** startet die normale Freigabe: Das Dokument geht in die Genehmigung, wenn für den Dokumenttyp eine Genehmigung aktiviert ist, andernfalls wird es exportiert.
* Eine Schaltfläche **Restart workflow** schickt das Dokument zurück in die Validierung. Offene Genehmigungsaufgaben für das Dokument werden abgelehnt und der Bildschirm der Feldvalidierung öffnet sich, sodass ein Benutzer die Rechnung korrigieren kann, bevor sie erneut geprüft wird.

Welche der beiden Schaltflächen ein Benutzer sieht, hängt von dem Layout ab, das Sie für den Dokumenttyp gestaltet haben.

{% hint style="info" %}
Die Verifizierung läuft nur für Dokumenttypen, die eine Exportkonfiguration vom Typ **Vertex** haben. Ohne eine solche läuft das Dokument ohne Verifizierung weiter.
{% endhint %}

## Die Integration einrichten

Öffnen Sie **Einstellungen** → **Drittanbieter-Integrationen** → **Vertex Tax** (Seitenleistengruppe **System & Administration**). Sie können auch auf der Karte **Vertex Tax Integration** unter **Einstellungen** → **Module** → **Bestellung & Finanzen** auf **Vertex Tax öffnen** klicken; diese Karte zeigt nur diesen Verweis und enthält selbst keine Einstellungen.

<figure><img src="../../../../../.gitbook/assets/vertex-third-party-integration-20261207-de.png" alt="Die Seite Drittanbieter-Integrationen mit der Karte Vertex Tax mit Status und Hostname sowie der Karte Integration hinzufügen. Der Hostname ist ein Platzhalter."><figcaption><p>Die Verbindung zu Vertex wird unter <strong>Einstellungen → Drittanbieter-Integrationen</strong> geführt (der Hostname ist ein Platzhalter).</p></figcaption></figure>

1. Schalten Sie **Vertex Tax Integration** ein. Die Funktion benötigt das Vertex-Steuer-Abonnement.
2. Geben Sie die **Basis-URL** Ihres Vertex-Token-Endpunkts, Ihre **Client-ID** und Ihr **Kundengeheimnis** ein.
3. Klicken Sie auf **Verbindung testen** und dann auf **Speichern**.
4. Legen Sie die Toleranz und den Auslöser fest:
   * **Varianztyp:** **Festbetrag** oder **Prozent**.
   * **Varianzschwelle:** Die Abweichung, die noch akzeptiert wird. Der Standard ist ein Festbetrag von 25. Im Prozentmodus geben Sie den Wert als Dezimalzahl ein, zum Beispiel 0,05 für 5 %.
   * **Varianzmodus:** Legt fest, welche Abweichungen abgelehnt werden können. Standardmäßig wird nur eine Verkäufersteuer abgelehnt, die **höher** ist als die Vertex-Steuer (Überberechnung); eine niedrigere Verkäufersteuer wird akzeptiert und der fehlende Betrag abgegrenzt. Die Alternative **Reject over- and under-charges** wendet die Schwelle in beiden Richtungen an, sodass auch eine zu niedrige Verkäufersteuer abgelehnt wird. Wählen Sie sie nur, wenn Ihr Steuerteam auch Unterberechnungen erkennen möchte.
   * **Verifizierungsauslöser:** **Vor dem Export** oder **Vor der Genehmigung**. Bei **Vor der Genehmigung** läuft die Prüfung während der Verarbeitung des Dokuments, bevor es zur Genehmigung geht. Schlägt die Prüfung selbst fehl, erhält das Dokument den Status **Exportfehler**.

Fügen Sie dann für den Dokumenttyp eine Exportkonfiguration vom Typ **Vertex** hinzu (**Einstellungen** → **Export**). Sie verwendet eine TOML-Mapping-Datei.

## Das Verifizierungsformular gestalten

Die Felder, die Benutzer im Verifizierungsbildschirm sehen, werden pro Dokumenttyp gestaltet.

1. Öffnen Sie **Einstellungen** → **Dokumentenverarbeitung** → **Dokumenttypen**, wählen Sie den Dokumenttyp aus und klicken Sie auf das Zahnradsymbol (**Weitere Einstellungen**).
2. Öffnen Sie die Karte **Vertex Tax Verifizierung** und klicken Sie auf **Steuerprüfung für Design Vertex**.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification-de.png" alt="Die Karte Vertex Tax Verifizierung in den Dokumenttyp-Einstellungen"><figcaption><p>Die Karte Vertex Tax Verifizierung.</p></figcaption></figure>

Der Layout Builder öffnet sich mit dem Layouttyp **Vertex Tax Verifizierung**. Ziehen Sie Gruppen und Felder in das Formular, zum Beispiel **Details der Rechnung** mit Rechnungsnummer, Datum und Lieferdatum. Das **Vertex-Tabellen-Panel** zeigt den Steuervergleich und die Positionen mit der Vertex-Steuer pro Position. Es ist Teil des Layouts.

<figure><img src="../../../../../.gitbook/assets/vertex-layout-builder-de.png" alt="Der Layout Builder für das Layout Vertex Tax Verifizierung mit einer Gruppe und dem Vertex-Tabellen-Panel"><figcaption><p>Ein Layout Vertex Tax Verifizierung mit der Gruppe Rechnungsdetails und dem Vertex-Tabellen-Panel.</p></figcaption></figure>

Wie der Layout Builder funktioniert, erfahren Sie im [Layout Manager](../layout-manager/README.md).
