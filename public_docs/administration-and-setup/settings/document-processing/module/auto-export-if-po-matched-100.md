# Automatischer Export bei vollständiger Bestellübereinstimmung

## Überblick

Die Einstellung **Auto Export if PO matched 100%** im Modul Bestellung (Purchase Order, PO) steuert, ob eine vollständige Bestellübereinstimmung dem aktuellen Rechnungsdokument erlaubt, auf den automatischen Export zuzulaufen. Die Bestellung dient als Vergleichsgrundlage; diese Einstellung exportiert nicht die Bestellung selbst.

## Was bewirkt sie?

Wenn die Option aktiviert ist, prüft sie das Ergebnis des Bestellabgleichs des aktuellen Dokuments. Eine 100-%-Übereinstimmung erfüllt diese Abgleichsbedingung, garantiert aber keinen sofortigen Export. Dokumentvalidierung, der konfigurierte Export-Workflow, erforderliche Genehmigungen und offene Aufgaben können den Export weiterhin verhindern oder verzögern. Ist die Übereinstimmung unvollständig, blockiert diese Bedingung den automatischen Export normalerweise. Ein separates Dokumenttyp-Attribut, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, kann den Status `NO_MATCHABLE_PO_LINES` zulassen; es ist nicht Teil der Modulseite und nimmt andere unvollständige Abgleiche nicht pauschal aus.

{% hint style="warning" %}
Ist diese Option eingeschaltet, werden Rechnungen, die die Bedingungen erfüllen, ohne weitere manuelle Prüfung des Bestellabgleichs exportiert. Stellen Sie sicher, dass Ihre Abgleichskriterien zuverlässig sind, bevor Sie sie aktivieren. Die Einstellung ist ausgeschaltet, solange Sie sie nicht einschalten.
{% endhint %}

## Vorteile

Weniger manuelle Schritte für Rechnungen, die vollständig zu ihrer Bestellung passen und die übrigen Verarbeitungsvoraussetzungen erfüllen. Der Zeitpunkt hängt von den weiteren Workflow-Bedingungen ab.

## Verwendung

1. **Funktion aktivieren:**
   * Öffnen Sie **Settings → Document Processing → Module → Purchase Order** (Seitenleistengruppe **Dokumentenverarbeitung**).
   * Aktivieren Sie **Auto Export if PO matched 100%** mit dem zugehörigen Schieberegler.

<figure><img src="../../../../.gitbook/assets/po-match-100.png" alt=""><figcaption></figcaption></figure>

2. **Verarbeitung überwachen:**
   * Prüfen Sie Abgleich, Validierung und Exportstatus der aktuellen Rechnung.
   * Wird sie trotz 100-%-Übereinstimmung nicht exportiert, prüfen Sie Exportkonfiguration, erforderliche Genehmigungen und offene Aufgaben.
3. **Konfiguration prüfen:**
   * Kontrollieren Sie, ob Abgleichskriterien und Exporteinstellungen den vorgesehenen Workflow abbilden.
   * Prüfen Sie exportierte Rechnungen und Ausnahmen regelmäßig.

## Einsatzbereiche

Die Funktion eignet sich für hohe Mengen routinemäßiger Einkäufe mit konsistenten Mengen und Preisen, zum Beispiel wiederkehrende Lieferungen derselben Lieferanten, wenn geeignete Rechnungen automatisch weiterlaufen sollen, sobald alle erforderlichen Bedingungen erfüllt sind.
