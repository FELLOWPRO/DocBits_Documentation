# Sprawdzanie połączenia WebSocket

Nowe dokumenty pojawiają się na [pulpicie](dashboard/README.md) dopiero po odświeżeniu strony? Jeśli listy lub liczniki przestały się aktualizować, administrator może użyć narzędzia **WebSocket Debug Console** przed utworzeniem zgłoszenia lub na prośbę zespołu wsparcia.

## Otwórz konsolę

Zaloguj się jako administrator. W szybkim wyszukiwaniu wpisz **WebSocket Debug Console** lub otwórz `/debug-websocket` w swoim środowisku, na przykład `https://sandbox.docbits.com/debug-websocket`. Przy innych problemach z połączeniem [kolektor danych debugowania](debug-collector.md) rejestruje żądania sieciowe, błędy i informacje o środowisku sesji.

<figure><img src="../../.gitbook/assets/diagnostic-socket-pl-20261231.png" alt="WebSocket Diagnostics ze stanem połączenia, uwierzytelnianiem, źródłem danych i testami ręcznymi"><figcaption><p>Przyciski mają angielskie nazwy również w polskim profilu. Część danych połączenia i sesji jest zasłonięta.</p></figcaption></figure>

## Sprawdź, czy napływają dane

W sekcji **WebSocket Diagnostics** porównaj trzy wskaźniki.

1. **Connection Status** podaje adres i stan połączenia. **Connecting...** oznacza próbę nawiązania połączenia, **Connected** otwarte połączenie, a **Error** błąd.
2. **Authentication** wskazuje, czy sesja jest uwierzytelniona, i podaje długość tokenu. Jeśli jednocześnie widzisz **Connected** i **Not authenticated**, połączenie jest otwarte, ale sesja nie została uwierzytelniona. Może to wyjaśniać brak aktualizacji.
3. **Dashboard Data Flow** pokazuje źródło danych, czas ostatniej aktualizacji, liczbę dokumentów i stan wewnętrznego wskaźnika. **HTTPS API** oznacza pobieranie danych za pomocą osobnych żądań. **WebSocket** oznacza korzystanie z połączenia w czasie rzeczywistym.

**Real-time Logs (Last 10)** pokazuje do dziesięciu komunikatów od najnowszego. Niebieski oznacza informację, zielony powodzenie, pomarańczowy ostrzeżenie, a czerwony błąd. Zachowaj przydatne komunikaty przed wyczyszczeniem listy przyciskiem **Clear Logs** i odtworzeniem problemu.

## Wykonaj testy

| Przycisk w sekcji Manual Testing | Wynik |
| --- | --- |
| **Test WebSocket Connection** | Ponownie nawiązuje połączenie i zapisuje wynik w dzienniku. Sprawdź ponownie uwierzytelnienie. |
| **Request Dashboard Data** | Wysyła żądanie danych pulpitu przez połączenie w czasie rzeczywistym. Porównaj odpowiedź z oczekiwanymi dokumentami. |
| **Export Diagnostics** | Pobiera plik JSON ze stanem połączenia, ostatnimi komunikatami i informacjami o przepływie danych. |

W sekcji **Live Testing** sprawdzisz poszczególne etapy.

- **WebSocket Endpoint** pokazuje używany adres. **Test Endpoint Accessibility** wysyła zwykłe żądanie internetowe. Odpowiedź serwera nie gwarantuje odbioru aktualizacji.
- W **Dashboard Data Request** wpisz opcjonalne filtry w formacie JSON. Użyj `{}`, aby wykonać test bez dodatkowych filtrów. Jeśli odpowiedź wskazuje zero dokumentów, sprawdź organizację, uprawnienia i filtry.
- W **Channel Subscription** przycisk **Subscribe** włącza subskrypcję kanału, a **Unsubscribe** ją wyłącza. Domyślny kanał to `dashboard`. Bez subskrypcji nie otrzymasz aktualizacji z tego kanału.
- **Last Response** pokazuje ostatnią odpowiedź w formacie JSON ze znacznikiem czasu i ewentualnymi błędami.

## Przygotuj zgłoszenie

Po teście połączenia i wysłaniu żądania danych sprawdź ostatnie komunikaty. Usuń dane poufne z eksportu i skopiowanych odpowiedzi. Przy [tworzeniu zgłoszenia](technical-support-in-docbits/create-a-ticket.md) podaj czas, oczekiwany wynik i zaobserwowany rezultat. Dołącz przydatne dane.
