# Eksport

Aby poznać konfigurację i kontrole odbioru specyficzne dla ERP, zobacz [Integrację Infor LN](../../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) i [Integrację Infor CSD](../../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md). Te eksporty dokumentów są oddzielne od [eksportu Supplier Portal](../../supplier-setting/README.md).

Eksporty wysyłają zatwierdzone dokumenty i ich wyodrębnione dane do systemu docelowego: Twojego ERP, archiwum takiego jak Infor IDM, serwera plików lub dowolnego systemu przyjmującego webhook. Tutaj definiujesz jedną lub kilka konfiguracji eksportu dla każdego typu dokumentu. To, która konfiguracja zostanie uruchomiona dla dokumentu, zależy od jego typu dokumentu i, opcjonalnie, jego podorganizacji.

## Gdzie to znaleźć

**Settings → Document Processing → Export** (grupa na pasku bocznym **Document Processing**).

<figure><img src="../../../../.gitbook/assets/s150-export_settings_menu_access-pl.png" alt="The Export entry in the Document Processing group of the settings sidebar"><figcaption><p>Otwórz konfiguracje eksportu z grupy Document Processing w ustawieniach.</p></figcaption></figure>

## Lista eksportów

Strona Export pokazuje wszystkie skonfigurowane eksporty i informację, czy są aktywne. Każdy wiersz pokazuje:

* **Status indicator**: zielony oznacza, że eksport jest aktywny, czerwony — że jest dezaktywowany.
* **Name**: nazwa konfiguracji eksportu.
* **Document Type**: typ dokumentu, dla którego skonfigurowano eksport.
* **Sub-Organization**: ustawiona, jeśli eksport jest ograniczony do podorganizacji.
* **Export Method**: dokąd wysyłany jest dokument (na przykład Infor, IDM, SFTP).
* **Actions**: edycja, usunięcie lub aktywacja/dezaktywacja konfiguracji.

### Zasady dla aktywnych eksportów

Dla każdego typu dokumentu w obrębie organizacji lub podorganizacji:

* Możesz mieć **tylko jeden aktywny eksport Infor**.
* Możesz mieć **tylko jeden aktywny eksport nie-Infor** (na przykład Webhook lub SFTP).

Możesz jednocześnie mieć jeden aktywny eksport Infor i jeden aktywny eksport nie-Infor dla tego samego typu dokumentu. Możesz też skonfigurować różne eksporty dla różnych podorganizacji, na przykład jeden eksport Infor dla Pod-Org A i inny dla Pod-Org B.

## Utwórz nowy eksport

1. Wybierz **New**.
2. Wybierz **Export Type** (zobacz tabelę poniżej).
3. Wypełnij pola wspólne i pola specyficzne dla typu eksportu.
4. Zapisz konfigurację.

<figure><img src="../../../../.gitbook/assets/s150-export_create_new_button-pl.png" alt="The New export configuration form with its basic information"><figcaption><p>Formularz nowej konfiguracji eksportu.</p></figcaption></figure>

## Jakiego typu eksportu potrzebuję?

| Typ eksportu | Użyj, gdy |
| --- | --- |
| **Webhook** | Twój system przyjmuje dokumenty przez adres URL HTTP. |
| **SFTP** | Dostarczasz pliki na serwer SFTP, opcjonalnie przekształcone plikiem XSLT. |
| **SMB** | Dostarczasz pliki do udziału sieciowego Windows, opcjonalnie przekształcone plikiem mapowania JPL. |
| **Infor Export to SFTP** | Wysyłasz wyniki mapowania Infor (IDM i BOD) do folderu SFTP. |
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
| **Title** | Nazwa konfiguracji eksportu, widoczna na liście eksportów. |
| **Sub-Organization** (optional) | Jeśli puste, eksport dotyczy głównej organizacji. Jeśli wybrane, dotyczy tylko tej podorganizacji. |
| **Document Type** | Typ dokumentu, którego dotyczy ten eksport. |

## Pola według typu eksportu

### Webhook

