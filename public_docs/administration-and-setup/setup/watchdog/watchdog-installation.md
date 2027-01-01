# Instalacja WatchDog

<figure><img src="../../../.gitbook/assets/watchdog-setup-1164-pl.svg" alt="Instalacja WatchDog w systemie Windows"><figcaption><p>Od przygotowania folderów do sprawdzenia pierwszego połączenia z DocBits.</p></figcaption></figure>

> **Zalecane:** Użyj nowoczesnej konfiguracji opisanej poniżej. Konfiguracje WatchDog są teraz tworzone bezpośrednio w aplikacji DocBits — lokalne pliki konfiguracyjne nie są potrzebne.

## Wymagania wstępne

* Windows Server lub Windows 10/11
* Dostęp administratora
* Łączność sieciowa z API DocBits
* Klucz API DocBits (dostępny w Ustawienia → WatchDog → Ogólny)

## Kroki instalacji

### 1. Utwórz wymagane foldery

Utwórz katalog główny i podfoldery dla WatchDog:

```
C:\WatchDog\              ← WatchDog executable
C:\WatchDog\Import\       ← Watch folder for incoming documents
C:\WatchDog\Processed\    ← Success folder for processed documents
C:\WatchDog\Export\        ← Export folder for exported files
```

> **Uwaga:** Zaleca się używanie ścieżek lokalnych. Ścieżki sieciowe UNC (np. `\\server\share`) są obsługiwane, ale mogą wymagać Polling Observer, aby niezawodnie wykrywać pliki.

### 2. Pobierz WatchDog

Pobierz `WatchDog.exe` z aplikacji DocBits:

**Ustawienia → WatchDog → Ogólny → Pobierz teraz**

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-pl.png" alt="Sekcja Pobierz WatchDog z przyciskiem Pobierz teraz"><figcaption><p>Ilustracja pochodzi ze środowiska testowego. Pobierz program ze środowiska DocBits swojej organizacji.</p></figcaption></figure>

