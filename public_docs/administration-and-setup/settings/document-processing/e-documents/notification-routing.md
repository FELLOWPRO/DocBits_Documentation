# Routing powiadomień

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207-pl.png" alt="Strona Agenci powiadomień dla pracowników AI z pięcioma trasami powiadomień, zwiniętą sekcją Zaawansowane i kartami Dostępni agenci"><figcaption><p>Trasy powiadomień, sekcja Zaawansowane i dostępni agenci.</p></figcaption></figure>

Gdy przychodząca e-faktura nie przejdzie walidacji, DocBits może powiadomić dostawcę o problemie. **Routing powiadomień** pozwala zdecydować, który agent powiadomień (agent AI Workforce przygotowujący wiadomość) obsługuje który rodzaj wyniku, tak aby na przykład problemy z danymi bankowymi i problemy z numerem VAT otrzymywały odpowiednio dopasowane wiadomości.

Otwórz go w **Ustawienia** → **Przetwarzanie dokumentów** → **Dokumenty elektroniczne** → **Akcje** (tytuł strony to **Agenci powiadomień dla pracowników AI**). Działa tylko wtedy, gdy w [ustawieniach Dokumentów elektronicznych](README.md) włączone są **Waliduj przychodzące e-faktury** oraz **Powiadom dostawcę o odrzuceniu**.

DocBits wybiera najdłuższy pasujący prefiks. Na przykład `BR-DE-15` ma pierwszeństwo przed `BR-DE-`. Gdy nic nie pasuje, zgłoszenie trafia do domyślnego agenta. Trzy błędy IBAN przypisane temu samemu agentowi tworzą jedno zadanie na walidację. Błąd VAT przypisany innemu agentowi tworzy osobne zadanie.

Odrzucenie włącza blokadę. Przy kontynuacji raport zachowuje błędy. Tryb samego rejestrowania zamienia je na ostrzeżenia, chyba że kontrola została przerwana. W tym trybie DocBits nie blokuje faktury i nie powiadamia dostawcy.

Ręczne odrzucenie zapisuje przyczynę bez wysyłania wiadomości. Zanim napiszesz do dostawcy, sprawdź, czy automatyczna walidacja uruchomiła już powiadomienie. [Następny krok i odrzucenie dokumentu](validation-rules/validation-next-step-and-reject.md)

## Trasy powiadomień

Wybierz, kto obsługuje każdy rodzaj problemu z fakturą. Wszystko, co nie jest wymienione, trafia do agenta domyślnego:

