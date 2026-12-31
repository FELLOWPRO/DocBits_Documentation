# WatchDog

**Jak skan z biura trafia do systemu ERP?**

WatchDog działa w sieci firmy jako usługa systemu Windows. Wykrywa nowe pliki w monitorowanych folderach i przesyła je do DocBits. Po przetworzeniu dokumentów pobiera zadania eksportu lokalnego i przekazuje wyniki do folderu docelowego lub systemu ERP.

**1. Co monitoruje WatchDog?**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part1/1df164462eb8/pl.mp4" %}

[Obejrzyj z polskimi napisami · 2:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/0fd88f83aab0435f/index.html?v=short-watchdog-overview-part1)

**2. Kiedy potrzebujesz usługi WatchDog, a kiedy wystarczy chmura?**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part2/ac0d8eef9583/pl.mp4" %}

[Obejrzyj z polskimi napisami · 1:53](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/0fd88f83aab0435f/index.html?v=short-watchdog-overview-part2)

**3. Droga dokumentu z folderu skanera przez DocBits do systemu ERP**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part3/bbc6b79118ca/pl.mp4" %}

[Obejrzyj z polskimi napisami · 2:40](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/0fd88f83aab0435f/index.html?v=short-watchdog-overview-part3)

<figure><img src="../../../.gitbook/assets/watchdog-overview-pl.svg" alt="WatchDog: monitorowanie folderów, przetwarzanie w DocBits i cele eksportu."><figcaption><p>WatchDog: monitorowanie folderów, przetwarzanie w DocBits i cele eksportu.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-infographic-pl.png" alt="WatchDog łączy foldery w sieci lokalnej z chmurą DocBits i przekazuje wyniki do systemów docelowych."><figcaption></figcaption></figure>

## Najważniejsze funkcje

* **Automatyczne monitorowanie folderów** — obserwuje ścieżki lokalne i ścieżki sieciowe UNC pod kątem nowych plików PDF
* **Obsługa wielu konfiguracji** — wiele konfiguracji importu/eksportu na instancję
* **6 metod eksportu** — Folder lokalny, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Automatyczne aktualizacje** — automatyczne aktualizacje wersji z możliwością cofnięcia w przypadku awarii
* **Zdalne zarządzanie** — uruchom ponownie, zaktualizuj i skonfiguruj z poziomu DocBits

## Szybki start

<figure><img src="../../../.gitbook/assets/watchdog-tabs-pl-38e52d3f9a.png" alt="W ustawieniach otwórz WatchDog i wybierz kartę Ogólny."><figcaption><p>W ustawieniach otwórz WatchDog i wybierz kartę Ogólny.</p></figcaption></figure>

### 1. Pobierz WatchDog

<figure><img src="../../../.gitbook/assets/watchdog-download-pl-aaac6f4d2f.png" alt="Kliknij Pobierz teraz, aby pobrać instalator dla systemu Windows."><figcaption><p>Kliknij Pobierz teraz, aby pobrać instalator dla systemu Windows.</p></figcaption></figure>

### 2. Skonfiguruj za pomocą klucza API

Otwórz **wiersz polecenia jako administrator**. Zastąp `YOUR_API_KEY` swoim kluczem API i wykonaj polecenie.

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> Klucz API swojej organizacji znajdziesz na karcie **Ogólny** w ustawieniach WatchDog. Nie udostępniaj go innym osobom.

### 3. Zainstaluj jako usługę Windows

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Utwórz konfiguracje w DocBits

Wszystkie konfiguracje importu i eksportu tworzone są bezpośrednio w aplikacji **DocBits**:

W ustawieniach otwórz WatchDog i wybierz kartę Konfiguracje.

* **Konfiguracje importu** — zdefiniuj foldery obserwowane i typy dokumentów
* **Konfiguracje eksportu** — zdefiniuj miejsca docelowe eksportu, szablony XSLT i metody eksportu

> **Ważne:** Konfiguracje eksportu wymagają **typu dokumentu** (`doc_type`). Konfiguracje bez typu dokumentu zostaną odrzucone.

### 5. Automatyczne uruchamianie (opcjonalnie)

Aby automatycznie uruchomić WatchDog podczas rozruchu:

1. Otwórz **Usługi** (`Win + R` → `services.msc`)
2. Znajdź **WatchDog** na liście
3. Ustaw **Typ uruchomienia** na **Automatyczny (opóźnione uruchomienie)**

## Dokumentacja poleceń

| Polecenie | Opis |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Skonfiguruj klucz API i połącz się z DocBits |
| `WatchDog.exe install` | Zainstaluj jako usługę systemu Windows |
| `WatchDog.exe start` | Uruchom usługę |
| `WatchDog.exe stop` | Zatrzymaj usługę |
| `WatchDog.exe debug` | Uruchom w trybie konsoli, aby rozwiązać problemy |
| `WatchDog.exe --version` | Pokaż aktualną wersję |
| `WatchDog.exe --list-folders` | Lista skonfigurowanych folderów obserwowanych |
| `WatchDog.exe remove` | Odinstaluj usługę |

## Dodatkowe zasoby

* [Instalacja WatchDog](watchdog-installation.md)
* [Konfiguracja WatchDog](watchdog-v2-configuration.md)
* [Pytania administratorów o WatchDog](watchdog-admin-faq.md)
