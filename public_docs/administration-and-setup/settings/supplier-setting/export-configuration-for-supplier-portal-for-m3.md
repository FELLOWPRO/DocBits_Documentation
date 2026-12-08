# Exportkonfiguration für das Lieferantenportal für M3

Diese Seite beschreibt das **Anlegen und Ändern von Lieferanten in Infor M3**. Für die anderen Systeme siehe [Lieferantenportal und Infor LN](export-configuration-for-supplier-portal-for-ln.md) und [Lieferantenportal und Infor CSD](export-configuration-for-supplier-portal-for-csd.md). Deren Rechnungsanbindungen und das Zurückschreiben von Lieferantenstammdaten sind getrennte Datenflüsse. Das M3-MI-Beispiel unten ist keine gemeinsame LN-/CSD-Lieferantenvorlage.

<figure><img src="../../../.gitbook/assets/supplier_export_configuration-de.png" alt="Exportkonfiguration für Lieferanten"><figcaption><p>Deutsche Exportkonfiguration mit ION- und IDM-Mapping. Der Editor ist in diesem Beispiel leer; es wurde keine Konfiguration gespeichert.</p></figcaption></figure>

## Übersicht

Wenn sich ein Lieferant im Lieferantenportal registriert oder seine Daten ändert, kann DocBits den Lieferanten in Ihrem ERP-System anlegen oder aktualisieren. Die **Exportkonfiguration** legt fest, wie das geschieht: welches ERP-Programm aufgerufen wird, welches Portalfeld in welches ERP-Feld geschrieben wird und welche festen oder berechneten Werte ergänzt werden. Die Konfiguration ist eine JSON-Datei und wird daher meist von einem Integrationsberater oder einem DocBits-Administrator vorbereitet, der sowohl die Portalfelder als auch die ERP-Felder kennt. Die Beispiele auf dieser Seite verwenden die Schnittstellen von Infor M3 (Programm `CRS620MI`).

Öffnen Sie sie unter **Einstellungen → Lieferanteneinstellungen → Exportkonfiguration**. Die Seite steht Administratoren zur Verfügung.

## Die Konfiguration hochladen oder ändern

1. Öffnen Sie **Exportkonfiguration**.
2. Im linken Bereich haben die Abschnitte **ION-Mapping File**, **IDM Mapping File** und **Supplier Details Mapping** jeweils ein Feld **URL**. Bei den ersten beiden können Sie außerdem eine Mapping-Datei hochladen. Wurde zuvor eine Datei hochgeladen, können Sie sie mit der Schaltfläche **Download** abrufen.
3. Die JSON-Konfiguration selbst steht im Editor rechts. Bearbeiten Sie sie dort oder ersetzen Sie sie durch die Standardvorlage.
4. Wählen Sie **Save**, um die Konfiguration zu übernehmen.

Weitere Schaltflächen im Editor:

* **Use Default Template** ersetzt den aktuellen Inhalt durch die von DocBits bereitgestellte Standardvorlage. Verwenden Sie sie bewusst, da Ihre eigenen Änderungen im Editor ersetzt werden.
* **Format** formatiert das JSON, damit es leichter lesbar ist.

{% hint style="warning" %}
Die Konfiguration steuert, was in Ihr ERP-System geschrieben wird. Testen Sie Änderungen zuerst mit einem Testlieferanten in einer Nicht-Produktionsumgebung und bewahren Sie eine Kopie der funktionierenden Konfiguration auf, bevor Sie sie ändern.
{% endhint %}

## Struktur der Konfigurationsdatei

Die Datei ist eine JSON-Liste. Jeder Eintrag ist eine Zuordnung für ein ERP-Programm und legt die auszuführenden Aktionen, die zuzuordnenden Felder und etwaige Bedingungen fest.

| Schlüssel | Bedeutung | Beispiel |
| --- | --- | --- |
| `program` | Das ERP-Programm, auf das sich die Zuordnung bezieht. | `"program": "CRS620MI"` |
| `actions` | Die ERP-Aktionen zum Anlegen und zum Aktualisieren eines Datensatzes. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | Die Liste der Feldzuordnungen. | Siehe unten. |
| `loop_on` | Wiederholt die Zuordnung für jedes Element einer Liste in den Portaldaten, zum Beispiel jede Adresse oder jede Kontaktreferenz. | `"loop_on": "address_details"` |

### Einträge der Feldzuordnung

| Schlüssel | Bedeutung |
| --- | --- |
| `erp_field_name` | Der Feldname im ERP-System. |
| `value_field_name` | Der entsprechende Feldname im Lieferantenportal. |
| `main_value_field` | Ein Feld des Haupt-Lieferantendatensatzes, innerhalb einer Schleife verwendet. |
| `value` | Ein fester Wert, der verwendet wird, wenn es kein Portalfeld gibt. |
| `if_conditions` | Optionale Bedingungen, die den Wert abhängig von einem Portalfeld ändern. |
| `value_field_calculated` | Ein zur Laufzeit berechneter Wert, zum Beispiel `now()` für das aktuelle Datum. |
| `mapping_field_name` und `mapping_list` | Übersetzen einen Portalwert mithilfe einer Liste in einen ERP-Wert. |

