---
description: "Zdiagnozuj i popraw typ dokumentu elektronicznych not kredytowych bez utraty mapowań specyficznych dla organizacji."
---

# Elektroniczna nota kredytowa jest rozpoznawana jako faktura

Elektroniczna nota kredytowa może być wyświetlana jako **Faktura**, mimo że jej oryginalny plik XML zawiera kod noty kredytowej. Zanim uznasz to za błąd produktu, sprawdź faktycznie obowiązującą konfigurację. **TRANSFORMACJA** specyficzna dla organizacji ma pierwszeństwo przed konfiguracją domyślną dla danego formatu eDoc. Stała taka jak `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` może więc nadpisać domyślną klasyfikację.

## Krótka odpowiedź

1. **Przyczyna:** Kod typu w oryginalnym XML wskazuje notę kredytową (na przykład `381`), ale aktywna Transformacja Twojej organizacji zapisuje typ `Invoice` jako wartość stałą.
2. **Gdzie:** **Ustawienia → Typy dokumentów → Faktura → E-dokument** (grupa **Przetwarzanie dokumentów**), format dotkniętego dokumentu, krok **Transformacja**.
3. **Co zrobić:** Otwórz aktywną wersję, zmień warunek klasyfikacji w **wersji roboczej**, przetestuj ją na notze kredytowej i na fakturze, a dopiero potem aktywuj wersję roboczą. Szczegóły poniżej.

Ta strona jest przeznaczona dla administratorów utrzymujących reguły E-Doc. Sekcje techniczne (kody typów, XPath, narzędzia MCP) są dla osoby edytującej reguły.

## Sprawdź klasyfikację elektronicznych not kredytowych

Film pokazuje sprawdzenie w DocBits tylko do odczytu, na przykładzie FACTURX 1.0.05 / ZUGFeRD 2.1. Mapowania i wersje mogą się różnić w Twojej organizacji. Zawsze sprawdzaj aktywną Transformację dla wykrytego formatu. Interfejs użytkownika może wyglądać nieco inaczej niż na filmie; poniższe kroki odpowiadają aktualnej administracji E-Doc opisanej w [Dokumenty elektroniczne i konfiguracja EDI](README.md).

Przykładowy arkusz stylów pokazany na filmie zawiera gałęzie dla kodów 381 i 389. Sprawdź w rzeczywistej Transformacji, które kody zachowuje Twoja wersja; ogólna lista kodów nie dowodzi ich obsługi w każdym historycznym mapowaniu.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/pl.mp4" %}

[Sprawdź klasyfikację elektronicznych not kredytowych](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/pl.mp4)

[WebVTT](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/pl.vtt)

## Sprawdź kod dokumentu

Odczytaj kod typu w oryginalnym pliku XML, a nie tylko w pliku PDF lub tytule dokumentu. Jego położenie zależy od składni XML. CII używa `ExchangedDocument/TypeCode`; UBL używa `InvoiceTypeCode` lub `CreditNoteTypeCode`. Podczas sprawdzania XPath uwzględnij przestrzenie nazw XML.

| Kod | Znaczenie | Weryfikacja klasyfikacji |
| --- | --- | --- |
| `380` | Faktura handlowa | Faktura |
| `381` | Nota kredytowa | Nota kredytowa |
| `261` | Nota kredytowa wystawiona w ramach samofakturowania | Nota kredytowa w mapowaniu domyślnym (FACTURX/ZUGFeRD) |
| `383` | Nota debetowa | Nie mapuj na Notę kredytową tylko dlatego, że dokument zmienia fakturę |
| `384` | Faktura korygująca | Nie mapuj na Notę kredytową tylko dlatego, że dokument koryguje fakturę |

Domyślne mapowanie not kredytowych FACTURX/ZUGFeRD obejmuje **381 i 261**. Wymaganie biznesowe, które wymienia tylko 381, nie oznacza, że 383 lub 384 są kodami not kredytowych. Każde zamierzone odstępstwo uzgodnij z osobą odpowiedzialną za integrację z systemem księgowym.

## Ustal, na którym etapie zmienia się wartość

