---
description: "Mappings prüfen, Rechnungsübergaben abnehmen und Fehler einer vereinbarten Infor-LN- oder Infor-CSD-Integration eingrenzen."
---

# Checkliste für LN- und CSD-Integrationen

Verwenden Sie diese Checkliste zusammen mit der [LN-Integrationsanleitung](ln/README.md) oder der [CSD-Integrationsanleitung](csd/README.md). Sie unterstützt die DocBits- und Infor-Administration dabei, das Mapping abzustimmen und das fachliche Ergebnis im Zielsystem zu prüfen.

Die gewählte Schnittstelle bestimmt Pflichtfelder, Nachrichtennamen und Zieloperationen. Ein LN-API-Mapping, ein ION-BOD-Mapping und ein Mapping für die Rückschreibung aus dem Supplier Portal erfüllen unterschiedliche Aufgaben.

## Integrationsumfang festhalten

Füllen Sie diese Übergabevorlage in Ihren geschützten Implementierungsunterlagen aus. Die folgenden Werte sind Platzhalter, kein API-Payload und keine importierbare Konfiguration.

| Punkt | Zu dokumentierender Wert |
| --- | --- |
| ERP und Umgebung | LN oder CSD; Test oder Produktion |
| DocBits-Geltungsbereich | `<DOCBITS_ORG_ID>`, optional `<SUB_ORG_ID>`, Dokumenttyp und Exportkonfiguration |
| Zielbereich | `<TARGET_COMPANY>`; soweit relevant finanzielle/logistische Firma |
| Schnittstelle | LN-Rechnungs-API oder vereinbarter ION/BOD-Weg; IDM, falls enthalten |
| Mapping-Versionen | DocBits-Mapping und gegebenenfalls ION-Transformationen mit Versionsstand |
| Bestehender Lieferant/Vendor | `<SUPPLIER_ID>` in beiden Systemen |
| Testreferenz | `<INVOICE_NUMBER>`, `<CORRELATION_ID>` und Referenz des Zieldatensatzes |
| Ergebnisverarbeitung | Zuständigkeit für DocBits, ION, IDM und ERP sowie Umgang mit Ablehnungen |

Bewahren Sie Zugangsdaten und tatsächliche Lieferanten-, Rechnungs-, Steuer-, Adress- und Zahlungsdaten in zugriffsgeschützten Betriebsunterlagen auf. Nutzen Sie Platzhalter in allgemein geteilten Beispielen. Übernehmen Sie keine Produktivbelege oder mandantenspezifischen Screenshots in allgemeine Dokumentation.

## Mappings prüfen

