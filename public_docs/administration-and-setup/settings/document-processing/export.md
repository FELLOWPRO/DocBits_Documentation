# Eksport

Eksporty wysyłają zatwierdzone dokumenty i ich wyodrębnione dane do systemu docelowego: Twojego ERP, archiwum takiego jak Infor IDM, serwera plików lub dowolnego systemu przyjmującego webhook. Tutaj definiujesz jedną lub kilka konfiguracji eksportu dla każdego typu dokumentu. To, która konfiguracja zostanie uruchomiona dla dokumentu, zależy od jego typu i, opcjonalnie, od podorganizacji.

## Gdzie znaleźć

**Ustawienia → Przetwarzanie dokumentów → Eksport** (grupa na pasku bocznym **Przetwarzanie dokumentów**).

<figure><img src="../../../.gitbook/assets/s150-export_settings_menu_access-pl.png" alt="Pozycja Eksport w grupie Przetwarzanie dokumentów na pasku bocznym ustawień"><figcaption><p>Otwórz konfiguracje eksportu z grupy Przetwarzanie dokumentów w Ustawieniach.</p></figcaption></figure>

## Lista eksportów

Strona Eksport pokazuje wszystkie skonfigurowane eksporty i informację, czy są aktywne. Każdy wiersz pokazuje:

* **Wskaźnik statusu**: zielony oznacza, że eksport jest aktywny, czerwony, że jest dezaktywowany.
* **Nazwa**: nazwa konfiguracji eksportu.
* **Typ dokumentu**: typ dokumentu, dla którego skonfigurowano eksport.
* **Podorganizacja**: ustawiona, jeśli eksport jest ograniczony do podorganizacji.
* **Metoda eksportu**: dokąd wysyłany jest dokument (na przykład Infor, IDM, SFTP).
* **Akcje**: edycja, usunięcie albo aktywacja/dezaktywacja konfiguracji.

### Zasady dla aktywnych eksportów

Dla każdego typu dokumentu w obrębie organizacji lub podorganizacji:

* Możesz mieć **tylko jeden aktywny eksport Infor**.
* Możesz mieć **tylko jeden aktywny eksport nie-Infor** (na przykład Webhook lub SFTP).

Możesz jednocześnie mieć jeden aktywny eksport Infor i jeden aktywny eksport nie-Infor dla tego samego typu dokumentu. Możesz też skonfigurować różne eksporty dla różnych podorganizacji, na przykład jeden eksport Infor dla Pod-Org A i inny dla Pod-Org B.

## Utwórz nowy eksport

1. Wybierz **Nowy**.
2. Wybierz **Typ eksportu** (zobacz tabelę poniżej).
3. Wypełnij pola wspólne i pola specyficzne dla typu eksportu.
4. Zapisz konfigurację.

<figure><img src="../../../.gitbook/assets/s150-export_create_new_button-pl.png" alt="Formularz nowej konfiguracji eksportu z podstawowymi informacjami"><figcaption><p>Formularz nowej konfiguracji eksportu.</p></figcaption></figure>

## Jakiego typu eksportu potrzebuję?

| Typ eksportu | Użyj, gdy |
| --- | --- |
| **Webhook** | Twój system przyjmuje dokumenty przez adres URL HTTP. |
| **SFTP** | Dostarczasz pliki na serwer SFTP, opcjonalnie przekształcone plikiem XSLT. |
| **SMB** | Dostarczasz pliki do udziału sieciowego Windows, opcjonalnie przekształcone plikiem mapowania JPL. |
| **Eksport Infor do SFTP** | Wysyłasz wyniki mapowania Infor (IDM i BOD) do folderu SFTP. |
| **Infor IDM** | Archiwizujesz dokumenty w Infor IDM. |
| **Infor ION** | Wysyłasz dokumenty do Infor przez ION jako BOD. |
| **Infor IDM + ION BOD** | Archiwizujesz w IDM i wysyłasz BOD przez ION w jednej konfiguracji. |
| **Infor IDM + LN** | Archiwizujesz w IDM i księgujesz w Infor ERP (LN) dla CloudSuite. |
| **Infor IDM + M3** | Archiwizujesz w IDM i księgujesz w Infor M3 dla CloudSuite. |
| **Infor IDM + M3 (toml)** | Jak wyżej, ale mapowanie M3 jest plikiem TOML (na przykład utworzonym w menedżerze reguł). |

## Pola wspólne

Te pola występują w każdym typie eksportu:

| Pole | Opis |
| --- | --- |
| **Tytuł** | Nazwa konfiguracji eksportu, widoczna na liście eksportów. |
| **Podorganizacja** (opcjonalnie) | Jeśli puste, eksport dotyczy głównej organizacji. Jeśli wybrana, dotyczy tylko tej podorganizacji. |
| **Typ dokumentu** | Typ dokumentu, którego dotyczy ten eksport. |

