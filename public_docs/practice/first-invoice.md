# Pierwsza faktura w 15 minut

Pracuj w środowisku testowym bez automatycznych zatwierdzeń, wysyłki i eksportu do produkcji. Bez uprawnień do przesyłania możesz sprawdzić plik i zapisane wyniki offline.

## 0–3 min · Pakiet szkoleniowy workflow

Pobierz pakiet szkoleniowy i otwórz przykładową fakturę. Sprawdź numer i walutę. To fikcyjna faktura. Nie opłacaj jej.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Pakiet szkoleniowy workflow](../administration-and-setup/workflow/workflow-training-kit.md)

[Klient · brakuje faktur](50-cases.md#chat-1)

## 3–6 min · Ręczny Import

Zaimportuj PDF tylko raz do organizacji testowej. Zapisz identyfikator. Jeśli przetwarzanie się przedłuża, sprawdź historię i wyszukaj numer przed ponownym przesłaniem.

[Ręczny Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Status dokumentów](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Przepływ Dokumentów](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Młodszy konsultant · konfiguracja faktur korygujących](50-cases.md#chat-2)

## 6–10 min · Ekran walidacji

Porównaj obie pozycje z oryginałem. W razie różnic sprawdź kolejno tekst OCR, mapowanie pola i regułę walidacji.

| Pozycje | Netto | Podatek | Razem |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Kontrola pól nagłówka: skąd pochodzą dane](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Automatyczne Kontrole na Ekranie Walidacji](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Brakujący tekst w ekstrakcji OCR](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Starszy konsultant · sprawdzanie reguły](50-cases.md#chat-3)

## 10–15 min · Przykład Advanced: kierowanie faktur

Przejrzyj zapisane odpowiedzi. Kwoty powyżej 1 000 EUR, w tym ta faktura, wymagają weryfikacji. Symulacja nie potwierdza zatwierdzenia ani zaksięgowania w ERP.

[Administrator organizacji · zmiana odczytu kodów QR](50-cases.md#chat-5)

[Przykład Advanced: kierowanie faktur](../administration-and-setup/workflow/advanced-workflow-case-study.md) · [Konfiguruj i testuj zatwierdzenia faktur](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Historia zatwierdzeń](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Testy odbiorowe

Przed testem logiki zweryfikuj strukturę. Każdy przypadek JSON osobno zmienia dane wejściowe. Sprawdź siedem zapisanych wyników za pomocą dołączonego skryptu.

| JSON | EUR | Oczekiwany wynik |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Pakiet szkoleniowy workflow](../administration-and-setup/workflow/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Krótki film · [Walidacja Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/08d7e62168bc4fd0/index.html?v=short-workflow-validate) · [Napisy](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pl.vtt)

* `00:00` · Walidacja sprawdza budowę Workflow
* `00:20` · Kliknij komunikat, aby znaleźć kartę
* `00:35` · Brak komunikatów: Workflow jest poprawny
* `00:44` · Najpierw walidacja, potem test

## Sprawdzenie systemu docelowego po zatwierdzeniu

**M3** · Porównaj firmę, numer faktury, kwotę i odpowiedź transakcji. [Przewodnik Diagnostyczny Eksportu M3 API](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Sprawdź mapowanie podatków i pozycji oraz numer zewnętrzny. [Konfiguracja LN](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Szukaj w archiwum według typu i klucza. Obecność dokumentu nie potwierdza księgowania. [Eksportowanie do IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[Lista kontrolna integracji LN i CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Mapowanie eksportu dokumentów](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Następny krok · [50 przykładów według zadania](50-cases.md) · [Co chcesz zrobić w DocBits?](README.md)