1. **Ustal faktyczny format.** Otwórz **Ustawienia → Typy dokumentów → Faktura → E-dokument**. Otwórz kraj i wybierz format wykryty dla danego dokumentu, na przykład **FACTURX** w sekcji Niemcy. Plik PDF ZUGFeRD może zawierać XML Factur-X; sprawdzanie reguł innego formatu nie wyjaśni przetwarzania tego dokumentu.
2. **Sprawdź obowiązujące źródło i wersję.** Otwórz kartę **Transformacja**. Rozwijana lista wersji w nagłówku pokazuje wersje i ich status. Zanotuj aktywną wersję oraz jej źródło (domyślne lub specyficzne dla organizacji). Nowsza wersja robocza nie musi być aktywna. Dla dokumentu historycznego ustal źródło i wersję użyte podczas tamtego przetwarzania; obecnie aktywna wersja może być inna. Porównaj wersję organizacji z domyślną; nie zakładaj, że używana jest konfiguracja domyślna.
3. **Sprawdź przekształcony XML.** Dla FACTURX/ZUGFeRD wyszukaj `INVOICE_TYPE` w obowiązującym XSLT. Jeśli oryginalny kod to 381, stały wynik `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` oznacza problem konfiguracji. Przetestuj proponowaną transformację i sprawdź jej wynik; oczekiwana wartość dla noty kredytowej to `Credit Note`. Zachowaj wszystkie pozostałe wymagane mapowania specyficzne dla organizacji.
4. **Sprawdź ścieżki ekstrakcji.** Upewnij się, że pole DocBits o identyfikatorze `invoice_type` odczytuje właściwy węzeł klasyfikacji z **przekształconego XML**. FACTURX/ZUGFeRD często używa `INVOICE_TYPE`; XRechnung może zachować `TypeCode` (CII), `InvoiceTypeCode` lub `CreditNoteTypeCode` (UBL). Sprawdź obowiązujące źródło i wynik przed wyborem ścieżki. Po zmianie struktury XML ścieżki prowadzące do oryginalnego pliku mogą już być nieprawidłowe. Zapoznaj się z [przewodnikiem po ścieżkach ekstrakcji](edi/edi-extraction-paths-file-guide.md).
5. **Sprawdź dalsze przetwarzanie.** Sprawdź skrypty, które mogą przypisywać `invoice_type`, a następnie porównaj zapisane pole, pulpit i dane eksportu. Sama poprawna transformacja nie dowodzi, że późniejszy skrypt zachowuje tę wartość. Wygenerowany **Podgląd** pokazuje prezentację; nie potwierdza zapisanej klasyfikacji.

**Opcjonalnie: z asystentem AI (MCP).** Jeśli Twój zespół używa DocBits z Claude lub Codex, całą kontrolę można wykonać narzędziami opisanymi w [Konfigurowanie DocBits przez Claude lub Codex](../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Pokazują one źródło i aktywną wersję reguły, podgląd proponowanej Transformacji oraz test aktualnie aktywnej konfiguracji (nie nieaktywnej wersji roboczej).

## Bezpiecznie popraw i aktywuj konfigurację

1. Zanotuj aktualną aktywną wersję i zachowaj jej źródło, aby móc ją przywrócić.
2. Edytuj wersję z rozwijanej listy wersji. Edycja aktywnej lub już używanej wersji tworzy kopię **roboczą**. Zmień warunek klasyfikacji lub ścieżkę ekstrakcji wskazaną podczas diagnozy. Nie zastępuj całej transformacji tylko po to, aby poprawić jedno pole.
3. Zapisz wersję roboczą (**Ctrl + S**). Zapisanie wersji roboczej **nie** powoduje jej aktywowania.
4. Przetestuj wersję roboczą w organizacji deweloperskiej lub testowej na reprezentatywnych dokumentach: kody 380 i 381. Dodaj 261, 383 i 384, jeśli wykryty format i proces je obsługują. Sprawdź klasyfikację, kwoty i inne pola niestandardowe. Porównaj wyniki z aktywną wersją.
5. Po pomyślnym zakończeniu kontroli aktywuj wersję roboczą z rozwijanej listy wersji. Upewnij się, że właściwa wersja ma teraz status **Active**. Aktywacja jest osobnym krokiem, niezależnym od zapisu lub testu wersji roboczej.
6. Przetwórz nowy dokument testowy. Sprawdź zapisane `invoice_type`, pulpit, kwoty i eksport do **Infor ERP / SAP** lub innego systemu docelowego. Zachowaj poprzednią wersję, aby w razie potrzeby móc ją przywrócić.

{% hint style="warning" %}
Nie przywracaj domyślnych reguł organizacji bez porównania i zachowania wymaganych dostosowań. Nie uruchamiaj ponownie masowo dokumentów historycznych. Ponowne uruchomienie usuwa wyodrębnione dane i dzienniki eksportu oraz może powtórzyć procesy zatwierdzania lub eksportu. Przed podjęciem decyzji o ponownym przetworzeniu sprawdź stan eksportu, zatwierdzenia i ręczne zmiany każdego dokumentu.
{% endhint %}

## Sprawdź znak kwot oddzielnie

Klasyfikacja i znak kwot to powiązane kontrole. Ustawienie [Ustaw znak ujemny dla not kredytowych](../../../document-processing/module/set-negative-sign-for-credit-notes.md) jest domyślnie włączone, ale można je wyłączyć. Gdy jest włączone, kwoty not kredytowych są zapisywane jako wartości ujemne. Sprawdź rzeczywiste ustawienie organizacji i konwencję znaków w systemie odbierającym dane; nie określaj typu dokumentu wyłącznie na podstawie znaku kwoty.

Jeśli wynik pozostaje nieprawidłowy mimo zweryfikowania aktywnego źródła, zachowaj dla pomocy technicznej oryginalny plik XML, wykryty format, identyfikatory wersji, przekształcony wynik, mapowanie ekstrakcji oraz wszelkie zmiany wprowadzane przez późniejsze skrypty. Informacje te pozwolą ustalić, czy rozbieżność wynika z konfiguracji, czy wymaga dalszego zbadania produktu.