## Pola według typu eksportu

### Webhook

<figure><img src="../../../.gitbook/assets/prior-t006-pl.png" alt="Konfiguracja eksportu przez Webhook"><figcaption><p>Konfiguracja eksportu przez Webhook</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Export URL** | Docelowy adres URL, na który wysyłany jest dokument. |

### SFTP

<figure><img src="../../../.gitbook/assets/prior-t007-pl.png" alt="Konfiguracja eksportu przez SFTP"><figcaption><p>Konfiguracja eksportu przez SFTP</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Nazwa użytkownika** | Nazwa użytkownika serwera SFTP. |
| **Hasło** | Hasło konta SFTP. Konto musi mieć dostęp do zapisu w folderze. |
| **Adres URL serwera** | Nazwa hosta lub adres IP serwera SFTP. |
| **Port** | Port serwera SFTP. |
| **Folder** | Ścieżka na serwerze, do której przesyłane są dokumenty (na przykład `/incoming/invoices/`). Folder musi istnieć i być zapisywalny. |
| **Plik XSLT (opcjonalnie)** | Przekształca domyślny format eksportu DocBits. Używaj go tylko wtedy, gdy system odbierający wymaga innej struktury. Pozostaw puste, jeśli format domyślny wystarcza. |

**Ustawienia zaawansowane**

| Ustawienie | Opis |
| --- | --- |
| **Tryb eksportu nazwy pliku** | Określa, czy wyeksportowany plik zachowuje oryginalną nazwę, czy jest zmieniany na ID dokumentu DocBits. |
| **Uwzględnij historię dokumentu** | Po włączeniu wyeksportowany plik zawiera historię dokumentu na podstawie logów dostępnych w panelu. |

<figure><img src="../../../.gitbook/assets/prior-u016-pl.png" alt="Zaawansowane opcje eksportu SFTP"><figcaption><p>Zaawansowane opcje eksportu SFTP.</p></figcaption></figure>

### Eksport Infor do SFTP

<figure><img src="../../../.gitbook/assets/prior-u017-pl.png" alt="Konfiguracja Eksportu Infor do SFTP"><figcaption><p>Konfiguracja Eksportu Infor do SFTP</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Plik mapowania IDM** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Plik mapowania BOD** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Ścieżka na serwerze, do której przesyłane są dokumenty (na przykład `/incoming/invoices/`). Folder musi istnieć i być zapisywalny. |

### SMB

<figure><img src="../../../.gitbook/assets/prior-u018-pl.png" alt="Konfiguracja eksportu przez SMB"><figcaption><p>Konfiguracja eksportu przez SMB</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Nazwa użytkownika** | Nazwa użytkownika udziału SMB. |
| **Hasło** | Hasło do uwierzytelniania SMB. |
| **Adres URL serwera** | Adres serwera SMB. |
| **Port** | Port udziału SMB. |
| **Folder** | Ścieżka folderu w udziale, w którym zapisywane są dokumenty (na przykład `/incoming/invoices/`). Folder musi istnieć i być zapisywalny. |
| **Plik mapowania JPL (opcjonalnie)** | Przekształca eksportowane dane przed zapisaniem ich w udziale. Używaj go tylko wtedy, gdy dane muszą odpowiadać zewnętrznemu formatowi lub oczekiwaniom systemu. Pozostaw puste, jeśli transformacja nie jest potrzebna. |

### Infor IDM

<figure><img src="../../../.gitbook/assets/prior-u019-pl.png" alt="Konfiguracja eksportu Infor IDM"><figcaption><p>Konfiguracja eksportu Infor IDM</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Plik mapowania ION** | Wybierz plik mapowania z menedżera plików. |
| **Plik mapowania IDM** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Przełącznik Cloud / On-Prem** | Cloud: wybierz dla Infor CloudSuite. On-Prem: wybierz, jeśli Infor jest hostowany samodzielnie. |

### Infor ION

<figure><img src="../../../.gitbook/assets/prior-u020-pl.png" alt="Konfiguracja eksportu Infor ION"><figcaption><p>Konfiguracja eksportu Infor ION</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Plik mapowania ION** | Wybierz plik mapowania z menedżera plików. |
| **Plik mapowania BOD** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Przełącznik Cloud / On-Prem** | Cloud: wybierz dla Infor CloudSuite. On-Prem: wybierz, jeśli Infor jest hostowany samodzielnie. |

### Infor IDM + ION BOD