Beispiele:

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

Ein fester Wert, der sich abhängig von der Lieferantengruppe ändert (`SUTY` ist `0`, aber `5` für die Gruppe `FRT`):

```json
{
    "erp_field_name": "SUTY",
    "value": "0",
    "if_conditions": [{
        "field_name": "supplier_group",
        "field_value": "FRT",
        "then_value": "5"
    }]
}
```

Ein berechneter Wert:

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

Ein Wert, der über eine Liste übersetzt wird:

```json
{
    "erp_field_name": "RFID",
    "mapping_field_name": "reference_type",
    "mapping_list": {
        "10": "PURCHASING",
        "15": "DLVRY PHN#",
        "20": "COA",
        "25": "QA",
        "30": "FINANCE",
        "35": "SALES"
    }
}
```

## Was das vollständige Beispiel unten bewirkt

| Zuordnung | ERP-Aktionen | Verwendete Portaldaten |
| --- | --- | --- |
| Lieferant | `AddSupplier`, `UpdSupplier` | Lieferantennummer (`SUNO`), Name (`SUNM`), Land (`CSCD`), Steuer-ID (`TINO`) sowie feste und bedingte Werte. |
| Adressen (`loop_on: address_details`) | `AddAddress` für Anlegen und Aktualisieren | Lieferantennummer, Adresse (`ADR1`), Ort (`TOWN`), Postleitzahl (`PONO`); das Startdatum wird mit `now()` berechnet. |
| Referenzen (`loop_on: reference_details`) | `AddSupplierRef` für Anlegen und Aktualisieren | Lieferantennummer, Referenztyp, Name, Telefon und E-Mail; der Referenztyp wird über eine Liste übersetzt. |

## Vollständiges Beispiel

```json
[{
    "program": "CRS620MI",
    "actions": {
        "add": "AddSupplier",
        "update": "UpdSupplier"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "value_field_name": "supplier_number"
    }, {
        "erp_field_name": "SUNM",
        "value_field_name": "name"
    }, {
        "erp_field_name": "SUTY",
        "value": "0",
        "if_conditions": [{
            "field_name": "supplier_group",
            "field_value": "FRT",
            "then_value": "5"
        }]
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }, {
        "erp_field_name": "DTFM",
        "value_field_name": "date_format"
    }, {
        "erp_field_name": "ORTY",
        "value": "F20"
    }, {
        "erp_field_name": "DT4T",
        "value": "1"
    }, {
        "erp_field_name": "DTCD",
        "value": "2"
    }, {
        "erp_field_name": "CUCD",
        "value_field_name": "currency"
    }, {
        "erp_field_name": "TINO",
        "value_field_name": "tax_id"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "supplier_phone"
    }, {
        "erp_field_name": "CRTP",
        "value": "1"
    }, {
        "erp_field_name": "ATPR",
        "value": "1"
    }, {
        "erp_field_name": "SUCL",
        "value_field_name": "supplier_group"
    }, {
        "erp_field_name": "LNCD",
        "value_field_name": "language"
    }, {
        "erp_field_name": "CONO",
        "value": "100"
    }, {
        "erp_field_name": "TEDL",
        "value": "FOB"
    }, {
        "erp_field_name": "TEPY",
        "value_field_name": "payment_term"
    }, {
        "erp_field_name": "TEPA",
        "value": "001"
    }, {
        "erp_field_name": "PYME",
        "value": "CRP"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "address_details",
    "actions": {
        "add": "AddAddress",
        "update": "AddAddress"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "ADTE",
        "value_field_name": "address_type"
    }, {
        "erp_field_name": "ADID",
        "value_field_name": "address_type",
        "if_conditions": [{
            "field_name": "address_type",
            "field_value": "10",
            "then_value": ""
        }]
    }, {
        "erp_field_name": "STDT",
        "value_field_calculated": "now()"
    }, {
        "erp_field_name": "ADR1",
        "value_field_name": "address"
    }, {
        "erp_field_name": "TOWN",
        "value_field_name": "city"
    }, {
        "erp_field_name": "ECAR",
        "value_field_name": "state"
    }, {
        "erp_field_name": "PONO",
        "value_field_name": "postal_code"
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "reference_details",
    "actions": {
        "add": "AddSupplierRef",
        "update": "AddSupplierRef"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "RFTY",
        "value_field_name": "reference_type"
    }, {
        "erp_field_name": "RFID",
        "mapping_field_name": "reference_type",
        "mapping_list": {
            "10": "PURCHASING",
            "15": "DLVRY PHN#",
            "20": "COA",
            "25": "QA",
            "30": "FINANCE",
            "35": "SALES"
        }
    }, {
        "erp_field_name": "YRE1",
        "value_field_name": "reference_name"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "telephone_no"
    }, {
        "erp_field_name": "EMAL",
        "value_field_name": "email_address"
    }]
}]
```
