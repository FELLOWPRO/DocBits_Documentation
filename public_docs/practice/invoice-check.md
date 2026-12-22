# Sprawdź fakturę w 5 minut

Użyj organizacji testowej bez automatycznych zatwierdzeń, wysyłki i eksportu na produkcję. Bez dostępu sprawdź PDF offline.

{% file src="../.gitbook/assets/transformation-training-invoice-pl-20261028.pdf" %}

[Odbiór](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Przetwarzanie](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Kontrola](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Zamówienie](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [Zatwierdzenie](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Eksport](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Ręczny Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Prześlij plik raz i zapisz ID dokumentu. W razie opóźnienia najpierw sprawdź historię. [Przepływ Dokumentów](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Ekran walidacji](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Porównaj obie pozycje z oryginałem. Zapisz poprawki i ponownie otwórz fakturę.

**Oczekiwane** · `001` 10 × 200 + `002` 5 × 100 = 2 500 PLN

| Numer faktury | Zamówienie | Netto | Podatek | Razem |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 575,00 | **3 075,00 PLN** |

## 3–5 min · [Ekran dopasowywania zamówień zakupu](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

Sprawdź numer, jednostkę i przyjęcie towaru. Zmieniaj po jednej wartości.

| Zamówienie · 001 | Przykład · 10 × 200 PLN | Wynik |
| --- | --- | --- |
| Ilość | 11 × 200 | +200 |
| Cena | 10 × 205 | +50 |
| Dostawa częściowa | 6 × 200 | 1 200 · 4 × 200 = 800 otwarte |
| Rabat | 2 000 − 5 % | 1 900 (−100) |
| Tolerancja ±20 | 2 025 − 2 000 | +25 > 20 → Kontrola |

## [Zatwierdź lub odrzuć fakturę](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Sprawdź, kto ma zatwierdzić fakturę. Przy skonfigurowanym eksporcie testowym porównaj zewnętrzne ID w systemie docelowym. Dolicz czas przetwarzania.

[Historia zatwierdzeń](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Diagnostyka według objawów](diagnosis.md) · [Pierwsza faktura w 15 minut](first-invoice.md)