<figure><img src="../../../.gitbook/assets/prior-u021-pl.png" alt="Konfiguracja eksportu Infor IDM + ION BOD"><figcaption><p>Konfiguracja eksportu Infor IDM + ION BOD</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Plik mapowania ION** | Wybierz plik mapowania z menedżera plików. |
| **Plik mapowania IDM** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Plik mapowania BOD** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Przełącznik Cloud / On-Prem** | Cloud: wybierz dla Infor CloudSuite. On-Prem: wybierz, jeśli Infor jest hostowany samodzielnie. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u022-pl.png" alt="Konfiguracja eksportu Infor IDM + LN"><figcaption><p>Konfiguracja eksportu Infor IDM + LN</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Plik mapowania ION** | Wybierz plik mapowania z menedżera plików. |
| **Plik mapowania IDM** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Plik mapowania LN** | Wybierz plik mapowania z menedżera plików. Zobacz [Przykład Mapowania LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u023-pl.png" alt="Konfiguracja eksportu Infor IDM + M3"><figcaption><p>Konfiguracja eksportu Infor IDM + M3</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Plik mapowania ION** | Wybierz plik mapowania z menedżera plików. |
| **Plik mapowania IDM** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Plik mapowania M3** | Wybierz plik mapowania z menedżera plików. Zobacz [Przykład Mapowania M3](../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

[Eksport do M3 z mapowaniem TOML](../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md)

<figure><img src="../../../.gitbook/assets/prior-u024-pl.png" alt="Konfiguracja eksportu Infor IDM + M3 z TOML"><figcaption><p>Konfiguracja eksportu Infor IDM + M3 z TOML</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Plik mapowania ION** | Wybierz plik mapowania z menedżera plików. |
| **Plik mapowania IDM** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik Mapowania IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Plik mapowania M3 TOML** | Wybierz plik mapowania z menedżera plików lub użyj opcji **Select TOML**, aby użyć pliku TOML utworzonego w menedżerze reguł. Zobacz [Przewodnik Menedżera Reguł](rule-manager/). |

## Instrukcja wideo: Konfiguracja i testowanie eksportu do ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/pl.mp4" %}
Konfiguracja i testowanie eksportu do ERP
{% endembed %}

[Oglądaj z napisami i rozdziałami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/pl.html)

Film używa dedykowanej konfiguracji testowej z fikcyjnymi fakturami i odbiornika testowego, który nie wykonuje księgowań w produkcyjnym ERP. Niektóre natywne etykiety produktu mogą pozostać w innym języku; techniczne identyfikatory pól zostały zachowane.

### Kroki pokazane w filmie

1. W konfiguracji eksportu sprawdź typ dokumentu, organizację i typ eksportu. Przykład używa generycznego eksportu API w chmurze. Dane uwierzytelniające (JSON) i mapowanie pól TOML to oddzielne pliki.
2. Prześlij poprawiony plik mapowania TOML i zapisz konfigurację. Otwórz ją ponownie, aby potwierdzić, że zmiana została zapisana.
3. Wróć do faktury z nieudanym eksportem i uruchom eksport ponownie dokładnie raz. Poczekaj na zakończenie przetwarzania; samo przyjęcie żądania nie jest dowodem udanego przesłania danych.
4. Sprawdź, czy DocBits pokazuje fakturę jako zakończoną i czy potwierdzenie odbioru u odbiorcy zgadza się z fakturą (numer faktury, dostawca, kwota, waluta).

<figure><img src="../../../.gitbook/assets/admin-configuration-pl-recovery-export-v1.png" alt="Konfiguracja eksportu ograniczona do szkoleniowego typu dokumentu"><figcaption><p>Konfiguracja eksportu ograniczona do szkoleniowego typu dokumentu.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/admin-receipt-pl-recovery-export-v1.png" alt="Potwierdzenie odbioru u odbiorcy testowego; bez księgowania w ERP"><figcaption><p>Potwierdzenie odbioru u odbiorcy testowego. Potwierdzenie świadczy o przesłaniu danych, a nie o księgowaniu w ERP.</p></figcaption></figure>

{% hint style="info" %}
W filmie numer faktury wysyłany do odbiorcy pochodzi z pola DocBits `invoice_id`. Test obejmuje tylko dane nagłówka. Pozycje faktury i księgowania w ERP wymagają w każdym projekcie własnych kontroli biznesowych. W rzeczywistych projektach system docelowy, uprawnienia i podorganizacja muszą odpowiadać zamierzonemu procesowi.
{% endhint %}

## Faktury dla Infor LN i CSD

Zobacz instrukcje [Infor LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md), [Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) oraz [listę kontrolną](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md). Używaj interfejsu i mapowania uzgodnionych dla docelowego ERP.