| Trasa | Prefiks kodu | Obsługiwane wyniki |
| ----- | ------------ | ------------------ |
| **Reguły biznesowe EN 16931** | `BR-CO-` | Identyfikacja sprzedawcy ([BR-CO-26](https://docs.peppol.eu/poacc/billing/3.0/rules/ubl-tc434/BR-CO-26/)) |
| **Niemieckie zasady biznesowe** | `BR-DE-` | Wyniki niemieckich reguł biznesowych XRechnung. |
| **IBAN / sprawdzanie rachunków bankowych** | `VAL-IBAN-` | Wyniki dotyczące danych płatności (suma kontrolna IBAN, długość, kraj). |
| **VAT** | `VAL-VAT-` | Obejmuje też ograniczenia dotyczące kategorii VAT. |
| **Wszystko inne** | `*` | Domyślne przypisanie dla wszystkiego, co nie pasuje powyżej. |

Dla każdej trasy wybierz obsługującego agenta z listy rozwijanej.

* **Cel:** lista rozwijana decyduje, jaką wiadomość dostawca otrzyma dla danego rodzaju problemu.
* **Kiedy zmieniać:** gdy dana grupa wyników wymaga bardziej szczegółowej wiadomości niż ogólna, na przykład prośby o poprawne konto bankowe dla wyników dotyczących IBAN.
* **Zapis:** zmiana jest zapisywana natychmiast po wybraniu agenta i pojawia się komunikat potwierdzający. Nie ma osobnego przycisku zapisu.
* **Wartość domyślna:** każda trasa używa domyślnego powiadomienia dostawcy. Wybranie opcji **Standardowy (domyślny agent)** usuwa trasę, więc wyniki wracają do agenta domyślnego.
* **Ryzyko:** jeśli trasa wskazuje niewłaściwego agenta, dostawcy otrzymują wiadomość niepasującą do problemu.

## Zaawansowane (niestandardowe reguły kodu)

Sekcja **Zaawansowane (niestandardowe reguły kodu)** jest domyślnie zwinięta. Użyj jej, gdy powyższe trasy są zbyt ogólne, na przykład aby skierować pojedynczą regułę do konkretnego agenta.

1. Rozwiń **Zaawansowane (niestandardowe reguły kodu)**.
2. Kliknij **Dodaj trasę niestandardową**.
3. W polu **Do jakich ustaleń ma to zastosowanie?** wybierz grupę reguł lub pojedynczą regułę. Tylko jeśli potrzebujesz prefiksu kodu, którego nie ma na liście, włącz **Wprowadź niestandardowy prefiks (ekspert)** i wpisz prefiks.
4. Wybierz **Agent**.
5. Pozostaw włączony przełącznik **Włączony**, aby trasa działała. Wyłącz go, aby zachować trasę bez jej używania.
6. Kliknij **Zapisz**.

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207-pl.png" alt="Okno Dodaj trasę z polami Do jakich ustaleń ma to zastosowanie?, przełącznikiem niestandardowego prefiksu, Agent i Włączony"><figcaption><p>Okno Dodaj trasę otwarte z sekcji Zaawansowane (niestandardowe reguły kodu).</p></figcaption></figure>

Niestandardowa trasa obowiązuje dla każdego wyniku, którego kod zaczyna się od wybranej wartości. Gdy pasuje kilka tras, wygrywa najdłuższy prefiks, więc trasa dla pojedynczej reguły ma pierwszeństwo przed trasą dla grupy. Końcowy znak `*` jest ignorowany, a sam prefiks `*` pasuje do każdego wyniku. Bez niestandardowych tras sekcja pokazuje komunikat „Brak niestandardowych tras.". Niestandardowe trasy można ponownie usunąć z listy.

{% hint style="warning" %}
Sprawdź przypisanie, zanim je zmienisz: jeśli trasa wskazuje niewłaściwego agenta, dostawcy otrzymują wiadomość niepasującą do problemu.
{% endhint %}

## Dostępni agenci

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-pl.png" alt="Rejestr dostępnych agentów"><figcaption><p>Rejestr agentów AI Workforce tylko do odczytu</p></figcaption></figure>

Sekcja **Dostępni agenci** to rejestr tylko do odczytu agentów AI Workforce dostarczonych z Twoim wdrożeniem. Każda karta pokazuje opis agenta, techniczną nazwę zadania oraz prefiksy kodów wyników, które agent obsługuje domyślnie:

| Agent | Przeznaczenie | Prefiksy domyślne |
| ----- | ------------- | ----------------- |
| **Domyślne powiadomienie dostawcy** | Ogólny e-mail powiadamiający dostawcę z kodem reguły, nazwą pola i krótkim uzasadnieniem; agent uniwersalny. | `*` |
| **Bot bankowy — korekty IBAN/BIC** | Szablon dla wyników dotyczących danych płatności; prosi dostawcę o poprawne konto bankowe, zanim faktura będzie mogła zostać zapłacona. | `VAL-IBAN-` |
| **Tax Bot — korekty VAT/identyfikatora podatkowego** | Wyjaśnia format numeru VAT właściwy dla danego kraju i prosi dostawcę o korektę. | `VAL-VAT-` |
| **Bot zgodności — KoSIT / B2G** | E-mail skoncentrowany na zgodności, dla odrzuceń według reguł Schematron KoSIT XRechnung i EN 16931; odwołuje się do konkretnej reguły. | `BR-DE-`, `BR-CO-` |
