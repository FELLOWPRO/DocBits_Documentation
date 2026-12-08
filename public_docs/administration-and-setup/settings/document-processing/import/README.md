# Import

## Przegląd

Użyj sekcji **Import**, aby ustawić, jak dokumenty trafiają do DocBits automatycznie, bez ręcznego przesyłania: z serwera FTP/SFTP, z podłączonej skrzynki pocztowej lub e-mailem na przychodzący adres DocBits. Do utworzenia połączenia potrzebne jest konto administratora. Przed wprowadzeniem danych połączenia sprawdź bieżącą organizację i środowisko.

| Jeśli Twoje dokumenty... | Użyj |
| --- | --- |
| są umieszczane jako pliki na serwerze FTP, FTPS lub SFTP | [FTP Import](#ftp-import) |
| trafiają do skrzynki, którą posiadasz (IMAP lub Microsoft 365) | [Email Import](#email-import) |
| mogą być po prostu wysyłane na adres DocBits przez zatwierdzonych nadawców | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-settings-overview-pl-20261109.png" alt="Strona ustawień Import z listą FTP Import i listą Email Import, każda z własnym przyciskiem New"><figcaption><p>Strona Import: lista FTP Import i lista Email Import, każda z własnym przyciskiem <strong>New</strong>.</p></figcaption></figure>

## Jak uzyskać dostęp

1. Przejdź do **Settings** → **Document Processing** → **Import**.
2. Rozwiń wymaganą sekcję. **FTP Import** i **Email Import** mają własne przyciski **New**. Sekcja **Inbound Emails** jest wyświetlana tylko wtedy, gdy opcja Inbound Emails jest włączona dla Twojej organizacji (zobacz [Inbound Emails](#inbound-emails)).

## View import flow

Przycisk **View import flow** w prawym górnym rogu otwiera **Settings** → **System & Administration** → **Infrastructure** na karcie **Import channels**. Daje przegląd tylko do odczytu skonfigurowanych folderów FTP i skrzynek e-mail, wraz z informacją, czy każdy z nich jest aktywny. Przycisk **Edit** w tym miejscu przenosi z powrotem na tę stronę. Zobacz [Infrastructure](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-overview-en-20261030.png" alt="Tabela FTP Import z przyciskiem New oraz kolumnami typu, serwera, nazwy użytkownika, portu, podorganizacji i katalogu"><figcaption><p>Użyj przycisku New w FTP Import, aby dodać połączenie z serwerem. W tym przykładzie istniejące wiersze połączeń są zasłonięte.</p></figcaption></figure>

### Wymagania

* Serwer FTP, FTPS lub SFTP osiągalny z poziomu usługi importu.
* Adres serwera, protokół, port, nazwa użytkownika i hasło przekazane przez administratora.
* Katalog importu oraz, jeśli wymagana jest archiwizacja, zatwierdzony katalog archiwum.

### Dodawanie nowego połączenia

Kliknij **New** w **FTP Import**. Połączenie tworzy się w kreatorze z trzema krokami (**Server Configuration**, **Options**, **Config**). Użyj **Next** i **Back**, aby przechodzić między krokami; **Save** jest dostępne dopiero w ostatnim kroku. Pola wymagane są oznaczone gwiazdką. **Cancel** lub ikona zamknięcia opuszcza kreatora bez zapisywania.

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-blank-form-en-20261030.png" alt="Kreator nowego połączenia FTP z polami SFTP, portu 22 i katalogów"><figcaption><p>Kreator połączenia FTP. Pola hasła i klucza API są zasłonięte; ten przykład nie został zapisany.</p></figcaption></figure>

**Krok 1: Server Configuration**

* **Type**: protokół transferu (**FTP**, **FTPS** lub **SFTP**). Domyślnie: **SFTP**. Wybierz protokół wymagany przez dostawcę serwera. Zwykły FTP wysyła dane bez szyfrowania, dlatego używaj SFTP lub FTPS, ilekroć serwer to obsługuje.
* **Port**: domyślnie **22** (standardowy port SFTP). Zmień go, gdy serwer używa innego portu, na przykład typowego portu FTP 21 lub portu FTPS 990. Kreator wyświetla wskazówkę **Connection Tip** z tą informacją.
* **Server name**: nazwa hosta lub adres serwera.
* **Username** i **Password**: dane logowania konta technicznego na serwerze. Użyj dedykowanego konta, które widzi tylko folder importu.
* **Ignore certificate** (tylko dla **FTP** i **FTPS**): pomija sprawdzanie certyfikatu bezpieczeństwa serwera. Domyślnie: wyłączone. Włącz tylko dla zaufanego serwera z certyfikatem samopodpisanym; usuwa to ochronę przed podszywaniem się pod serwer.

**Krok 2: Options**

* **Primary Directory**: katalog bazowy na serwerze.
* **Import Directory**: folder, który odczytuje DocBits. Lista folderów jest pobierana z serwera, dlatego jest dostępna dopiero po zapisaniu połączenia. Zapisz połączenie, a następnie otwórz **Edit**, aby wybrać folder.
* **Include Subfolder Files**: odczytuje także pliki w podfolderach. Domyślnie: wyłączone.
* **After Import** określa, co dzieje się z plikiem po zaimportowaniu. Obie opcje wzajemnie się wykluczają:
  * **Archive after Import** przenosi plik do wybranego **Archive directory**. Zalecane, ponieważ zawsze można sprawdzić oryginał. Gdy włączone jest **Include Subfolder Files**, katalog archiwum nie może znajdować się wewnątrz folderu importu; w przeciwnym razie kreator wyświetla błąd.
  * **Delete after Import** usuwa plik z serwera i wyświetla ostrzeżenie. Używaj tylko wtedy, gdy system źródłowy zachowuje własną kopię, ponieważ pliku nie można potem odzyskać z serwera.
  * Jeśli żadna z nich nie jest włączona, pliki pozostają na miejscu.
* **Document Type**: typ dokumentu przypisywany importowanym plikom.
* **File name matching patterns**: ogranicza, które nazwy plików są importowane. Pozostaw puste, aby uwzględnić wszystkie pliki.
* **Retry interval (min)** i **Retry duration (hours)**: jak często i jak długo DocBits ponawia próby przy błędnym połączeniu. Wartości domyślne: **60** minut i **48** godzin. Dozwolone wartości: od 5 do 1440 minut i od 1 do 168 godzin. Gdy czas ponawiania upłynie bez powodzenia, DocBits automatycznie dezaktywuje połączenie i po ponownym otwarciu wyświetla komunikat z ostatnim błędem połączenia.
* **Notification emails (comma-separated)**: adresy powiadamiane o problemach z połączeniem, na przykład o automatycznej dezaktywacji. Nieprawidłowe adresy są odrzucane przy zapisie.

**Krok 3: Config**

* **Sub-Organizations**: przypisuje importowane dokumenty do podorganizacji.
* **API Key**: istniejący klucz subskrypcji aplikacji Twojej organizacji. Ikona oka pokazuje lub ukrywa go; **Copy** kopiuje go do schowka. Te kontrolki nie tworzą nowego klucza. Zachowaj klucz w poufności; nie umieszczaj go na zrzutach ekranu ani w wiadomościach do pomocy technicznej.
* Dla już zapisanego połączenia krok 3 oferuje także **Test connection** (sprawdza logowanie teraz) i **Import** (natychmiast uruchamia import; używaj świadomie).

Kliknij **Save**, aby utworzyć połączenie. W menu **Actions** zapisanego wiersza wybierz **Activate**, gdy importy mają być uruchamiane.

### FTP Import Log

Przycisk dziennika obok **New** w **FTP Import** otwiera **Import Log** dla wszystkich połączeń FTP. Wyświetla każdy plik wraz ze statusem (**Completed**, **Failed** lub w toku), osiągniętym krokiem, nazwą pliku, ścieżką źródłową i docelową, połączeniem (konfiguracją), do którego należy, czasem utworzenia i ewentualnym błędem. Użyj filtra statusu i pola wyszukiwania, aby zawęzić listę. Przed ponowieniem importu sprawdź kolumnę błędów.

### Działania dla FTP

Menu **Actions** zapisanego połączenia udostępnia:

* **Test connection**: kontaktuje się ze skonfigurowanym serwerem, aby sprawdzić połączenie.
* **Connection Logs**: przeglądanie prób połączenia i błędów.
* **Import Log**: pokazuje zaimportowane pliki tego połączenia.
* **Activate/Deactivate**: włącza lub zatrzymuje automatyczne przetwarzanie dla tego połączenia.
* **Edit**: zmiana jego konfiguracji.
* **Delete**: usunięcie połączenia.

Testowanie, aktywacja, edycja i usuwanie wpływają na rzeczywiste połączenie. Przed ich użyciem sprawdź wybrany wiersz i organizację.

## Email Import

Podłączona skrzynka pocztowa jest oddzielna od przychodzącego adresu e-mail DocBits opisanego w sekcji [Inbound Emails](#inbound-emails). Wybierz metodę odpowiednią dla swojego procesu.

Lista pokazuje dla każdego połączenia nazwę użytkownika, adres e-mail, współdzielony adres e-mail, protokół, szyfrowanie, podorganizacje, folder, routing dokumentów, osobę, która ostatnio je zmieniła (**Updated By**), oraz czas (**Last Modified On**). Tekst wprowadzający zawiera link do dodatkowych informacji na stronie DocBits.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Tabela Email Import z przyciskiem New, ikoną dziennika importu i kolumnami konfiguracji skrzynki pocztowej"><figcaption><p>Użyj przycisku New dla połączenia skrzynki pocztowej lub ikony dziennika, aby przejrzeć importy. Istniejące wiersze połączeń i link informacyjny są zasłonięte.</p></figcaption></figure>

{% hint style="warning" %}
**Note**: Importowane będą tylko dokumenty o następujących typach plików.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**Jak rozpoznawane są załączniki**

Oprócz wymienionych powyżej rozszerzeń plików DocBits identyfikuje dokument również po jego **rzeczywistej zawartości** (sygnaturze pliku), a nie tylko po typie zawartości zadeklarowanym przez system pocztowy nadawcy. Ma to znaczenie w przypadku wiadomości **przekazywanych**: pośredniczące serwery pocztowe i bramy często oznaczają załącznik typem ogólnym (`application/octet-stream`) zamiast na przykład `application/pdf` lub `application/xml`. DocBits nadal rozpoznaje i importuje takie załączniki prawidłowo.

* **Przekazane wiadomości `.eml`** oraz załączniki Outlook **`winmail.dat`** (TNEF) są rozpakowywane, a dokumenty w nich zawarte są importowane.
* **Kodowanie XML:** gdy faktura XML zostanie oznaczona typem ogólnym (`application/octet-stream`), DocBits rozpoznaje ją po deklaracji `<?xml`, tolerując wiodący znacznik kolejności bajtów (BOM) **UTF-8** lub **UTF-16** (LE/BE) — obecnie tylko te kodowania BOM są automatycznie wykrywane na podstawie zawartości. Załącznik, który zachowuje nazwę pliku `.xml`, jest importowany niezależnie od kodowania.
* **Pomijane:** obrazy osadzone w wiadomości (loga podpisów / grafiki wbudowane — PNG, JPG, GIF, BMP) są pomijane po cichu i **nie** są liczone jako nieudane importy.

Jeśli załącznika nie można zaimportować, a opcja **„Reply to this email if import can not be done”** jest włączona dla adresu przychodzącego, skonfigurowany adres odpowiedzi otrzymuje powiadomienie.
{% endhint %}

### Dodawanie nowego połączenia IMAP

1. Kliknij **New** w **Email Import** i wybierz **IMAP** w sekcji **Protocol**.
2. W **Email Server Setup** wprowadź nazwę serwera, port, szyfrowanie (**SSL** lub **TLS**), nazwę użytkownika, adres e-mail i hasło. Użyj wartości wymaganych przez Twojego dostawcę poczty; port 993 jest typowym portem IMAP przez SSL, ale musi zgadzać się z ustawieniami dostawcy.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="Konfiguracja serwera poczty IMAP z protokołem, serwerem, portem, szyfrowaniem, danymi konta i przyciskiem Next"><figcaption><p>Przed kliknięciem Next uzupełnij wymagane pola serwera i konta. Obszar hasła jest zasłonięty; w tym przykładzie nie przesłano danych logowania do skrzynki.</p></figcaption></figure>

Ikona kopiowania obok **Password** kopiuje wprowadzone hasło do schowka. **Cancel** lub ikona zamknięcia opuszcza tego kreatora nowego połączenia bez zapisywania.

3. Kliknij **Next**, aby otworzyć **Options**. Zdecyduj, czy **Merge attached documents**, czy **Block duplicate filename import**. **Email Notification** włącza wiadomość potwierdzającą po imporcie; włączaj ją tylko wtedy, gdy takie zachowanie jest zamierzone.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Krok Options połączenia IMAP z łączeniem załączników, filtrowaniem zduplikowanych nazw plików, powiadomieniem e-mail oraz przyciskami Back i Next"><figcaption><p>Options oddziela zachowanie importu od powiadomień e-mail. W tym niezapisanym przykładzie oba pola wyboru i przełącznik powiadomień są wyłączone.</p></figcaption></figure>

4. Kliknij **Next**, aby otworzyć **Config**. Wybierz wymagane **Sub-Organizations**, sprawdź istniejący **API Key**, ustaw odbiorcę błędów importu i sprawdź **Document Routing**. Rozwiń **Advanced Settings** tylko wtedy, gdy proces wymaga dodatkowych opcji.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Krok Config połączenia IMAP z organizacją, zasłoniętym kluczem API, powiadomieniami o błędach, routingiem dokumentów, Advanced Settings i przyciskiem Save"><figcaption><p>Config łączy przypisanie organizacji, istniejący klucz, powiadomienia o błędach i routing. Klucz jest zasłonięty, a Save nie zostało użyte.</p></figcaption></figure>

W **Config** ikona oka pokazuje lub ukrywa istniejący **API Key**, a **Copy** kopiuje go do schowka. Żadna z tych kontrolek nie generuje nowego klucza.

5. Kliknij **Save**, gdy konfiguracja jest gotowa. Następnie użyj **Activate** w menu **Actions** zapisanego połączenia, aby uruchomić automatyczne przetwarzanie.

Dla zapisanego połączenia IMAP **Edit** udostępnia opcje folderu i obsługi po imporcie. Wybierz folder źródłowy i folder docelowy przenoszonych wiadomości dopiero po utworzeniu połączenia i możliwości wczytania dostępnych folderów.

### Działania dla IMAP

Menu **Actions** zapisanego połączenia udostępnia **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** i **Delete**. Test połączenia kontaktuje się ze skonfigurowaną skrzynką; aktywacja włącza przetwarzanie. Przed ponowieniem nieudanego importu przejrzyj dzienniki.

### Dodawanie nowego połączenia OAuth Office365

1. Kliknij **New** w **Email Import** i wybierz **OAuth Office365** w sekcji **Protocol**. W przypadku aplikacji dzierżawcy zarządzanej przez administratora wybierz **OAuth Office365 - Tenant** i postępuj zgodnie z opisem w [O365 Tenant](o365-tenant.md).
2. Przed uwierzytelnieniem sprawdź **Document Routing**.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="Konfiguracja OAuth Office365 z Document Routing i przyciskiem Authenticate przed uwierzytelnieniem Microsoft"><figcaption><p>Wybierz trasę przed Authenticate. Ten widok jest sprzed logowania; nie rozpoczęto żadnego uwierzytelniania Microsoft.</p></figcaption></figure>

3. Kliknij **Authenticate**, gdy połączenie ze skrzynką jest autoryzowane. Ukończ logowanie Microsoft kodem urządzenia przy użyciu kodu wyświetlonego przez DocBits, następnie wróć i wybierz **Finish Authentication**.
4. Po uwierzytelnieniu sprawdź opcje organizacji, folderu, skrzynki współdzielonej, folderu przenoszenia i powiadomień o błędach oferowane dla połączenia. Użyj **Next**, aby przejść do **Config**, gdy stanie się dostępne, a następnie zapisz zamierzone ustawienia.
5. Aktywuj zapisane połączenie, gdy automatyczne importy mają być uruchamiane. **Import**, jeśli jest oferowany dla zapisanego połączenia, uruchamia rzeczywisty import; używaj go świadomie.

### Działania dla OAuth Office365

Menu **Actions** zapisanego połączenia udostępnia **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** i **Delete**. Dezaktywacja zatrzymuje automatyczne przetwarzanie; usunięcie usuwa konfigurację.

### Import Log

Ikona dziennika w prawym górnym rogu **Email Import** służy do przeglądania importów we wszystkich skonfigurowanych połączeniach skrzynek pocztowych. Dla danego połączenia użyj akcji **Import Log** w zapisanym wierszu. Przed decyzją o ponowieniu sprawdź temat, nadawcę, status i dostępne szczegóły błędu.

## Inbound Emails

Inbound Emails to najprostszy sposób odbierania dokumentów: każda organizacja ma własny adres odbiorczy DocBits, a każdy zatwierdzony przez Ciebie nadawca może wysyłać na niego dokumenty. Logowanie do skrzynki nie jest potrzebne. Jest to oddzielne od opisanych powyżej połączeń skrzynek pocztowych.

Sekcja **Inbound Emails** jest wyświetlana tylko wtedy, gdy opcja Inbound Emails jest włączona dla Twojej organizacji. Administrator może ją włączyć w ustawieniach modułów organizacji (**Document Integration**); jeśli nie widzisz tej sekcji, zapytaj swojego administratora lub pomoc techniczną DocBits.

* **Info / E-Mail**: adres odbiorczy bieżącej organizacji i środowiska. Ikona kopiowania go kopiuje. Używaj dokładnie adresu wyświetlanego w tym miejscu.
* **Senders**: włącz, aby ograniczyć adres do zatwierdzonych nadawców. Wiadomości od niezatwierdzonego nadawcy są odrzucane i pojawiają się jako błędy w dzienniku. Użyj **Add new**, aby dodać kolejnego zatwierdzonego nadawcę i opcjonalnie przypisać podorganizację. Wiersz usuniesz jego przyciskiem usuwania.
* **Receiver**: włącz, aby wprowadzić adres odbiorcy dla tej organizacji. Gdy przełącznik jest włączony, pole adresu nie może być puste.
* **Notify sender** i **Notify sender on receipt**: przełączniki automatycznych wiadomości do nadawcy (drugi przy otrzymaniu wiadomości). W nowej konfiguracji oba są domyślnie wyłączone; włączaj je tylko wtedy, gdy nadawcy mają otrzymywać automatyczne wiadomości.
* **Notify error recipients**: po włączeniu wpisz adresy, które są informowane o nieudanych importach.
* **Save** zapisuje konfigurację. Samo dodanie wiersza lub zmiana przełącznika nie zapisuje jej. **Logs** otwiera dziennik wiadomości przychodzących.

W dzienniku **Errors** pokazuje tylko nieudane wiadomości, **Inbound** i **Outbound** wybierają kierunek wiadomości, a pole wyszukiwania zawęża listę. Rozwiń wiersz strzałką, aby zobaczyć każdy załącznik wraz ze statusem, utworzonym dokumentem i przyczyną niepowodzenia. Ikona kopiowania obok identyfikatora śledzenia (trace ID) kopiuje go na potrzeby rozwiązywania problemów. **Original email**, gdy jest dostępny dla wiersza przychodzącego, pobiera wybraną oryginalną wiadomość jako plik `.eml`; nie ponawia importu.

<figure><img src="../../../../.gitbook/assets/admin-save-en-accounting-email-v1.png" alt="Dozwolony nadawca zapisany przy wyłączonych powiadomieniach"><figcaption><p>Dozwolony nadawca zapisany przy wyłączonych powiadomieniach</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-error-en-accounting-email-v1.png" alt="Nieudany import z załącznikiem, przyczyną i identyfikatorem śledzenia"><figcaption><p>Nieudany import z załącznikiem, przyczyną i identyfikatorem śledzenia</p></figcaption></figure>

## Samouczek wideo: skrzynka odbiorcza e-mail i rozwiązywanie błędów

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/pl.mp4" %}
Skrzynka odbiorcza e-mail i rozwiązywanie błędów
{% endembed %}

[Oglądaj z napisami i rozdziałami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/pl.html)

Film pokazuje przychodzący adres DocBits (oddzielny od podłączonej skrzynki pocztowej). Najważniejsze punkty:

* Sprawdź wyświetlany adres odbiorczy. Należy dokładnie do tej organizacji i środowiska; używaj adresu, który jest tam pokazany.
* Ogranicz skrzynkę odbiorczą do zatwierdzonych nadawców, zapisz i otwórz ustawienie ponownie, aby potwierdzić, że lista nadawców została zachowana.
* W dzienniku sprawdź temat, nadawcę i załącznik, a następnie otwórz utworzony dokument i porównaj nazwę pliku, numer faktury, dostawcę i kwotę. Pomyślny import nic nie mówi o zatwierdzeniu ani księgowaniu w ERP.
* Dla odrzuconej wiadomości przeszukaj dziennik wiadomości przychodzących za pomocą filtra błędów. Szczegóły wskazują przyczynę (na przykład niezatwierdzonego nadawcę). Sprawdź listę nadawców, a w przypadku błędów technicznych przekaż pomocy technicznej identyfikator śledzenia i komunikat o błędzie, zamiast wielokrotnie uruchamiać import.
