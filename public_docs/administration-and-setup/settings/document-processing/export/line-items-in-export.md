# Pozycje w eksporcie

To, co dzieje się z tabelą pozycji, gdy dokument zostaje zatwierdzony i wyeksportowany, zależy od metody eksportu. Ta strona wyjaśnia, które kolumny opuszczają DocBits, które są obowiązkowe i dlaczego eksport może zawierać mniej pozycji niż ekran walidacji.

## Dwa rodzaje eksportu

Nazwy metod eksportu w tabeli to techniczne identyfikatory typów eksportu konfigurowanych w sekcji [Eksport](.). Metody JSON/XML (webhook, SFTP) wysyłają tabelę w niezmienionej postaci. Metody Infor wysyłają to, co DocBits z niej wyprowadza dla ERP.

| Metoda eksportu | Co jest wysyłane dla tabeli |
|---|---|
| **webhook**, **watcher**, **sftp**, **infor\_sftp** (JSON / XML) | Tabela w takiej postaci, jak na ekranie walidacji: każda nieukryta [kolumna tabeli](../../global-settings/document-types/table-columns/README.md) każdego wiersza, z wartością, wartością sformatowaną i pewnością. |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-***, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (BOD-y Infor ERP / SAP) | Nie surowa tabela. DocBits buduje z niej **pozycje przyjęcia** (receipt lines) i **pozycje kosztowe** (cost lines) (patrz poniżej) i mapuje je na pola BOD zgodnie z mapowaniem skonfigurowanym w sekcji [Eksportowanie do Infor](../../../../infor-integration-and-configuration/exporting-to-infor/README.md). |

## Pozycje przyjęcia i pozycje kosztowe (eksporty Infor)

Pozycja faktury w ERP jest albo **pozycją przyjęcia**, która rozlicza przyjęcie z zamówienia zakupu, albo **pozycją kosztową**, która księguje kwotę na konto księgi głównej z wymiarami. DocBits decyduje o tym dla każdej pozycji faktury:

* **Pozycje przyjęcia** pochodzą z **dopasowania PO**. Każda pozycja faktury dopasowana do pozycji PO (Pulpit → Dopasowanie PO albo automatycznie z opcją *PO auto match*) staje się pozycją przyjęcia z numerem PO, pozycją PO, pozycją przyjęcia oraz dopasowaną ilością i kwotą. Faktura bez dopasowania PO **nie ma pozycji przyjęcia**; podgląd eksportu pokazuje wtedy `receipt_lines: []`, co jest poprawne, a nie jest błędem.
* **Pozycje kosztowe** pochodzą z **rekordu księgowego**, który tworzy krok księgowania kosztów (lub Auto Accounting): konto księgi głównej, wymiary, kwota, ilość dla każdej pozycji. Faktura bez rekordu księgowego nie ma pozycji kosztowych.
* **Pozycje podatkowe** są budowane z kwot podatku w nagłówku, nie z tabeli.

Dlatego w eksportach Infor tabela pozycji jest *danymi wejściowymi* dla dopasowania PO i księgowania; to, co otrzymuje ERP, jest wynikiem tych dwóch kroków. Pozycja, która nie jest ani dopasowana do PO, ani zaksięgowana, nie trafia do ERP.

{% hint style="warning" %}
Aby dopasowanie PO działało, tabela musi mieć kolumny domyślne **item number, unit price, quantity and total amount**. Jeśli jedna z nich jest ukryta, ekran walidacji pokazuje komunikat *Line Item Table is missing Mandatory column for PO* i nie można zbudować pozycji przyjęcia.
{% endhint %}

## Kolumny obowiązkowe i okno zatwierdzania

Zanim dokument będzie można zatwierdzić, DocBits sprawdza tabelę:

