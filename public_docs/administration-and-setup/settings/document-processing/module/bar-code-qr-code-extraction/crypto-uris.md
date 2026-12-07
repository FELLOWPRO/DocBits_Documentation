# Kryptowalutowe URI płatności (BIP21 / BIP321)

{% hint style="info" %}
Ta strona jest odniesieniem do nazw wyodrębnianych pól, które są zwracane w odpowiedzi API dokumentu. Przydaje się głównie partnerom integracyjnym oraz przy mapowaniu pól w eksportach i walidacji.
{% endhint %}

## Przegląd

Kryptowalutowe URI płatności to nieformalny, ale szeroko przyjęty standard kodowania żądań płatności w kryptowalutach w kodach QR. DocBits rozpoznaje zarówno **BIP21** (oryginalny URI płatności Bitcoin), jak i **BIP321** (zmodernizowane rozszerzenie z 2024 r.) dla pięciu najpopularniejszych blockchainów: **Bitcoin**, **Lightning Network**, **Zcash**, **Ethereum** i **Litecoin**.

Te kody mają znaczenie tylko wtedy, gdy Twoje dokumenty faktycznie je zawierają; są rozpoznawane automatycznie, a w przeciwnym razie ignorowane.

### Przegląd funkcji

Payload QR krypto to URI ze schematem (`bitcoin:`, `lightning:`, `zcash:`, `ethereum:`, `litecoin:`), adresem odbiorcy i zestawem parametrów w stylu URL. DocBits wyodrębnia wszystkie standardowe parametry BIP21 (`amount`, `label`, `message`) oraz nowsze rozszerzenia BIP321 (`lightning=` fallback, `pj=` / `pjos=` endpointy payjoin). Zgodnie ze specyfikacją BIP21 parametry z prefiksem `req-` mogą być odrzucane przez klientów, jeśli nie są obsługiwane — DocBits zachowuje je więc w osobnym polu (`crypto_required_params`), aby klienci mogli zdecydować, jak je obsłużyć.

***

### Wykrywanie

- Wykrywanie na podstawie schematu (niezależne od wielkości liter): `bitcoin:`, `lightning:`, `zcash:`, `ethereum:`, `litecoin:`
- Standardowy format URI: `<scheme>:<address>?<param>=<value>&<param>=<value>`

### Obsługiwane parametry

**Podstawowe parametry BIP21:**
- `amount` — żądana kwota w natywnej jednostce
- `label` — czytelna etykieta odbiorcy
- `message` — swobodny tekst

**Rozszerzenia BIP321:**
- `lightning=<BOLT11>` — faktura Lightning jako fallback
- `pj=<endpoint>` / `pjos=<endpoint>` — endpointy payjoin
- `req-*` — wymagane parametry (zachowane w `crypto_required_params`)

### Wyodrębnione pola

Wszystkie pola używają prefiksu `crypto_`:

| Pole | Opis |
|------|------|
| `crypto_scheme` | `bitcoin`, `lightning`, `zcash`, `ethereum` lub `litecoin` |
| `crypto_address` | Adres odbiorcy |
| `crypto_amount` | Żądana kwota (dziesiętna) |
| `crypto_currency` | Symbol natywnej waluty (`BTC`, `ETH`, `LTC`, `ZEC`) |
| `crypto_label` | Etykieta odbiorcy (jeśli ustawiona) |
| `crypto_message` | Swobodny tekst (jeśli ustawiony) |
| `crypto_lightning_fallback` | Faktura BOLT11 Lightning (z BIP321 `lightning=`) |
| `crypto_payjoin_endpoint` | Endpoint payjoin (z `pj=` / `pjos=`) |
| `crypto_required_params` | Wszystkie parametry `req-*`, zachowane do decyzji klienta |
| `crypto_uri_version` | `bip21` lub `bip321` |

### Przykładowa odpowiedź API

```json
{
  "crypto_scheme": "bitcoin",
  "crypto_address": "bc1q9h6mksxrsfnd4ymr8mu2w2v3v0sylgkfghxwzm",
  "crypto_amount": 0.00254,
  "crypto_currency": "BTC",
  "crypto_label": "Acme Invoice 2026-042",
  "crypto_message": "Payment for invoice 2026-042",
  "crypto_uri_version": "bip21"
}
```

### Jak włączyć

Nie jest wymagana konfiguracja specyficzna dla standardu. Analiza jest objęta ogólnym przełącznikiem modułu **Ekstrakcja kodów kreskowych / QR**. Kroki znajdziesz w [Jak włączyć Ekstrakcję kodów kreskowych / QR](README.md#jak-włączyć-ekstrakcję-kodów-kreskowych--qr), a przegląd wszystkich standardów w [Standardy płatniczych kodów QR](README.md#standardy-płatniczych-kodów-qr).
