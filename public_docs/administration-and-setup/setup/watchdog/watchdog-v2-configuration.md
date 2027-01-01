# Konfiguracja WatchDog

Ten przewodnik wyjaśnia, jak skonfigurować usługę WatchDog w aplikacji DocBits. Otwórz **Ustawienia** i wyszukaj **WatchDog**. Zobaczysz cztery karty. Stan usługi sprawdzisz na karcie **Ogólny**, a reguły eksportu znajdziesz na karcie **Konfiguracje**.

<figure><img src="../../../.gitbook/assets/watchdog-tabs-1164-pl.svg" alt="Cztery karty w ustawieniach WatchDog"><figcaption><p>Cztery karty w ustawieniach usługi WatchDog w DocBits.</p></figcaption></figure>

---

## 1. Karta Ogólny <a href="#id-1.-karta-general" id="id-1.-karta-general"></a>

Karta **Ogólny** zawiera instrukcje konfiguracji, linki do pobrania i ustawienia aktualizacji.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-pl.png" alt="Sekcja Pobierz WatchDog z przyciskiem Pobierz teraz"><figcaption><p>Ilustracja pochodzi ze środowiska testowego. Pobierz program ze środowiska DocBits swojej organizacji.</p></figcaption></figure>

### 1.1 Pobieranie i konfiguracja

* Pobierz najnowszy plik `WatchDog.exe` za pomocą przycisku **Pobierz teraz**
* Skopiuj wyświetlony klucz API
* Uruchom polecenie konfiguracyjne w Wierszu polecenia z uprawnieniami administratora:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

### 1.2 Harmonogram automatycznej aktualizacji

| Opcja | Interwał |
| :--- | :--- |
| Tylko przy uruchomieniu | Sprawdzanie jednorazowo przy uruchomieniu |
| Co godzinę | Co 3600 sekund |
| Codziennie | Co 86400 sekund |
| Co tydzień | Co 604800 sekund |

---

## 2. Karta Konfiguracje <a href="#id-2.-karta-configurations" id="id-2.-karta-configurations"></a>

Wybierz **Nowa konfiguracja importu** lub **Nowa konfiguracja eksportu**. Wszystkie konfiguracje są tworzone bezpośrednio w DocBits — lokalne pliki konfiguracyjne nie są potrzebne.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-pl.png" alt="Karta Konfiguracje z przyciskami tworzenia konfiguracji eksportu i importu"><figcaption><p>Na liście sprawdź podorganizację, typ dokumentu i stan wybranej konfiguracji.</p></figcaption></figure>

### 2.1 Konfiguracje importu

Zdefiniuj, gdzie WatchDog monitoruje nowe dokumenty.

<figure><img src="../../../.gitbook/assets/watchdog-import-1164-pl.png" alt="Nowa konfiguracja importu z polami ścieżki folderu obserwowanego i folderu sukcesu" width="600"><figcaption><p>WatchDog pobiera pliki z obserwowanego folderu. Jeśli wskażesz folder sukcesu, po udanym imporcie usługa przeniesie do niego pliki.</p></figcaption></figure>

| Pole | Opis |
| :--- | :--- |
| **Nazwa konfiguracji** | Wyświetlana nazwa tej konfiguracji |
| **Ścieżka folderu obserwowanego** | Katalog monitorowany pod kątem nowych dokumentów (wymagane) |
| **Ścieżka folderu sukcesu** | Miejsce, do którego pliki są przenoszone po udanym imporcie |
| **Typ dokumentu** | INVOICE, CREDIT\_NOTE, PURCHASE\_ORDER itd. |
| **Podorganizacja** | Opcjonalne — kieruje dokumenty do określonej podorganizacji |

### 2.2 Konfiguracje eksportu

Wybierz **Typ dokumentu**. W polu **Eksport** wskaż usługę WatchDog, która w tej wersji widnieje jako **Pies podwórzowy**. W polu **Eksport XML** wpisz pełną ścieżkę folderu docelowego.

> **Ważne:** Konfiguracje eksportu **wymagają teraz typu dokumentu** (`doc_type`). Konfiguracje bez typu dokumentu zostaną odrzucone przez system.

| Pole | Opis |
| :--- | :--- |
| **Tytuł konfiguracji** | Wyświetlana nazwa tej konfiguracji |
| **Typ dokumentu** | Wymagane — INVOICE, CREDIT\_NOTE itd. |
| **Eksport** | Sposób eksportu dokumentów (patrz poniżej) |
| **Eksport XML** | Katalog docelowy dla eksportów do folderu |
| **Kolejność wykonywania** | Priorytet, gdy pasuje wiele konfiguracji (domyślnie: 1) |
| **Szablon XSLT** | Opcjonalne — szablon transformacji XML |

### 2.3 Metody eksportu

