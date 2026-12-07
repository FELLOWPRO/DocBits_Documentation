# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 to europejski format e-fakturowania używany w sieci Peppol. Jest to faktura XML w standardzie UBL zgodna z europejską normą EN 16931. DocBits odczytuje taką fakturę bezpośrednio z jej XML, wyodrębnia dane faktury do pól DocBits i generuje czytelny podgląd PDF, dzięki czemu nie trzeba wprowadzać danych ręcznie ani rozpoznawać ich ze skanu.

Na tej stronie zobaczysz, jakie elementy Peppol odczytuje DocBits i gdzie możesz je dostosować.

{% hint style="info" %}
DocBits przetwarza **plik** faktury Peppol. Odbieranie plików z sieci Peppol wymaga punktu dostępowego lub innego sposobu dostarczenia XML do DocBits (na przykład e-mailem lub przez przesłanie); jest to odrębna integracja. Zobacz [przewodnik Międzynarodowe](../supported-electronic-documents/international.md).
{% endhint %}

## Gdzie to znaleźć

**Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-dokument**, następnie otwórz format **PEPPOL BIS 3.0** (wymieniony w sekcji Międzynarodowe). Format ma trzy kroki: **Transformację**, **Ścieżki ekstrakcji** i **Podgląd**; jak współpracują, opisuje [Dokumenty elektroniczne i konfiguracja EDI](../README.md).

* Transformację tego formatu i jej mapowanie XML opisuje [Plik transformacji i mapowanie](transformation-file-and-mapping.md), wraz z możliwością pobrania standardowego pliku Transformacji.
* Aby zmienić krok, utwórz wersję roboczą ikoną ołówka, przetestuj ją na reprezentatywnym dokumencie i aktywuj znacznikiem wyboru.

## Co odczytuje DocBits

Konfiguracja standardowa obejmuje następujące obszary faktury Peppol:

| Obszar | Element UBL | Zawartość |
| --- | --- | --- |
| Dostawca | `cac:AccountingSupplierParty` | Adres elektroniczny (`cbc:EndpointID`), nazwa, numer rejestracji prawnej (`cbc:CompanyID`), ulica, miasto i kod pocztowy |
| Nabywca | `cac:AccountingCustomerParty` | Adres elektroniczny, nazwa, numer rejestracji prawnej, ulica, miasto i kod pocztowy |
| Dane faktury | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Numer faktury, data wystawienia, termin płatności i typ faktury |
| Linie faktury | `cac:InvoiceLine` | Numer linii, zafakturowana ilość, kwota linii, opis, nazwa pozycji, numer pozycji dostawcy, cena za jednostkę i ilość bazowa |
| Instrukcje płatności | `cac:PaymentMeans` | Kod metody płatności (`cbc:PaymentMeansCode`) i identyfikator płatności (`cbc:PaymentID`) |
| Podatek | `cac:TaxTotal` | Łączna kwota podatku i szczegóły dla każdej sumy częściowej podatku (`cac:TaxSubtotal`) |

Transformacja mapuje każdy z tych elementów na ustrukturyzowane drzewo XML, które Ścieżki ekstrakcji przypisują następnie do pól DocBits i kolumn tabel. Pełną listę elementów zawiera [Plik transformacji i mapowanie](transformation-file-and-mapping.md).

## Podgląd

DocBits generuje plik PDF z zaimportowanych pól w standardowym układzie, aby użytkownicy mieli czytelny dokument do wglądu. Układ jest zdefiniowany w kroku **Podgląd** formatu i można go tam dostosować.