<figure><img src="../../../../.gitbook/assets/prior-t006-pl.png" alt="Webhook export configuration"><figcaption><p>Konfiguracja eksportu Webhook</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Export URL** | Docelowy adres URL, na który wysyłany jest dokument. |

### SFTP

<figure><img src="../../../../.gitbook/assets/prior-t007-pl.png" alt="SFTP export configuration"><figcaption><p>Konfiguracja eksportu SFTP</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Username** | Nazwa użytkownika serwera SFTP. |
| **Password** | Hasło konta SFTP. Konto musi mieć dostęp do zapisu w folderze. |
| **Server URL** | Nazwa hosta lub adres IP serwera SFTP. |
| **Port** | Port serwera SFTP. |
| **Folder** | Ścieżka na serwerze, do której przesyłane są dokumenty (na przykład `/incoming/invoices/`). Folder musi istnieć i być zapisywalny. |
| **XSLT File (optional)** | Przekształca domyślny format eksportu DocBits. Używaj go tylko wtedy, gdy system odbierający wymaga innej struktury. Pozostaw puste, jeśli format domyślny wystarcza. |

**Advanced settings**

| Ustawienie | Opis |
| --- | --- |
| **Filename Export Mode** | Określa, czy wyeksportowany plik zachowuje oryginalną nazwę, czy jest zmieniany na ID dokumentu DocBits. |
| **Include Document History** | Po włączeniu wyeksportowany plik zawiera historię dokumentu na podstawie logów dostępnych w panelu. |

<figure><img src="../../../../.gitbook/assets/prior-u016-pl.png" alt="Advanced SFTP export options"><figcaption><p>Zaawansowane opcje eksportu SFTP.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../../.gitbook/assets/prior-u017-pl.png" alt="Infor Export to SFTP configuration"><figcaption><p>Konfiguracja Infor Export to SFTP</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **IDM Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu BOD](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Ścieżka na serwerze, do której przesyłane są dokumenty (na przykład `/incoming/invoices/`). Folder musi istnieć i być zapisywalny. |

### SMB

<figure><img src="../../../../.gitbook/assets/prior-u018-pl.png" alt="SMB export configuration"><figcaption><p>Konfiguracja eksportu SMB</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **Username** | Nazwa użytkownika udziału SMB. |
| **Password** | Hasło do uwierzytelniania SMB. |
| **Server URL** | Adres serwera SMB. |
| **Port** | Port udziału SMB. |
| **Folder** | Ścieżka folderu w udziale, w którym zapisywane są dokumenty (na przykład `/incoming/invoices/`). Folder musi istnieć i być zapisywalny. |
| **JPL Mapping File (optional)** | Przekształca eksportowane dane przed zapisaniem ich w udziale. Używaj go tylko wtedy, gdy dane muszą odpowiadać zewnętrznemu formatowi lub oczekiwaniom systemu. Pozostaw puste, jeśli transformacja nie jest potrzebna. |

### Infor IDM

<figure><img src="../../../../.gitbook/assets/prior-u019-pl.png" alt="Infor IDM export configuration"><figcaption><p>Konfiguracja eksportu Infor IDM</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **ION Mapping File** | Wybierz plik mapowania z menedżera plików. |
| **IDM Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: wybierz dla Infor CloudSuite. On-Prem: wybierz, jeśli Infor jest hostowany samodzielnie. |

### Infor ION

