# Export nicht übereinstimmender PO-Zeilen

Standardmäßig werden nur Bestellzeilen exportiert, die einer Zeile des Dokuments zugeordnet sind. Schalten Sie **Export nicht übereinstimmender PO-Zeilen** ein, wenn der Export **alle** Zeilen der Bestellung enthalten muss, auch Zeilen, die der Lieferant nicht bestätigt oder nicht in Rechnung gestellt hat. Die Option erzeugt keine zusätzlichen Zuordnungen. Wenn Sie sie einschalten, werden nicht zugeordnete Zeilen ebenfalls an den Infor ERP / SAP-Export gesendet; prüfen Sie daher den empfangenden Prozess, bevor Sie sie aktivieren.

## Wo Sie die Einstellung finden

Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**Weitere Einstellungen**), öffnen Sie den Abschnitt **Bestellung** und schalten Sie **Export nicht übereinstimmender PO-Zeilen** ein.

![Schalter Export nicht übereinstimmender PO-Zeilen in der ausgeschalteten Stellung, mit einem Pfeil darauf](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252F1oYek9ovYpdxvJfOQLPf%252Fimage.png%3Falt%3Dmedia%26token%3D469348b8-eaad-4887-805a-ca14d573a227\&width=768\&dpr=4\&quality=100\&sign=d0b89044\&sv=2)

## So funktioniert es

* **Wenn deaktiviert**, werden nur Bestellzeilen exportiert, die einer Zeile des Dokuments zugeordnet sind.
* **Wenn aktiviert**, werden alle Bestellzeilen exportiert, auch wenn sie nicht zugeordnet sind.

## Beispiel

Eine Bestellung hat drei Zeilen, aber der Lieferant sendet eine Auftragsbestätigung mit nur einer Zeile, und Sie ordnen diese Zeile einer Bestellzeile zu. Die verbleibenden zwei Bestellzeilen werden

* **vom Export ausgeschlossen**, wenn die Einstellung deaktiviert ist,
* **in den Export aufgenommen**, wenn die Einstellung aktiviert ist.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-de-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-de-light-20261029.png" alt="Exportumfang bei drei Bestellzeilen, von denen eine zugeordnet ist"></picture><figcaption><p>Der Exportumfang bei drei Bestellzeilen, von denen eine zugeordnet ist.</p></figcaption></figure>

**Passende Anleitungen** · [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md) · [Toleranzen und PO-Vergleich mit eindeutiger Referenz](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