Umieść pobrany plik `WatchDog.exe` w `C:\WatchDog\`.

### 3. Skonfiguruj połączenie z API

Otwórz **Wiersz polecenia (CMD)** jako **Administrator** i uruchom:

```powershell
cd C:\WatchDog
WatchDog.exe -api YOUR_API_KEY
```

To połączy WatchDog z Twoją organizacją DocBits i automatycznie pobierze konfiguracje.

### 4. Zainstaluj jako usługę systemu Windows

```powershell
WatchDog.exe install
```

### 5. Uruchom usługę

```powershell
WatchDog.exe start
```

### 6. Utwórz konfiguracje w DocBits

Przejdź w DocBits do **Ustawienia → WatchDog → Konfiguracje**:

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-pl.png" alt="Karta Konfiguracje z przyciskami tworzenia konfiguracji eksportu i importu"><figcaption><p>Na liście sprawdź podorganizację, typ dokumentu i stan wybranej konfiguracji.</p></figcaption></figure>

* Kliknij **Nowa konfiguracja importu**, aby ustawić foldery nadzorowane
* Kliknij **Nowa konfiguracja eksportu**, aby ustawić miejsca docelowe eksportu

> **Ważne:** Konfiguracje eksportu wymagają **typu dokumentu**. Wszystkie konfiguracje są zarządzane centralnie w DocBits, a nie w lokalnych plikach konfiguracyjnych.

### 7. Ustaw automatyczne uruchamianie

1. Otwórz **Usługi** (`Win + R` → `services.msc`)
2. Znajdź **WatchDog** na liście usług
3. Kliknij dwukrotnie, aby otworzyć właściwości
4. Ustaw **Typ uruchomienia** na **Automatyczny (opóźniony start)**
5. Kliknij **OK**

## Weryfikacja instalacji

Po instalacji sprawdź stan WatchDog w DocBits:

**Ustawienia → WatchDog → Ogólny**

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-pl.png" alt="Stan usługi WatchDog, czas ostatniego połączenia, wersja i zasoby systemu"><figcaption><p>Pole „Wolny dysk” pokazuje ilość wolnego miejsca na dysku. Aby sprawdzić wynik eksportu konkretnego dokumentu, otwórz kartę Dzienniki.</p></figcaption></figure>

* ✅ **Online** — WatchDog jest połączony i wysyła heartbeat
* Sprawdź wersję i czas ostatniego połączenia. Następnie [skonfiguruj foldery](watchdog-v2-configuration.md) i sprawdź import jednego dokumentu. W razie problemów zajrzyj do [FAQ dla administratora](watchdog-admin-faq.md).

## Opis poleceń

| Polecenie | Opis |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Konfiguruje klucz API |
| `WatchDog.exe install` | Instaluje jako usługę systemu Windows |
| `WatchDog.exe start` | Uruchamia usługę |
| `WatchDog.exe stop` | Zatrzymuje usługę |
| `WatchDog.exe debug` | Uruchamia w trybie konsoli (do rozwiązywania problemów) |
| `WatchDog.exe remove` | Odinstalowuje usługę |
| `WatchDog.exe --version` | Pokazuje bieżącą wersję |
| `WatchDog.exe --list-folders` | Wyświetla skonfigurowane foldery nadzorowane |
| `WatchDog.exe --add-folder PATH` | Dodaje folder nadzorowany |
| `WatchDog.exe --remove-folder PATH` | Usuwa folder nadzorowany |

---

## Starsza wersja: konfiguracja V1 (przestarzała)

Poniższa metoda konfiguracji V1 z lokalnymi plikami konfiguracyjnymi jest **przestarzała**. Zamiast niej użyj nowoczesnej konfiguracji opartej na API, opisanej powyżej.

<details>
<summary>Konfiguracja V1 (kliknij, aby rozwinąć)</summary>

Poniższe cztery ilustracje przedstawiają angielski interfejs wersji 1. Przy instalacji bieżącej wersji skorzystaj z instrukcji powyżej.

### Konfigurowanie WatchDog w DocBits (V1)

1. **Dostęp do ustawień WatchDog**
   * Przejdź do **Ustawienia → System i administracja → WatchDog**
2. **Ustawienia folderów**
   * Zdefiniuj ścieżki: `C:/WatchDog/Read` i `C:/WatchDog/Processed`

   <figure><img src="../../../.gitbook/assets/watchdog_folder_settings.png" alt="V1 · Foldery wejściowe i wyjściowe"><figcaption><p>Foldery wejściowe i wyjściowe (zrzut archiwalny z wersji 1 w języku angielskim).</p></figcaption></figure>

3. **Ustawienia ogólne**
   * Wybierz typy dokumentów, skonfiguruj miejsce docelowe eksportu

   <figure><img src="../../../.gitbook/assets/watchdog_general_settings_doctypes.png" alt="V1 · Typy dokumentów i miejsce docelowe"><figcaption><p>Typy dokumentów i miejsce docelowe (zrzut archiwalny z wersji 1 w języku angielskim).</p></figcaption></figure>

4. **Konfiguracje eksportu**
   * Pokazuje skonfigurowane eksporty dla przetwarzania lokalnego (on-premise)

   <figure><img src="../../../.gitbook/assets/watchdog_export_configurations_list.png" alt="V1 · Lista konfiguracji eksportu"><figcaption><p>Lista konfiguracji eksportu (zrzut archiwalny z wersji 1 w języku angielskim).</p></figcaption></figure>

5. **Pobierz konfigurację**
   * Pobierz `watchdog-config.json` i umieść go w `C:\WatchDog\`

   <figure><img src="../../../.gitbook/assets/watchdog_download_configuration.png" alt="V1 · Pobieranie pliku konfiguracyjnego"><figcaption><p>Pobieranie pliku konfiguracyjnego (zrzut archiwalny z wersji 1 w języku angielskim).</p></figcaption></figure>

</details>

**Powiązane instrukcje** · [WatchDog](README.md)
