---
description: >-
  Uruchom typ dokumentu produkcyjnie: sprawdź konfigurację, prześledź dokument
  testowy w DocBits i potwierdź, że dotarł do ERP.
---

# Go-live krok po kroku

Zanim typ dokumentu zostanie uruchomiony produkcyjnie, liczy się jedno pytanie: czy dokument naprawdę dociera do ERP? Asystent ustawień sprawdza konfigurację, śledzi dokument testowy w DocBits i pozwala potwierdzić jego dotarcie.

## Zanim zaczniesz

* Masz uprawnienia administratora swojej organizacji.
* Typ dokumentu jest aktywny.
* Masz dokument testowy, który potem możesz usunąć w ERP.

{% hint style="warning" %}
Dokument testowy jest naprawdę eksportowany do aktywnych systemów docelowych danego typu dokumentu.
{% endhint %}

## Otwieranie go-live

Otwórz Asystenta ustawień i wpisz `/golive` albo zapytaj na przykład „Czego brakuje przed uruchomieniem produkcyjnym?” i kliknij **Go-live krok po kroku**.

Asystent pokazuje sześć kroków. Możesz przerwać w dowolnej chwili. Wszyscy administratorzy organizacji widzą ten sam stan.

## Przykład: uruchomienie faktur

### 1. Sprawdzenie konfiguracji

Wybierz typ dokumentu **Faktura**. Pierwsze cztery kroki asystent sprawdza sam:

| Krok | Co jest sprawdzane |
|---|---|
| **Typ dokumentu z polami** | Typ dokumentu jest aktywny i ma pola. |
| **Kanał importu** | Działa skrzynka pocztowa lub połączenie FTP. Ten krok jest opcjonalny, ponieważ dokumenty można też przesyłać ręcznie. |
| **Połączenie z ERP** | Ostatni test połączenia z Infor. Krok nie jest potrzebny, jeśli żaden eksport go nie używa. |
| **Eksport** | Co najmniej jeden eksport jest aktywny i ma potrzebne pliki. |

Jeśli czegoś brakuje, kliknij w tym kroku **Otwórz ustawienia**.

### 2. Śledzenie dokumentu testowego

Prześlij dokument testowy lub wybierz jeden z ostatnich dokumentów. Asystent pokazuje, gdzie on jest: jest odczytywany, czeka na działanie człowieka, jest w drodze do systemu docelowego lub został wyeksportowany. Kliknij **Sprawdź ponownie**, aby zobaczyć aktualny stan.

Jeśli dokument czeka na działanie człowieka, kliknij **Otwórz dokument**, sprawdź wartości i zwolnij go.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224-pl.png" alt="Go-live z sześcioma krokami dla typu dokumentu Faktura, dokument testowy czeka na działanie człowieka"><figcaption><p>Konfiguracja jest sprawdzona, dokument testowy czeka na działanie człowieka.</p></figcaption></figure>

Jeśli dokument się zatrzyma, asystent podaje powód, na przykład puste pole wymagane lub nieudany eksport. Informacje o nieudanych eksportach: [Ratowanie nieudanych eksportów](rescue-failed-exports.md).

### 3. Potwierdzenie dotarcia do ERP

DocBits wie, co wysłał, ale nie wie, co zaksięgował ERP. Wyszukaj dokument w ERP, wpisz jego numer, jeśli chcesz, i kliknij **Tak, jest w ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224-pl.png" alt="Wszystkie kroki są gotowe, pierwsza faktura dotarła do ERP z numerem 4500012345"><figcaption><p>Pierwsza faktura dotarła. Faktury można uruchomić produkcyjnie.</p></figcaption></figure>

Jeśli dokumentu nie ma w ERP, usuń przyczynę tam lub w ustawieniach eksportu. Następnie w kroku 5 prześlij lub wybierz inny dokument testowy.

Jeśli potwierdzono niewłaściwy dokument, kliknij **Wycofaj potwierdzenie**.

## Jeśli dokument nie przechodzi dalej

| Co widzisz | Co zrobić |
|---|---|
| Od ponad 15 minut nic się nie dzieje | Otwórz dokument lub uruchom go ponownie z pulpitu. |
| DocBits przypisał inny typ dokumentu | Wybierz dokument właściwego typu. |
| Dla tego dokumentu nie znaleziono aktywnego systemu docelowego eksportu | Sprawdź, czy eksport tego typu dokumentu jest aktywny. |

## Powiązane strony

* [Ratowanie nieudanych eksportów](rescue-failed-exports.md)
* [Asystent ustawień: co potrafi czat](settings-assistant-chat.md)