| Bereich | Prüfung vor dem Test |
| --- | --- |
| Lieferant/Vendor | Die Kennung existiert in der Zielfirma und bezeichnet dieselbe Partei wie in DocBits. Eine Nummer aus einer anderen Firma muss dort nicht denselben Lieferanten bezeichnen. |
| Firma und Routing | DocBits-Organisation/Suborganisation und Zielfirma prüfen. Für LN die benötigte finanzielle und logistische Firma bestätigen. |
| Vendor-Gruppen | Wenn CSD-Vendor-Gruppen am Routing beteiligt sind, deren Zuordnung zu DocBits-Suborganisationen und den Weg für nicht zuordenbare Werte definieren. Beide Strukturen sind nicht automatisch gleichbedeutend. |
| Rechnungsidentität | Rechnungsnummer, Rechnungsart und Dublettenregeln abstimmen, einschließlich Gutschriften, sofern der vereinbarte Prozess sie unterstützt. |
| Datum | Quelldatum, in DocBits interpretierten Wert und ausgehenden Wert vergleichen. Tages-/Monatsreihenfolge und Zielformat abstimmen; `03/04` ist ohne diese Festlegung mehrdeutig. |
| Währung und Beträge | Währung, Netto-, Steuer- und Bruttobeträge, Rundung und gegebenenfalls erforderliche Wechselkursfelder vergleichen. |
| Steuern | Steuercode, Steuerland, Bemessungsgrundlage und Steuerbetrag in den tatsächlich versendeten Kopf-/Positionsdaten prüfen. Ein sichtbarer DocBits-Wert belegt noch nicht, dass das Mapping ihn überträgt. |
| Bestellungen und Wareneingänge | Vollständige Bestell-, Positions- und Wareneingangsreferenzen vergleichen, einschließlich der laut Schnittstelle erforderlichen Suffixe. Verfügbarkeit der Referenzen in DocBits und ERP prüfen. |
| Kostenrechnungen | Sachkonten, Dimensionen und den Prozess ohne Bestellung prüfen. Für CSD die [Vendor-Einstellung für Rechnungen ohne Bestellung](csd/README.md#kostenrechnungen-ohne-bestellung) beachten. |
| Dokumentverknüpfung | Bei IDM-Nutzung Dokumenttyp, Metadaten, Referenz und Zugriff vom vorgesehenen ERP-Datensatz prüfen. |
| Ergebnis | Festlegen, welcher ERP-Datensatz/Status die erfolgreiche Registrierung belegt und wie Bestätigungen oder Ablehnungen zugeordnet werden. |

## Abnahmetests durchführen

Nutzen Sie autorisierte Testdatensätze in einer Nichtproduktionsumgebung. Nehmen Sie nur Szenarien auf, die die vereinbarte Schnittstelle unterstützt.

| Szenario | Erwarteter Nachweis |
| --- | --- |
| Rechnung mit gültiger Bestellung | Korrekter Lieferant/Vendor, Firma, Rechnungsbeträge, Bestell-/Positions-/Wareneingangsreferenzen und ERP-Zieldatensatz. |
| Kostenrechnung ohne Bestellung, falls benötigt | Korrekte Rechnungsart, Konten und Dimensionen; das Zielsystem erlaubt den vereinbarten Prozess ohne Bestellung. |
| Mehrere Steuerzeilen, falls benötigt | Alle erforderlichen Steuercodes, Länder, Bemessungsgrundlagen und Beträge erreichen die richtige Zielzeile. |
| Ungültiger oder fehlender Lieferant/Vendor | Sichtbare Ablehnung oder Validierung; kein unbeabsichtigter Lieferanten- oder Rechnungsdatensatz wird angelegt. |
| Ablehnung im Zielsystem | Die zuständige Person findet die Ursache und kann die Nachricht dem DocBits-Dokument zuordnen. |
| Wiederholung nach Korrektur | Zuerst auf einen bestehenden ERP-Datensatz prüfen; danach das erwartete Ergebnis der freigegebenen Wiederholung ohne unbeabsichtigte Dublette nachweisen. |
| IDM-Ablage, falls enthalten | Das richtige Dokument und seine Metadaten lassen sich vom vorgesehenen Datensatz öffnen. |

Halten Sie das beobachtete Ergebnis und die Zielreferenz je Szenario fest. Das Speichern der Konfiguration, eine IDM-Ablage oder ein HTTP-Erfolg von ION allein belegen noch keine fachlich angenommene Rechnung im ERP.

Für die Anlage/Änderung aus dem Supplier Portal sind eigene Tests für Neuanlage, spätere Änderungen, Dubletten und abgelehnte Schreibvorgänge erforderlich. Die Rechnungsabnahme prüft diese Fähigkeit nicht. Siehe [LN-Portalumfang](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md) oder [CSD-Portalumfang](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

## Fehlerhafte oder unvollständige Übergaben eingrenzen

| Symptom | Erste Prüfungen |
| --- | --- |
| Authentifizierungs- oder Verbindungsfehler | Richtige Umgebung, konfigurierter Endpunkt, Gültigkeit der Zugangsdaten und benötigte Berechtigungen. |
| Steuer in DocBits sichtbar, im ERP jedoch fehlend | Tatsächlich exportierte Steuerfelder/-zeilen, danach jede ION-Transformation und das Validierungsergebnis im ERP prüfen. |
| Falsches Datum | Quelle, interpretiertes DocBits-Datum und ausgehendes Format vergleichen, bevor Extraktion oder Mapping geändert werden. |
| Falscher Lieferant oder falsches Ziel | Firmenbezug, Lieferantenkennung, gewählte Exportkonfiguration und gegebenenfalls Suborganisations-/Vendor-Gruppen-Routing prüfen. |
| Fehlende oder ungültige Bestellung | Vollständige Bestell-/Positions-/Wareneingangsreferenz und Stammdatenimport prüfen. Bei einer Kostenrechnung stattdessen den vereinbarten Prozess ohne Bestellung prüfen. |
| ION hat die Nachricht angenommen, aber keine ERP-Rechnung ist sichtbar | Transformation und empfangenden Connection Point verfolgen; Ablehnung oder Bestätigung prüfen und vor einer Wiederholung nach einem bestehenden ERP-Datensatz suchen. |
| ERP-Rechnung vorhanden, DocBits meldet weiterhin ein Problem | Zieldatensatz dem Exportversuch und dem konfigurierten Rückkanal zuordnen, bevor erneut exportiert wird. |

Bei LN-Antworten mit HTTP 500 hilft zusätzlich die [LN-Exportfehler-Anleitung](../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Einen Test durchgängig nachverfolgen

Verfolgen Sie dieselbe Rechnung vom DocBits-Exportversuch über ION-Nachricht und Transformation, soweit verwendet, sowie IDM-Dokument, soweit verwendet, bis zum endgültigen ERP-Datensatz oder zur Ablehnung. Halten Sie Zeitstempel mit Zeitzone, Konfigurations-/Mapping-Version, Korrelationskennungen, beobachteten Status und verantwortliches System fest.

Verwenden Sie die Kennungen der konfigurierten Schnittstellen. Diese Checkliste setzt kein bestimmtes Logfeld voraus und verspricht keinen automatischen Callback. Bestätigen Sie die Ergebnisverarbeitung Ihrer Implementierung vor dem Produktivstart.

**Welche Verbindung fehlt noch?** · [Infor und Export](../../practice/50-cases.md#set-7)
