# Aktionen verwenden

Das Menü **Aktionen** eines Untertyps bietet außerdem **Kopieren** und **Löschen**. Sie öffnen es unter **Settings → Document Processing → Document Types → Dokument-Untertypen** in der Zeile des Untertyps. Die übrigen Einträge (**Felder**, **Layout Builder**, **Skripte**) sind unter [Untertypen konfigurieren](configure-subtypes.md) beschrieben.

## Einen Untertyp kopieren

Verwenden Sie **Kopieren**, wenn ein neuer Untertyp von einem vorhandenen ausgehen soll, zum Beispiel eine zweite Lieferantenvariante mit kleinen Unterschieden.

1. Öffnen Sie in der Zeile des Untertyps **Aktionen** und wählen Sie **Kopieren**.
2. Behalten Sie im Dialog **Unterdokumenttyp klonen** den vorgeschlagenen Namen (er endet auf `_copy`) oder geben Sie einen aussagekräftigeren ein.
3. Wählen Sie **Speichern**, um die Kopie anzulegen, oder **Abbrechen**, um den Dialog ohne Kopie zu verlassen.

Die Kopie übernimmt Felder, Feldeinstellungen und Layouts des Originals. Skripte werden **nicht** kopiert; hängen Sie sie unter **Skripte** erneut an die Kopie an. Der Titel der Kopie ist zunächst identisch mit ihrem Namen; ändern Sie ihn unter **Bearbeiten**, wenn Sie einen anderen Anzeigenamen möchten. Änderungen an der Kopie ändern das Original nicht.

## Einen Untertyp löschen

1. Öffnen Sie in der Zeile des Untertyps **Aktionen** und wählen Sie **Löschen**.
2. Bestätigen Sie die Rückfrage mit **Löschen**.

{% hint style="warning" %}
Das Löschen entfernt nur den Untertyp selbst; der übergeordnete Dokumenttyp und seine Dokumente werden nicht gelöscht. Löschen Sie einen Untertyp nur, wenn er nicht mehr benötigt wird, und prüfen Sie vorher, ob Dokumente oder Lieferanten ihn noch verwenden. Die Oberfläche bietet kein Rückgängigmachen; wenn Sie nur etwas ausprobieren möchten, verwenden Sie **Kopieren** und arbeiten Sie an der Kopie.
{% endhint %}