<figure><img src="../../../../.gitbook/assets/prior-u020-pl.png" alt="Infor ION export configuration"><figcaption><p>Konfiguracja eksportu Infor ION</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **ION Mapping File** | Wybierz plik mapowania z menedżera plików. |
| **BOD Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu BOD](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: wybierz dla Infor CloudSuite. On-Prem: wybierz, jeśli Infor jest hostowany samodzielnie. |

### Infor IDM + ION BOD

<figure><img src="../../../../.gitbook/assets/prior-u021-pl.png" alt="Infor IDM + ION BOD export configuration"><figcaption><p>Konfiguracja eksportu Infor IDM + ION BOD</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **ION Mapping File** | Wybierz plik mapowania z menedżera plików. |
| **IDM Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu BOD](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: wybierz dla Infor CloudSuite. On-Prem: wybierz, jeśli Infor jest hostowany samodzielnie. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u022-pl.png" alt="Infor IDM + LN export configuration"><figcaption><p>Konfiguracja eksportu Infor IDM + LN</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **ION Mapping File** | Wybierz plik mapowania z menedżera plików. |
| **IDM Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przykład mapowania LN](../../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u023-pl.png" alt="Infor IDM + M3 export configuration"><figcaption><p>Konfiguracja eksportu Infor IDM + M3</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **ION Mapping File** | Wybierz plik mapowania z menedżera plików. |
| **IDM Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przykład mapowania M3](../../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

Aby poznać strukturę mapowania, konfigurację i weryfikację, zobacz [Eksport do M3 z mapowaniem TOML](../../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md).

<figure><img src="../../../../.gitbook/assets/prior-u024-pl.png" alt="Infor IDM + M3 export configuration with TOML"><figcaption><p>Konfiguracja eksportu Infor IDM + M3 z TOML</p></figcaption></figure>

| Pole | Opis |
| --- | --- |
| **ION Mapping File** | Wybierz plik mapowania z menedżera plików. |
| **IDM Mapping File** | Wybierz plik mapowania z menedżera plików. Zobacz [Przewodnik po mapowaniu IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Wybierz plik mapowania z menedżera plików lub użyj opcji **Select TOML**, aby użyć pliku TOML utworzonego w menedżerze reguł. Zobacz [Przewodnik po menedżerze reguł](../rule-manager/). |

## Samouczek wideo: Konfiguracja i testowanie eksportu ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.mp4" %}
Konfiguracja i testowanie eksportu ERP
{% endembed %}

[Oglądaj z napisami i nawigacją po rozdziałach](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.html)

W filmie wykorzystano dedykowaną konfigurację testową z syntetycznymi fakturami i odbiornik testowy, który nie wykonuje żadnych księgowań w produkcyjnym ERP. Niektóre natywne etykiety produktu mogą pozostać w innym języku; techniczne identyfikatory pól są zachowane.

### Kroki pokazane w filmie

1. W konfiguracji eksportu sprawdź typ dokumentu, organizację i typ eksportu. Przykład używa generycznego eksportu API w chmurze. Dane uwierzytelniające (JSON) i mapowanie pól TOML to oddzielne pliki.
2. Prześlij poprawiony plik mapowania TOML i zapisz konfigurację. Otwórz ją ponownie, aby potwierdzić, że zmiana została zapisana.
3. Wróć do faktury z nieudanym eksportem i uruchom eksport ponownie dokładnie raz. Poczekaj na zakończenie przetwarzania; samo przyjęcie żądania nie dowodzi udanego przesłania.
4. Sprawdź, czy DocBits pokazuje fakturę jako zakończoną i czy potwierdzenie odbioru u odbiorcy zgadza się z fakturą (numer faktury, dostawca, kwota, waluta).

<figure><img src="../../../../.gitbook/assets/admin-configuration-pl-recovery-export-v1.png" alt="Export configuration scoped to the training document type"><figcaption><p>Konfiguracja eksportu ograniczona do szkoleniowego typu dokumentu.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-receipt-pl-recovery-export-v1.png" alt="Receipt at the test receiver; no ERP posting"><figcaption><p>Potwierdzenie odbioru u odbiorcy testowego. Potwierdzenie świadczy o przesłaniu danych, a nie o księgowaniu w ERP.</p></figcaption></figure>

{% hint style="info" %}
W filmie numer faktury wysyłany do odbiorcy pochodzi z pola DocBits `invoice_id`. Test obejmuje tylko dane nagłówka. Pozycje faktury i księgowania w ERP wymagają w każdym projekcie własnych kontroli biznesowych. W rzeczywistych projektach system docelowy, uprawnienia i podorganizacja muszą odpowiadać zamierzonemu procesowi.
{% endhint %}
