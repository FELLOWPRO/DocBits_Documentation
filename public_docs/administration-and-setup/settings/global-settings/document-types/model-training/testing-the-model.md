# Das Modell testen

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-de-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-de-light-20261029.png" alt="Diagramm des Tests: ein unabhängiges Testdokument hochladen und das Ergebnis lesen"></picture><figcaption><p>Mit unabhängigen Testdokumenten auswerten</p></figcaption></figure>

Die **Test-Klassifizierung** prüft, welchen Dokumenttyp und welche Origin DocBits einem Dokument zuordnet. Verwenden Sie sie nach jedem Training, um zu sehen, ob das Modell Ihre Dokumente richtig erkennt.

Testen Sie mit Dokumenten, die **nicht** für das Training verwendet wurden, sonst sagt das Ergebnis wenig über neue Dokumente aus.

## Einen Test durchführen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps, den Sie testen möchten, **Modell Training**.
2. Klicken Sie auf **Test-Klassifizierung**.
3. Ziehen Sie ein PDF in den Dialog oder wählen Sie es über das Upload-Feld aus.
4. Warten Sie auf das Ergebnis.

<figure><img src="../../../../../.gitbook/assets/model-training-test-success-20261207-de.png" alt="Dialog Test-Klassifizierung mit der hochgeladenen Datei invoice-demo.pdf und dem Ergebnis Status Success, Doc Type INVOICE mit Score 53 Prozent, Doc Locale de_DE mit Score 72 Prozent"><figcaption><p>Ein erfolgreicher Test zeigt den Status, den Dokumenttyp und die Origin mit ihren Scores.</p></figcaption></figure>

## Das Ergebnis lesen

| Ergebnis | Bedeutung |
| --- | --- |
| **Status** | **Success**, wenn der gefundene Dokumenttyp dem getesteten Dokumenttyp entspricht, sonst **Failed**. |
| **Doc Type** und **Doc Type Score** | Der Dokumenttyp, den DocBits gefunden hat, und wie sicher es sich ist, in Prozent. Wird nur bei **Success** angezeigt. |
| **Doc Locale** und **Doc Locale Score** | Die Origin (Land oder Sprache), die DocBits gefunden hat, und wie sicher es sich ist, in Prozent. Wird nur bei **Success** angezeigt. |

Bei **Failed** zeigt DocBits nur das Badge. Es zeigt weder, welcher Dokumenttyp gefunden wurde, noch einen Wert.

<figure><img src="../../../../../.gitbook/assets/model-training-test-failed-20261207-de.png" alt="Dialog Test-Klassifizierung mit der hochgeladenen Datei recipe-demo.pdf und nur dem roten Badge Failed neben Status, ohne Dokumenttyp oder Scores"><figcaption><p>Ein fehlgeschlagener Test zeigt nur das Badge <strong>Failed</strong>.</p></figcaption></figure>
 Der Test verwendet die aktuelle Klassifizierung Ihrer Organisation einschließlich ihrer Klassifizierungsregeln, nicht nur das trainierte Modell.

Ein einzelner erfolgreicher Test garantiert nicht dasselbe Ergebnis für jedes künftige Dokument. Testen Sie mehrere Dokumente, auch verschiedener Lieferanten und Layouts, und notieren Sie, welche fehlschlagen.

## Wenn Tests fehlschlagen

Importieren Sie mehr und vielfältigere Muster des fehlgeschlagenen Dokumenttyps, trainieren Sie erneut und wiederholen Sie den Test mit denselben Dokumenten. Siehe [Bewährte Vorgehensweisen](best-practices.md).
