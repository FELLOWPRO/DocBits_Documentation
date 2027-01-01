---
description: 'P1: API-Aufruf und Weiterverwendung der Antwort prüfen'
---

# P1: API-Aufruf und Weiterverwendung der Antwort prüfen

**Call API** Version 2 hängt den konfigurierten Pfad an die DocBits-API-Basis an und verwendet den Kontext der aktuellen Organisation. **Send HTTPS Request** Version 2 verwendet eine externe URL und eigene Header. Eine vollständig externe URL ist kein austauschbarer Call API-Pfad. Beide Karten simulieren das Senden in Advanced-Tests.

Die geprüfte HTTPS-Aktion protokolliert Status und Antworttext, bietet aber keinen frei benennbaren JSON-Antwortspeicher für spätere Karten. Call API wandelt Antworttext in einen booleschen Wert um. HTTP 200, gültiges JSON und erfolgreiche nachgelagerte Geschäftsverarbeitung erfordern daher jeweils eigene Nachweise. Erfinden Sie keine Zugriffssyntax wie `api.response.cost_center`.

Für externes `{"cost_center":"4711"}` legen Sie ein ausdrücklich unterstütztes Zurückschreiben oder einen Callback in ein Dokumentfeld fest. Prüfen Sie das gespeicherte Feld und lesen Sie es im vorgesehenen Folgelauf. Eine direkte Weitergabe von Antwortdaten benötigt eine Karte oder Erweiterung mit dokumentiertem Ausgabevertrag. JSON in der Kartenkonfiguration belegt ebenfalls nicht automatisch, dass die JSON-Bytes tatsächlich gesendet wurden.

Verwenden Sie ein eigenes Testziel und prüfen Sie Methode, Header, tatsächlichen Body, Status und Antwortschema. Decken Sie 4xx, 5xx, Timeout, ungültiges JSON und doppeltes Auslösen ab. Wiederholen Sie Schreibzugriffe erst, nachdem Sie geprüft haben, ob die erste Anfrage angekommen ist. Die Beispiel-URL ist reservierter Platzhalter und wurde nicht als erreichbarer Dienst getestet.

## Karten und Beispielparameter

Diese Werte beschreiben einzelne Kartenparameter, nicht einen importierbaren vollständigen Workflow. Ersetzen Sie YOUR\_\* durch Ihre eigenen Testauswahlen. Die verborgene ID des Aufrufers verwaltet der Designer. Katalog: Dev, DocFlow 2.10.38, 21. Oktober 2026; prüfen Sie verfügbare Versionen und Berechtigungen in Ihrer eigenen Organisation.

### `call_api` · v2

Identität: `6ca5e621-af72-4f55-aa2e-b3caa288722a`

| Parameter      | Typ / Auswahl                | Beispiel                   |
| -------------- | ---------------------------- | -------------------------- |
| `params`       | `params:str`                 | `"{}"`                     |
| `api_endpoint` | `api_endpoint:str`           | `"YOUR_RELATIVE_API_PATH"` |
| `data`         | `data:str`                   | `"{}"`                     |
| `method`       | `put / post / delete / get`  | `"get"`                    |

### `action_https_request` · v2

Identität: `18d06ca4-3aca-4e49-b75c-566ade2fcb10`

| Parameter | Typ / Auswahl               | Beispiel                                    |
| --------- | --------------------------- | ------------------------------------------- |
| `data`    | `data`                      | `"{}"`                                      |
| `params`  | `params`                    | `"{}"`                                      |
| `url`     | `url:str`                   | `"https://training.example.invalid/status"` |
| `headers` | `headers:str`               | `"{}"`                                      |
| `method`  | `put / post / delete / get` | `"get"`                                     |

## Geschäftstestfälle

| Fall   | Eingabe / Aufbau        | Erwartetes Ergebnis                          |
| ------ | ----------------------- | -------------------------------------------- |
| API-01 | Advanced Test           | simuliert; kein Zustellungsnachweis          |
| API-02 | HTTPS: 4xx / 5xx        | error                                        |
| API-03 | timeout                 | Eingang vor Wiederholung prüfen              |
| API-04 | {"cost\_center":"4711"} | kein automatisches api.response.cost\_center |
| API-05 | POST × 2                | Ziel auf Duplikate prüfen                    |

## Nachweise und Grenzen

Parameter und Verhalten wurden gegen den Dev-Katalog und die geprüfte Quellrevision kontrolliert. Die Geschäftstestfälle sind ein Abnahmeverfahren. Persönliche Genehmigungen, echte Datenänderungen und Zustellung wurden für dieses Kapitel nicht durchgeführt.

[Weiterlernen](./) · [Übungspaket](workflow-training-kit.md)
