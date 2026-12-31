# Sprawdzanie pamięci podręcznej aplikacji PWA

Po aktualizacji DocBits wyświetla pustą stronę lub nadal wczytuje stare pliki? Administrator może sprawdzić w przeglądarce, w której wystąpił problem, wersję aplikacji, pamięci podręczne i rejestracje skryptów Service Worker. Te informacje pomagają ustalić przyczynę problemu.

## Otwórz diagnostykę

W odpowiednim środowisku otwórz `/debug/pwa-cache-status`. Na produkcji użyj adresu `https://app.docbits.com/debug/pwa-cache-status`. Strony nie ma na pasku bocznym. Na pulpicie możesz też otworzyć [globalne szybkie wyszukiwanie](../global-quick-search.md) skrótem **Ctrl + K** (**Cmd + K** w macOS), wyszukać **PWA Cache Status** i nacisnąć **Enter** na wybranym wyniku.

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-pl-20261231.png" alt="Diagnostyka skryptów Service Worker, wersji i pamięci podręcznych z czterema przyciskami"><figcaption><p>Przyciski mają angielskie nazwy również w polskim profilu. Nazwy pamięci podręcznych są zasłonięte. Wersje i liczby zależą od przeglądarki i środowiska.</p></figcaption></figure>

## Zinterpretuj wyniki

- W sekcji **Service Worker** pole **Available** wskazuje, czy przeglądarka obsługuje tę funkcję. **Registrations** podaje liczbę rejestracji dla bieżącego źródła. Wartość **Yes** nie potwierdza instalacji PWA, kontroli strony przez skrypt Service Worker ani poprawnego działania aplikacji.
- **Version** porównuje wczytaną wersję (**Current**) z wartością odniesienia zapisaną w przeglądarce (**Stored**). **Mismatch** pokazuje **Yes** tylko wtedy, gdy obie wartości są znane i różne. Jeśli pole **Current** jest puste lub w polu **Stored** widnieje **Not set**, wynik **No** jest możliwy nawet przy nieaktualnych plikach.
- **Cached Items** podaje nazwy i liczbę pamięci podręcznych w CacheStorage dla tego źródła. **No caches found** dotyczy tylko tej listy. Licznik pomija pojedyncze pliki, zwykłą pamięć podręczną HTTP i inne dane przeglądarki.

Brak obsługi funkcji lub błąd odczytu również może skutkować pustym polem lub zerowym licznikiem.

## Wybierz działanie

**Uwaga** — Źródło określają protokół, nazwa hosta i port. Czyszczenie obejmuje wszystkie ścieżki tego źródła i może usunąć zasoby innych aplikacji dostępne offline. Kolejne wczytanie może potrwać dłużej i wymagać połączenia z siecią.

| Przycisk | Działanie |
| --- | --- |
| **Reload Page** | Ponownie wczytuje stronę w zwykły sposób. Przeglądarka nadal może korzystać z pamięci podręcznych i skryptów Service Worker. |
| **Clear All Caches** | Próbuje usunąć wszystkie pamięci podręczne z CacheStorage dla tego źródła i odświeża diagnostykę. |
| **Unregister Service Workers** | Próbuje wyrejestrować wszystkie skrypty Service Worker dla tego źródła i odświeża widok. Sprawdź ponownie liczbę rejestracji. |
| **Emergency Cleanup** | Próbuje wykonać obie operacje i planuje zwykłe ponowne wczytanie strony. DocBits próbuje zapisać nową wartość odniesienia tylko po powodzeniu obu operacji i jeśli bieżąca wersja jest znana. Sam zapis też może się nie udać. Po nieudanym czyszczeniu pozostaje poprzednia wartość. |

## Jeśli strona nadal jest pusta

1. Zapisz wartości **Current**, **Stored** i **Mismatch**, liczbę rejestracji oraz nazwy pamięci podręcznych.
2. Najpierw wybierz **Reload Page**.
3. Jeśli problem nadal występuje, sprawdź źródło i oceń ryzyko utraty danych. Jeśli możesz usunąć dane, wybierz **Clear All Caches**, wczytaj stronę ponownie i porównaj wyniki.
4. Użyj **Emergency Cleanup** tylko wtedy, gdy strona pozostaje pusta. Sprawdź wartości również po komunikacie o powodzeniu lub automatycznym przeładowaniu strony.
5. W razie błędu zachowaj poprzednią wartość odniesienia do diagnostyki. Otwórz [kolektor danych debugowania](../debug-collector.md) skrótem **Ctrl + Shift + P** i usuń z raportu poufne dane przed wysłaniem go do zespołu wsparcia.
