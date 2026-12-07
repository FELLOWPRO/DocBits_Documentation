# GiroCode (EPC069-12)

{% hint style="info" %}
Ta strona jest odniesieniem do nazw wyodrębnianych pól, które są zwracane w odpowiedzi API dokumentu. Przydaje się głównie partnerom integracyjnym oraz przy mapowaniu pól w eksportach i walidacji.
{% endhint %}

## Przegląd

**GiroCode** to kod QR płatności SEPA zdefiniowany przez European Payments Council w specyfikacji **EPC069-12**. Jest de facto standardem na fakturach niemieckich i austriackich banków (Sparkasse, VR-Banken, Deutsche Bank, Commerzbank, PSA Austria), a także wydawany w Holandii, Belgii i Finlandii. DocBits dekoduje obie rewizje (**v001** i **v002**) i zwraca pełny payload płatności SEPA w odpowiedzi API dokumentu.

Te kody mają znaczenie tylko wtedy, gdy Twoje dokumenty faktycznie je zawierają; są rozpoznawane automatycznie, a w przeciwnym razie ignorowane.

### Przegląd funkcji

GiroCode zawiera wszystko, co potrzebne do zainicjowania przelewu SEPA: BIC i IBAN beneficjenta, nazwa beneficjenta, kwota, cel oraz albo strukturalna referencja wierzyciela, albo swobodny tytuł przelewu. DocBits normalizuje payload tak, aby **kwoty z `.` lub `,` jako separatorem dziesiętnym** — częste odstępstwo niemieckich generatorów od specyfikacji — były akceptowane bez błędu.

***

### Wykrywanie

- Magiczny prefiks: `BCD\n001` (v001) lub `BCD\n002` (v002)
- Payload strukturalny liniowo zgodnie ze specyfikacją EPC069-12
- **v002** sprawia, że BIC jest opcjonalny, gdy IBAN znajduje się w Jednolitym Obszarze Płatności w Euro

### Wyodrębnione pola

Wszystkie pola używają prefiksu `girocode_`:

| Pole | Opis |
|------|------|
| `girocode_bic` | BIC beneficjenta (obowiązkowy w v001, opcjonalny w v002 dla EOG) |
| `girocode_creditor_name` | Nazwa beneficjenta |
| `girocode_iban` | IBAN beneficjenta |
| `girocode_amount` | Kwota (dziesiętna) — akceptowane `.` i `,` |
| `girocode_currency` | Waluta (zazwyczaj `EUR`) |
| `girocode_purpose` | Kod celu SEPA |
| `girocode_structured_reference` | Strukturalna referencja wierzyciela (ISO 11649 RF) |
| `girocode_unstructured_remittance` | Swobodny tytuł przelewu |
| `girocode_version` | `001` lub `002` |

### Przykładowa odpowiedź API

Przykład z fikcyjnymi danymi:

```json
{
  "girocode_bic": "TESTDEFFXXX",
  "girocode_creditor_name": "Example GmbH",
  "girocode_iban": "DE89370400440532013000",
  "girocode_amount": 227.01,
  "girocode_currency": "EUR",
  "girocode_unstructured_remittance": "38710498001705 - QR",
  "girocode_version": "002"
}
```

### Jak włączyć

Nie jest wymagana konfiguracja specyficzna dla standardu. Analiza jest objęta ogólnym przełącznikiem modułu **Ekstrakcja kodów kreskowych / QR**. Kroki znajdziesz w [Jak włączyć Ekstrakcję kodów kreskowych / QR](README.md#jak-włączyć-ekstrakcję-kodów-kreskowych--qr), a przegląd wszystkich standardów w [Standardy płatniczych kodów QR](README.md#standardy-płatniczych-kodów-qr).
