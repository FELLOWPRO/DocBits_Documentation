# Exportieren nach INFOR

Die DocBits-Anbindung an Infor ist nicht auf M3 beschränkt. Wählen Sie die Anleitung für Ihr ERP und den benötigten Datenfluss.

| ERP | Rechnungsexport | Lieferantenstammdaten |
| --- | --- | --- |
| [Infor M3](m3/README.md) | M3-API oder freigegebener ION/BOD-Fluss. | Die [Portal-Exportvorlage](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) legt Lieferanten über M3-MI-Programme an oder ändert sie. |
| [Infor LN](ln/README.md) | LN-Rechnungs-API oder freigegebener ION/BOD-Fluss. | Vorhandene LN-Lieferanten importieren. Das [Zurückschreiben aus dem Portal nach LN](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md) benötigt eine eigene vereinbarte Anbindung. |
| [Infor CSD / CloudSuite Distribution](csd/README.md) | ION/BOD-Weg gemäß CSD-Anleitung, wenn dies die vereinbarte Projektschnittstelle ist. | Vorhandene Lieferanten über den vereinbarten Stammdatenfluss importieren. Das [Zurückschreiben nach CSD](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md) ist eine gesonderte Integrationsanforderung. |

## Datenrichtung festlegen

* **ERP → DocBits:** Vorhandene Lieferanten, Bestellungen und benötigte Wareneingänge für Prüfung und Abgleich importieren.
* **DocBits → ERP:** Geprüfte Rechnungsdaten senden. Eine Lieferantennummer identifiziert einen vorhandenen Lieferanten; sie legt ihn nicht an.
* **Lieferantenportal → ERP:** Einen Lieferantenstammsatz nach der Freigabe anlegen oder ändern. Dafür sind eine eigene Schnittstelle und ein eigenes Mapping nötig.

Ein IDM-Upload speichert ein Dokument; ION transportiert eine Nachricht. Beides allein belegt weder die Annahme der Rechnung noch die Anlage eines Lieferanten im ERP. Prüfen Sie das fachliche Ergebnis im empfangenden System.

Die historische Grafik zeigt LN- und M3-Rechnungswege. Sie ist keine vollständige Liste der ERP-Anbindungen.


![](https://lh7-us.googleusercontent.com/Anf\_XykqQK9F0K5AX4S2IgLgbvtikhG1eERzmhbWbUhLVV9Jm-CcORR5KDj0TTxs\_Idhv1WV3T98auWK-DzsihryimEvJmvK5zBOTrJepYO5-8u0mmt2ewLL8i\_ozh1j-h2zcvSGcVvmUnK\_1h2C900)


