# Pulpit

## Przegląd

Ustawienia pulpitu pozwalają administratorom kontrolować zachowanie pulpitu DocBits w organizacji: kiedy filtry są czyszczone, kto może przypisywać lub ponownie uruchamiać dokumenty, jakie filtry statusu są oferowane i jak długo dostarczone zamówienia pozostają widoczne. Zmiany dotyczą wszystkich użytkowników organizacji, dlatego uzgodnij je z osobami, które pracują na pulpicie na co dzień.

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-general-history-action-en-20261101.png" alt="Sekcja Ogólne ustawień pulpitu z kontrolkami resetowania filtrów, automatycznego odświeżania i eksportu danych pulpitu, a pod nią uprawnienia sekcji Akcja i kontrolki dokumentów"><figcaption><p>Sekcje Ogólne i Akcja w ustawieniach pulpitu (zrzut ekranu w języku angielskim).</p></figcaption></figure>

## Dostęp do ustawień pulpitu

Aby otworzyć ustawienia pulpitu, przejdź do:\
**Ustawienia → System & Administration → Pulpit**

Rozwiń sekcję, aby przejrzeć jej kontrolki. Ustawienia są zapisywane po zmianie przełącznika, wyboru lub wartości liczbowej; **Zastosuj** zapisuje niestandardowy wybór statusów.

## **Ogólne**

* **Resetuj filtry**: Trzy przełączniki (**Po przesłaniu dokumentu**, **Po ponownym uruchomieniu dokumentu**, **Po eksporcie dokumentu**) decydują, kiedy filtry ustawione przez użytkownika na pulpicie są czyszczone. Domyślnie wszystkie trzy są wyłączone, więc filtry pozostają takie, jak je użytkownik zostawił. Włącz jeden z nich, jeśli użytkownicy powinni po tym kroku znów zobaczyć pełną listę.
* **Dane pulpitu**:
  * **Automatyczne odświeżanie pulpitu przy aktualizacjach dokumentów**: Przełącznik, który określa, czy pulpit automatycznie ponownie ładuje dane, gdy dokumenty są aktualizowane. Po włączeniu zmiany w dokumentach — na przykład zmiana statusu dokonana przez innego użytkownika — są pobierane automatycznie, więc lista zawsze pokazuje aktualny stan bez ręcznego odświeżania.
  * **Eksportuj dane pulpitu**: Ta funkcja dodaje do paska narzędzi pulpitu nowy przycisk **Eksportuj**, który pozwala wyeksportować bieżący widok pulpitu jako plik **.csv** lub **.xlsx**. Instrukcję krok po kroku znajdziesz w [Eksport danych pulpitu](../../document-processing/module/export-dashboard-data.md).

## **Historia eksportu**

W **Historii eksportu** zobaczysz tabelę z listą wszystkich wcześniejszych eksportów wraz z kluczowymi informacjami o każdym żądaniu.

<figure><img src="../../../../.gitbook/assets/core-6845-export-history-compact-pl.png" alt="Tabela Historia eksportu z jednowierszowymi chipami filtrów"><figcaption><p>Wiersze Historii eksportu z chipami filtrów i licznikami +N dla dodatkowych filtrów. Adresy odbiorców są ukryte.</p></figcaption></figure>

Zawarte są następujące szczegóły:

* **E-mail**: Adres e-mail odbiorcy zapisany dla eksportu.
* **Status**: Bieżący status eksportu (Oczekujące, Zakończone lub Niepowodzenie).
* **Data żądania**: Data i godzina, kiedy eksport został zainicjowany.
* **Data zakończenia**: Data i godzina, kiedy eksport został zakończony.
* **Format**: Format pliku użyty do eksportu (CSV, XLSX).
* **Użyte filtry**: Maksymalnie trzy aktywne filtry są widoczne jako chipy w jednym wierszu. Jeśli zastosowano więcej filtrów, chip **+N** pokazuje, ile ich jeszcze jest. Wskaż komórkę filtrów, aby zobaczyć pełną listę w podpowiedzi. Filtry o wartości **None** są pomijane.