| Metoda | Opis |
| :--- | :--- |
| **Folder lokalny lub sieciowy** | WatchDog zapisuje plik XML we wskazanym folderze. Aby zapisać też PDF, włącz **Eksportuj PDF**. |
| **Infor IDM** | Przesyłanie do Infor Document Management |
| **Infor BOD** | Wysyłanie BOD XML do Infor ERP / SAP |
| **ION API** | Wywoływanie punktów końcowych Infor ION API |
| **GLS840MI** | Przetwarzanie wsadowe M3 (przez REST API) |
| **REST API** | Wysyłanie do zewnętrznego API z uwierzytelnianiem ION OAuth |

<figure><img src="../../../.gitbook/assets/watchdog-export-1164-pl.png" alt="Konfiguracja eksportu z polem Eksport XML i przełącznikiem Eksportuj PDF"><figcaption><p>Opcja „Pies podwórzowy” w polu Eksport oznacza usługę WatchDog. Aby oprócz pliku XML zapisać też PDF, włącz opcję Eksportuj PDF.</p></figcaption></figure>

### 2.4 Opcje przetwarzania

* **Separator kodów kreskowych:** Automatyczny podział wielostronicowych dokumentów na podstawie kodów kreskowych
* **DocBits Operator:** Włącza zadania automatyzacji przeglądarki

---

## 3. Stan usługi na karcie Ogólny <a href="#id-3.-karta-status" id="id-3.-karta-status"></a>

Monitoruj kondycję i aktywność usługi WatchDog.

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-pl.png" alt="Stan usługi WatchDog, czas ostatniego połączenia, wersja i zasoby systemu"><figcaption><p>Pole „Wolny dysk” pokazuje ilość wolnego miejsca na dysku. Aby sprawdzić wynik eksportu konkretnego dokumentu, otwórz kartę Dzienniki.</p></figcaption></figure>

### Informacje o statusie

| Pole | Opis |
| :--- | :--- |
| **Ostatnio widziany** | Czas ostatniego kontaktu usługi z DocBits |
| **Aktualna wersja** | Wersja programu zainstalowana na serwerze |
| **Wolna pamięć RAM** | Pamięć dostępna na komputerze, na którym działa usługa |
| **Wolny dysk** | Ilość wolnego miejsca na dysku tego komputera w GB |

Informacje o ponownym uruchomieniu usługi i aktualizacjach znajdziesz na karcie **Dzienniki**. Opis pól technicznych zawiera [FAQ dla administratora](watchdog-admin-faq.md).

### Wskaźnik kondycji

| Status | Znaczenie |
| :--- | :--- |
| ✅ **Online** | WatchDog jest połączony i aktywny |
| ⚠️ **Offline** | Brak heartbeat od ponad 30 sekund |
| ❌ **Nie zainstalowano** | WatchDog nigdy nie połączył się z tą organizacją |

---

## 4. Karta Dzienniki <a href="#id-4.-karta-logs" id="id-4.-karta-logs"></a>

Przeglądaj wszystkie zdarzenia WatchDog zapisane w OpenSearch.

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-pl.png" alt="Wyszukiwarka dzienników z filtrami poziomu dziennika i zakresu czasu"><figcaption><p>Wybierz zakres czasu i odszukaj identyfikator dokumentu. Porównaj wpis o rozpoczęciu eksportu z informacją o wyniku.</p></figcaption></figure>

* W polu **Przeszukaj dzienniki** wpisz słowo kluczowe, np. `export`. Ustaw **Poziom dziennika** i **Zakres czasu**.
* Typy zdarzeń: `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED`, `SERVICE_RESTART_COMPLETED`

---

## 5. Karta Szablony XSLT <a href="#id-5.-karta-xslt-templates" id="id-5.-karta-xslt-templates"></a>

Zarządzaj szablonami transformacji XSLT używanymi do eksportów XML.

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-pl.png" alt="Karta Szablony XSLT z przyciskiem Nowy szablon"><figcaption><p>Kliknij Nowy szablon, aby określić sposób przekształcenia pliku XML.</p></figcaption></figure>

* Kliknij **Nowy szablon**, a następnie **Utwórz nowy szablon**. Uzupełnij pola **Nazwa szablonu** i **Zawartość XSLT**.
* **Walidacja na żywo** — testuj szablony na przykładowym XML z analizą pól
* Łącz szablony z konfiguracjami eksportu
* Zobacz liczbę użyć (które konfiguracje używają danego szablonu)

<figure><img src="../../../.gitbook/assets/watchdog-editor-1164-pl.png" alt="Edytor szablonu z polami nazwy, typu dokumentu i zawartości XSLT"><figcaption><p>W polu „Zweryfikuj przeciwko” wybierz typ dokumentu, a następnie kliknij Sprawdź poprawność XSLT.</p></figcaption></figure>

---

## 6. Eksport na karcie Konfiguracje <a href="#id-6.-karta-konfiguracja-eksportus" id="id-6.-karta-konfiguracja-eksportus"></a>

Na karcie **Konfiguracje** odszukaj regułę eksportu według nazwy. Sprawdź jej stan, podorganizację i typ dokumentu. Aby zmienić regułę, skorzystaj z kolumny **Akcje**. Czas ostatniego połączenia z usługą znajdziesz na karcie **Ogólny**.

**Powiązane instrukcje** · [WatchDog](README.md)
