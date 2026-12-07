# PagoPA

{% hint style="info" %}
Diese Seite ist eine Referenz der extrahierten Feldnamen, die in der Dokumenten-API-Antwort zurückgegeben werden. Sie ist vor allem für Integrationspartner und für die Zuordnung von Feldern in Export und Validierung nützlich.
{% endhint %}

## Überblick

**PagoPA** ist der Payment-QR-Standard der italienischen öffentlichen Verwaltung. Jede Rechnung einer italienischen PA-Stelle (Gemeinden, Universitäten, Gesundheitswesen, Steuerbehörden) trägt einen PagoPA-QR-Code. DocBits decodiert die Payload und liefert die Zahlungsfelder in der Dokumenten-API-Antwort.

### Funktions-Überblick

PagoPA-Payloads sind kompakt und streng strukturiert: Genau **sechs durch Pipes getrennte Segmente** in einer Zeile (die zwei Präfixsegmente `PAGOPA|002` gefolgt von vier Datenfeldern). Beträge sind in **Cent** (Ganzzahl) codiert und werden vom Extraktor automatisch in Euro-Dezimalwerte umgerechnet. Die führenden Nullen des `codice_avviso` (18-stellige Zahlungsanzeige) bleiben erhalten — er darf nie als Integer interpretiert werden, da es sich um einen Bezeichner fester Länge handelt.

### Erkennung

- Magic-Präfix: `PAGOPA|002|`
- Genau **vier Datenfelder** nach dem Präfix `PAGOPA|002|`: `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **Nur EUR** — keine andere Währung ist laut Spezifikation gültig

### Extrahierte Felder

Alle Felder verwenden das Präfix `pagopa_`:

| Feld | Beschreibung |
|------|--------------|
| `pagopa_codice_avviso` | 18-stellige Zahlungsanzeige — führende Nullen erhalten (String) |
| `pagopa_fiscal_code_creditor` | 11-stelliger Fiskalcode des Gläubigers (String) |
| `pagopa_amount_cents` | Betrag in Cent (Ganzzahl) |
| `pagopa_amount` | Betrag in Euro (Dezimal, aus `pagopa_amount_cents` abgeleitet) |
| `pagopa_auth` | Optionaler Auth-/Versionsindikator aus der Payload |

### Beispiel einer API-Antwort

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

***

### So aktivieren Sie die Funktion

Eine standardspezifische Konfiguration ist nicht nötig. Die Erkennung ist Teil des allgemeinen Schalters **Bar-Code / QR-Code-Extraktion**. Die Schritte finden Sie unter [So aktivieren Sie die Bar-Code / QR-Code-Extraktion](README.md#so-aktivieren-sie-die-bar-code--qr-code-extraktion), eine Übersicht aller Payment-QR-Code-Standards unter [Payment-QR-Code-Standards](README.md#payment-qr-code-standards).
