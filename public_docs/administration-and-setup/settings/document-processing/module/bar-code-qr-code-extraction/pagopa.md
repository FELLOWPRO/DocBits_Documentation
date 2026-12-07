# PagoPA

{% hint style="info" %}
Ta strona jest odniesieniem do nazw wyodrębnianych pól, które są zwracane w odpowiedzi API dokumentu. Przydaje się głównie partnerom integracyjnym oraz przy mapowaniu pól w eksportach i walidacji.
{% endhint %}

## Przegląd

**PagoPA** to standard płatniczego kodu QR włoskiej administracji publicznej. Każda faktura wystawiona przez organ PA we Włoszech (gminy, uniwersytety, ochrona zdrowia, organy podatkowe) zawiera kod QR PagoPA. DocBits dekoduje payload i zwraca cztery wymagane pola płatności w odpowiedzi API dokumentu.

Te kody mają znaczenie tylko wtedy, gdy Twoje dokumenty faktycznie je zawierają; są rozpoznawane automatycznie, a w przeciwnym razie ignorowane.

### Przegląd funkcji

Payloady PagoPA są zwarte i ściśle strukturalne: dokładnie **sześć segmentów oddzielonych pionową kreską** w jednej linii (dwa segmenty prefiksu `PAGOPA|002`, po których następują cztery pola danych). Kwoty są kodowane w **centach** (liczba całkowita) i automatycznie konwertowane przez ekstraktor na dziesiętne euro. Wiodące zera w `codice_avviso` (18-cyfrowe powiadomienie płatności) są zachowywane — nie wolno go nigdy interpretować jako liczby całkowitej, ponieważ jest to identyfikator o stałej szerokości.

### Wykrywanie

- Magiczny prefiks: `PAGOPA|002|`
- Dokładnie **cztery pola danych** po prefiksie `PAGOPA|002|`: `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **Tylko EUR** — żadna inna waluta nie jest zgodna ze specyfikacją

### Wyodrębnione pola

Wszystkie pola używają prefiksu `pagopa_`:

| Pole | Opis |
|------|------|
| `pagopa_codice_avviso` | 18-cyfrowe powiadomienie płatności — wiodące zera zachowane (string) |
| `pagopa_fiscal_code_creditor` | 11-cyfrowy kod fiskalny wierzyciela (string) |
| `pagopa_amount_cents` | Kwota w centach (liczba całkowita) |
| `pagopa_amount` | Kwota w euro (dziesiętna, pochodna od `pagopa_amount_cents`) |
| `pagopa_auth` | Opcjonalny wskaźnik auth/wersji z payloadu |

### Przykładowa odpowiedź API

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### Jak włączyć

Nie jest wymagana konfiguracja specyficzna dla standardu. Analiza jest objęta ogólnym przełącznikiem modułu **Ekstrakcja kodów kreskowych / QR**. Kroki znajdziesz w [Jak włączyć Ekstrakcję kodów kreskowych / QR](README.md#jak-włączyć-ekstrakcję-kodów-kreskowych--qr), a przegląd wszystkich standardów w [Standardy płatniczych kodów QR](README.md#standardy-płatniczych-kodów-qr).
