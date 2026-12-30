---
description: >-
  Przenieś typy dokumentów, ustawienia pól i reguły z organizacji testowej do
  innej, z porównaniem, przebiegiem próbnym i raportem.
---

# Przenoszenie ustawień do innej organizacji

Wszystko zostało skonfigurowane i przetestowane w organizacji testowej. Asystent ustawień zabiera te ustawienia w pliku, porównuje je z organizacją docelową i przenosi tylko to, co wybierzesz.

## Zanim zaczniesz

* Masz uprawnienia administratora w obu organizacjach.

## Co jest przenoszone

| Przenoszone | Nieprzenoszone |
|---|---|
| Typy dokumentów | Dane logowania i systemy docelowe eksportu |
| Ustawienia istniejących pól i kolumn tabel | Nowe pola i nowe kolumny tabel |
| Reguły oraz to, czy reguły są włączone | Użytkownicy, grupy i logowanie jednokrotne |
| | Dokumenty i szablony układu |
| | Ustawienia wyszukiwania (lookup) i ustawienia dla poszczególnych dostawców |
| | Usunięcia: to, czego brakuje w źródle, pozostaje w organizacji docelowej |

## Przykład: z organizacji testowej do produkcyjnej

### 1. Pobranie pliku

W organizacji testowej otwórz Asystenta ustawień, wpisz `/transport` i kliknij **Pobierz plik**. Pierwszy wiersz pokazuje, gdzie jesteś.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224-pl.png" alt="Przenoszenie w Muster GmbH Test z przyciskiem Pobierz plik"><figcaption><p>Organizacja źródłowa.</p></figcaption></figure>

### 2. Sprawdzenie kierunku

Przełącz się na organizację docelową, otwórz tę samą stronę i kliknij **Wybierz plik transportowy**. Asystent pokazuje źródło i cel. Kliknij **Tak, porównaj**, jeśli kierunek jest prawidłowy.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224-pl.png" alt="Pytanie, czy kierunek jest prawidłowy, z Muster GmbH Test do Muster GmbH Live"><figcaption><p>Przed potwierdzeniem nic się nie zmienia.</p></figcaption></figure>

### 3. Wybór różnic

Lista pokazuje tylko to, co się różni. **Nowe** nie istnieje jeszcze w organizacji docelowej, **Zmienione** ma inne wartości, a **Tutaj nowsze** zmieniono w organizacji docelowej później niż w źródle. **Tutaj nowsze** nie jest zaznaczone, aby nic nowszego nie zostało przypadkowo nadpisane. Otwórz pozycję, aby porównać wartości.

Zaznacz, co chcesz przenieść, do 200 pozycji naraz. Jeśli pozycja służy tylko do testów, wybierz **Tylko dane testowe**, a zostanie pominięta. Pozycja, której nie można przenieść, pokazuje powód, na przykład że pole nie istnieje w organizacji docelowej.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224-pl.png" alt="Różnice między obiema organizacjami ze stanem każdego ustawienia"><figcaption><p>Różnice między obiema organizacjami.</p></figcaption></figure>

### 4. Uruchomienie przebiegu próbnego

Kliknij **Uruchom przebieg próbny**. Asystent wymienia, co zostanie utworzone i zmienione. Ostrzega, jeśli coś nowszego zostanie nadpisane, jeśli zaczną działać reguły już istniejące w organizacji docelowej lub jeśli przeniesiona reguła nie zadziała, bo reguły są tam wyłączone.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224-pl.png" alt="Wynik przebiegu próbnego z ustawieniami, które zostaną utworzone i zmienione"><figcaption><p>Przebieg próbny niczego nie zmienia.</p></figcaption></figure>

### 5. Przeniesienie

Kliknij **Przenieś teraz**. W środowisku produkcyjnym najpierw potwierdzasz organizację docelową. Asystent odczytuje każde ustawienie ponownie i pokazuje, ile z nich jest poprawnych.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224-pl.png" alt="Zakończone przenoszenie z liczbą ponownie odczytanych ustawień oraz przyciskami Cofnij przeniesienie i Raport (PDF)"><figcaption><p>Przeniesienie wraz z raportem.</p></figcaption></figure>

**Raport (PDF)** zawiera źródło, cel, datę, decyzje i wyniki, na przykład na potrzeby dokumentacji zmian.

## Cofnięcie przeniesienia

Kliknij **Cofnij przeniesienie**. Ustawienie, które ktoś od tego czasu zmienił, zostaje zachowane, a asystent je wskazuje.

## Powiązane strony

* [Asystent ustawień: co potrafi czat](settings-assistant-chat.md)