1. Każda kolumna oznaczona **Is Required** (**Settings → Document Types → Table Columns**) musi mieć wartość w każdym wierszu.
2. Każdy wiersz musi przejść **kontrolę sumy pozycji**: `total = quantity × unit price + charges − discount` w granicach dozwolonej tolerancji. Dostarczone reguły walidacji dopuszczają 0,02; wbudowana kontrola, która działa, gdy reguły walidacji są wyłączone, domyślnie dopuszcza 0,05. Wiersze, które jej nie przechodzą, są oznaczane; komunikat podaje wartość oczekiwaną i rzeczywistą.
3. **Suma wartości wszystkich pozycji** jest porównywana z kwotą netto w nagłówku. Różnica powoduje ostrzeżenie, które wstrzymuje dokument, dopóki nie wybierzesz **Uznawać**.

Okno zatwierdzania wymienia, czego jeszcze brakuje. Za pomocą opcji **Pomiń walidację tabeli** (Typy dokumentów → Więcej ustawień) administrator może sprawić, że tabela danego typu dokumentu będzie traktowana jako poprawna; sumy pozycji i wymagane kolumny nie blokują wtedy dokumentu, choć ich komunikaty mogą nadal pojawiać się w wierszach. Kontrole nagłówka pozostają.

Szczegóły komunikatów: [Rozwiązywanie problemów z ekstrakcją tabeli](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md#komunikaty-na-tabeli).

## Pusta tabela

* **Eksporty JSON / XML** pomijają tabelę, która nie ma wierszy. Jeśli dokument nie ma innej tabeli, standardowy JSON zawiera `tables: []`. System odbierający musi obsłużyć brak tabeli.
* **Eksporty Infor** bez pozycji przyjęcia i bez pozycji kosztowych wysyłają tylko nagłówek i pozycje podatkowe. Większość systemów ERP odrzuca fakturę bez pozycji; skonfiguruj Auto Accounting lub domyślną pozycję kosztową dla takich typów dokumentów albo kieruj je do innego eksportu.
* Typ dokumentu **bez tabeli** (brak skonfigurowanej tabeli) nigdy nie wysyła danych pozycji; jest to oczekiwane dla typów dokumentów, takich jak potwierdzenia zamówień, które są dopasowywane na poziomie nagłówka.

## Sprawdzenie przed zatwierdzeniem

Jeśli ERP zgłasza brakujące pozycje, najpierw sprawdź dwa źródła: czy pozycję faktury dopasowano do pozycji zamówienia zakupu albo czy istnieje dla niej rekord księgowy? Wsparcie lub partner DocBits może też odczytać podgląd eksportu dokumentu.

Dla partnerów z dostępem do API lub MCP: narzędzie MCP `get_export_preview(doc_id)` zwraca podsumowanie. Nie jest to plik wysyłany do ERP.

| Część podglądu | Zawartość |
| --- | --- |
| `fields` | Pola nagłówka z wartością i wartością sformatowaną |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Wypełniane tylko z pozycji faktury dopasowanych do zamówienia zakupu. Bez dopasowania PO wszystkie trzy są puste. |
| `invoice_data` → `header_charges` | Opłaty na poziomie nagłówka wynikające z dopasowania do zamówienia zakupu |
| `invoice_data` → `cost_lines` | Klucz jest obecny, ale dla faktury zawsze pusty. DocBits tworzy pozycje kosztowe z rekordu księgowego podczas eksportu. |
| `debit_note_data`, `credit_note_data` | Ta sama struktura dla not obciążeniowych i kredytowych. Tutaj `cost_lines` może być wypełnione różnicami z dopasowania do zamówienia zakupu. |

Puste `cost_lines` w podglądzie nie dowodzi więc, że brakuje rekordu księgowego, a puste `tax_lines` nie dowodzi, że eksport nie ma pozycji podatkowych. Podgląd nie ma wpisu `tables`. W przypadku eksportów JSON lub XML odczytaj tabelę za pomocą `get_extracted_tables(doc_id)`.

## Powiązane strony

* [Eksport](.): konfiguracje i metody eksportu
* [Kolumny tabeli](../../global-settings/document-types/table-columns/README.md)
* [Eksportowanie do Infor](../../../../infor-integration-and-configuration/exporting-to-infor/README.md): mapowania pól BOD dla pozycji przyjęcia, kosztowych i podatkowych
