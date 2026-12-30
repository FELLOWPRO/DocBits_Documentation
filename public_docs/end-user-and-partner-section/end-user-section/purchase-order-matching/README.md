# Bildschirm für den Bestellabgleich

[Rechnung prüfen in 5 Minuten](../../../practice/invoice-check.md) · [Fehlerhilfe nach Symptom](../../../practice/diagnosis.md) · [Dokumentstatus](../dashboard/document-status.md)

**Bestellung stimmt nicht** · Prüfen Sie Nummer, Lieferant und Einheit. Bei 118 EUR und 50 EUR zugeordnet bleiben 68 EUR offen. [Senior Consulting · Abweichungen beim Bestellabgleich](../../../practice/50-cases.md#chat-4)

Mit **PO Matching** lassen sich die für ein Dokument geladenen Bestellpositionen mit den extrahierten Rechnungspositionen vergleichen. Die Bestelldaten können aus einer ERP-Integration oder einem anderen konfigurierten Import stammen. Der Bildschirm zeigt das Dokument neben den beiden Tabellen, sodass Nummern, Mengen, Preise und Abweichungen vor dem Speichern oder Exportieren geprüft werden können.

## Rechnungspositionen einer Bestellung zuordnen

Der Rundgang beginnt mit einer erkannten Bestellnummer und drei zugeordneten Rechnungspositionen. Danach werden die manuelle Suche als Ausnahme, eine absichtlich falsche Verbindung, ein Teilabgleich, der automatische Abgleich und das Speichern gezeigt. Das Ergebnis nach dem Neuladen prüfen; das Speichern eines Abgleichs gibt die Rechnung weder frei noch exportiert es sie.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/de.mp4" %}

[Video mit Untertiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/de.html)

{% hint style="info" %}
Die Aufnahme verwendet synthetische Testdaten mit drei extrahierten Rechnungspositionen und der zugehörigen Bestellung. Papier, Archivboxen und Lieferung ergeben zusammen 118 EUR netto. Der vollständige Abgleich zeigt 118 EUR abgestimmt und nichts offen.
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-de.png" alt="Vollständiger Abgleich: alle drei Rechnungspositionen sind verbunden, 118 EUR abgestimmt und 0 EUR offen."><figcaption><p>Vollständiger Abgleich: alle drei Rechnungspositionen sind verbunden, 118 EUR abgestimmt und 0 EUR offen.</p></figcaption></figure>

## Bestellung suchen und prüfen

1. Die Rechnung in **PO Matching** öffnen. Ist die Bestellnummer erkannt, lädt DocBits die zugehörige Bestellung. Die manuelle Suche verwenden, wenn die Nummer fehlt oder eine andere Bestellung geprüft werden soll.
2. Das Filtersymbol neben dem Suchfeld für **Keyword**, **Supplier**, **Status**, **Order Status**, Datumsangaben, Betragsbereich, Sortierung und die Anzahl der angezeigten Datensätze auswählen. **More** für weitere Kriterien auswählen. **Apply** zum Suchen oder **Clear** zum Zurücksetzen der Filter auswählen.
3. Eine Bestellnummer oberhalb der Tabelle auswählen, um ihre Positionen zu prüfen. Das Aktualisierungssymbol neben der Nummer lädt die Daten dieser Bestellung neu. Ein Neuladen kann von der konfigurierten Integration abhängen.
4. Jede Bestellposition mit der Rechnung und ihrer extrahierten Tabelle vergleichen. Das **+** öffnet vorhandene Abgleichdetails; es verbindet die Position nicht selbst mit der Rechnung.

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-de.png" alt="Die manuelle Suche zeigt die drei Positionen der Testbestellung. Bei Bedarf die Filter verwenden; eine erkannte Bestellnummer erfordert keine zweite Suche."><figcaption><p>Die manuelle Suche zeigt die drei Positionen der Testbestellung. Bei Bedarf die Filter verwenden; eine erkannte Bestellnummer erfordert keine zweite Suche.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-de.png" alt="Teilabgleich: Papier ist mit 50 EUR abgestimmt; 68 EUR bleiben offen. Ein Teilabgleich bedeutet keine feste Schwelle von fünfzig Prozent."><figcaption><p>Teilabgleich: Papier ist mit 50 EUR abgestimmt; 68 EUR bleiben offen. Ein Teilabgleich bedeutet keine feste Schwelle von fünfzig Prozent.</p></figcaption></figure>

## Positionen zuordnen und das Ergebnis prüfen

Wenn beide Tabellen Positionen enthalten, eine Rechnungsposition durch Ziehen mit der entsprechenden Bestellposition verbinden oder die Zuordnungsaktionen im Kontextmenü der Position verwenden. **Auto Match** versucht, geeignete Positionen nach den Regeln der Organisation zu verbinden. Das Ergebnis vor dem Speichern prüfen: Eine übereinstimmende Artikelnummer allein belegt nicht, dass Menge, Preis oder Lieferbedingungen übereinstimmen. Siehe [Bestellabgleich-Tools](purchase-order-matching-tools.md) für die Symbolleiste, die Spaltensteuerung und manuelle Aktionen sowie [Tastenkombinationen](keyboard-shortcuts.md) für Tastaturaktionen.

Wird ein Dokument nicht abgeglichen, den oberhalb des Bestellbereichs angezeigten Grund lesen. Er kann besagen, dass die Bestellnummer fehlt, die Bestellung nicht gefunden wurde, ihre Positionen nicht verfügbar sind oder die Rechnung keine extrahierten Positionen enthält. Das Dokument oder die Konfiguration korrigieren, auf die dieser Grund verweist. Ein Administrator kann die [Abgleichregeln](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) und die [Tabellenextraktion](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) prüfen, wenn keine Rechnungspositionen erscheinen.

Häufige Meldungen und nächste Schritte:

| Was angezeigt wird | Was geprüft werden sollte |
| --- | --- |
| Keine Bestellnummer | Die Bestellnummer im Dokument eingeben oder korrigieren und anschließend speichern. |
| Keine Bestellung gefunden | Die Nummer prüfen und ob die Bestellung in diese Organisation importiert wurde. |
| Die Bestellung wurde gefunden, ist aber nicht verbunden | **Auto Match** versuchen oder die Positionen nach Prüfung beider Tabellen manuell verbinden. |
| Keine Bestellposition passt | Die Rechnungswerte mit der Bestellung vergleichen und die Abgleichhistorie prüfen. |
| Keine Rechnungspositionen | Vor dem Abgleich die [Tabellenextraktion](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) prüfen. |
| Keine offenen Bestellpositionen | Die [Status verbrauchter Bestellpositionen](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) und die ausgeschlossenen Status prüfen. |

{% hint style="warning" %}
Das Speichern kann den Abgleich erneut auslösen, nachdem eine Bestellnummer geändert oder neu erkannt wurde. Das angezeigte Ergebnis nach dem Speichern prüfen. Lässt sich ein Abgleich nicht speichern, den auf dem Bildschirm angezeigten Fehler lesen und einen Administrator bitten, die [Transformationsregeln](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md) und die [Abgleichregeln](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) zu prüfen.
{% endhint %}

Die **Matching history** (Uhr-Symbol, soweit die Berechtigungen es erlauben) verwenden, um nachzuvollziehen, wie ein früherer Abgleich entschieden wurde. Die Ansicht ist schreibgeschützt. Es lässt sich prüfen, welche Regeln liefen und warum ein Kandidat nicht passte; das Öffnen der Historie exportiert das Dokument nicht.

### Mehr als eine Position pro Abgleich

Eine einzelne Rechnungsposition kann mehreren Bestellpositionen entsprechen – oder umgekehrt –, soweit die Abgleichregeln dies erlauben. Die **+**-Details einer Position öffnen, um einen vorhandenen Multi-Match zu prüfen. Die kombinierte Menge und den kombinierten Preis prüfen, nicht nur eine einzelne Position. Ein leeres Detailpanel bedeutet, dass kein Multi-Match zu prüfen ist. Siehe [Bestellabgleich-Tools](purchase-order-matching-tools.md) zum Ändern von Verbindungen.

### Mengen, Abweichungen und Rabatte

Abhängig von der Konfiguration kann der Abgleich bestellte, empfangene oder verbleibende Liefermenge sowie Einzelpreis, Artikelnummer und andere zugeordnete Felder vergleichen. Eine Abweichung kann akzeptiert werden, wenn der Dokumenttyp eine konfigurierte Toleranz hat. Die angezeigte Abweichung prüfen, bevor sie akzeptiert wird. Die [Toleranzeinstellungen](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) und die [Rabatt-Hinweise](../review-quote-details/discounts.md) erläutern diese Fälle.

Der Summenbereich hilft, soweit verfügbar, den Nettobetrag der Rechnung mit den abgeglichenen Positionen und Gebühren abzustimmen. Bleibt ein **Unsettled amount** bestehen, die einzelnen Positionswerte und etwaige [Kostenelemente](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md) vor dem Export prüfen.

## Summen prüfen und speichern

Die Rechnungsvorschau rechts prüfen und die Positionssummen und etwaige Gebühren vergleichen. Eine vollständige Erläuterung der Aktionen in der oberen Symbolleiste enthält [Bestellabgleich-Tools](purchase-order-matching-tools.md). Nach dem Ändern von Abgleichen **Save** auswählen. **Export** erst auswählen, nachdem Dokument und Abgleichergebnis geprüft wurden; der Pfeil neben Export zeigt zusätzliche konfigurierte Exportoptionen. Die eigene Organisation kann andere Exportaktionen haben.

Die Symbolleiste der Vorschau erlaubt das Blättern zwischen den Dokumentseiten, das Zoomen, das Herunterladen des Originals und das Öffnen einer größeren Ansicht. Damit lässt sich prüfen, ob Bestellnummer und Positionswerte tatsächlich auf der Rechnung erscheinen. Bleiben ungespeicherte Abgleichänderungen zurück, können sie verloren gehen.

Die verfügbaren Vergleiche und Toleranzwerte hängen von den Einstellungen des Dokumenttyps ab. [Regeln für den Bestellabgleich](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md), [Toleranzeinstellungen](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md), [Deaktivierte Status](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) und [Status verbrauchter Bestellpositionen](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) beschreiben die Administratoreneinstellungen. Für Viele-zu-eins-Positionen siehe [Rabatte](../review-quote-details/discounts.md) und die [Abgleich-Tools](purchase-order-matching-tools.md).