{% hint style="info" %}
Aby eksportować dane pulpitu, opcja **Eksportuj dane pulpitu** w sekcji [Ogólne](./) musi być aktywna.
{% endhint %}

## **Akcja**

* **Przypisz do**: Określa, kto może przypisywać dokumenty. Domyślnie jest to **Tylko dla administratora**.
  * **Tylko dla administratora**: Tylko użytkownicy z uprawnieniami administratora mogą przypisywać dokumenty, niezależnie od uprawnień przyznanych użytkownikom niebędącym administratorami.
  * **Wszyscy użytkownicy**: Wszyscy użytkownicy, którzy otrzymali niezbędne [uprawnienia](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md), mogą przypisywać dokumenty.
* **Uruchom ponownie**: Określa, kto może ponownie uruchamiać dokumenty. Domyślnie jest to **Tylko administrator i przypisany**.
  * **Tylko dla administratora**: Tylko użytkownicy z uprawnieniami administratora mogą ponownie uruchamiać dokumenty, niezależnie od uprawnień przyznanych użytkownikom niebędącym administratorami.
  * **Tylko administrator i przypisany**: Tylko użytkownicy z uprawnieniami administratora i przypisany użytkownik mogą ponownie uruchomić dokument.
  * **Wszyscy użytkownicy**: Wszyscy użytkownicy, którzy otrzymali niezbędne [uprawnienia](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md), mogą ponownie uruchamiać dokumenty.
  * To, co usuwa ponowne uruchomienie i kiedy pozycja jest oferowana, opisuje strona [Akcje w wierszu](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#uruchom-ponownie).

* **Oczekujący dostęp do danych wejściowych (dni)**: Określa, przez ile dni osoba poproszona o informację w strumieniu aktywności może otworzyć dokument w trybie tylko do odczytu; po tym czasie link przestaje działać. Domyślnie są to 14 dni, a dostęp kończy się także wtedy, gdy dokument przejdzie dalej. Zobacz [Oczekujące dane wejściowe](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Powrót do walidacji (wyeksportowane dokumenty)**: Przełącznik, który pozwala odesłać wyeksportowane dokumenty z powrotem do walidacji, na przykład w celu poprawienia wartości po eksporcie. Domyślnie jest wyłączony.
* **Blokuj zakończone dokumenty**: Tekst pomocy wyjaśnia, że zakończone dokumenty po zablokowaniu można tylko zarchiwizować lub ustawić w statusie błędu. Przepływy pracy, które muszą być kontynuowane po eksporcie, używają statusu **Wyeksportowano**.
* **Zachowaj nieudane eksporty jako błąd do czasu powtórzenia**: Dla nieaktywnej konfiguracji eksportu uruchomionej przez przepływ pracy zachowuje **błąd eksportu**, dopóki ta konfiguracja nie wyeksportuje ponownie pomyślnie. Samo ponowne uruchomienie eksportu nie usuwa błędu, co wyjaśnia tekst pomocy kontrolki.

## **Filtry**

**Styl filtra statusu** określa, jakie filtry statusu oferuje pulpit: **Wszystkie**, **Statyczny** (krótsza, predefiniowana lista) lub **Niestandardowy** (statusy, które wybierzesz i zapiszesz przyciskiem **Zastosuj**). Kroki opisano na stronie [Filtr statusu pulpitu](status-filter.md).

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-filters-advance-shipment-en-20261101.png" alt="Filtry pulpitu ze stylem Niestandardowy, wyborem statusów i przyciskiem Zastosuj, a pod nimi Widoczność dostarczonych zamówień"><figcaption><p>Sekcja Filtry i ustawienie Panelu zaawansowanej wysyłki (zrzut ekranu w języku angielskim).</p></figcaption></figure>

## Panel zaawansowanej wysyłki

* **Widoczność dostarczonych zamówień**: Liczba dni, przez które dostarczone zamówienia pozostają widoczne na pulpicie Advance Shipment. Wprowadź liczbę całkowitą dni. To ustawienie ma znaczenie tylko wtedy, gdy Twoja organizacja korzysta z pulpitu Advance Shipment.
