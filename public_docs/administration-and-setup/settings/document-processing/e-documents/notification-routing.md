# Routing powiadomień

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-pl.png" alt="Trasy powiadomień"><figcaption><p>Przypisywanie wyników walidacji do agentów</p></figcaption></figure>

Gdy przychodząca e-faktura nie przejdzie walidacji, DocBits może powiadomić dostawcę o problemie. **Routing powiadomień** pozwala zdecydować, który agent powiadomień (agent AI Workforce przygotowujący wiadomość) obsługuje który rodzaj wyniku, tak aby na przykład problemy z danymi bankowymi i problemy z numerem VAT otrzymywały odpowiednio dopasowane wiadomości.

Otwórz go w **Ustawienia** → **Przetwarzanie dokumentów** → **Dokumenty elektroniczne** → **Akcje** (tytuł strony to **Routing powiadomień**). Działa tylko wtedy, gdy w [ustawieniach Dokumentów elektronicznych](README.md) włączone są **Waliduj przychodzące e-faktury** oraz **Powiadom dostawcę o odrzuceniu**.

Każdy blokujący wynik (poziom ważności błąd lub błąd krytyczny) uruchamia dokładnie jednego agenta: tego, którego prefiks kodu wyniku pasuje najdokładniej (najdłuższy pasujący prefiks). Na przykład wynik o kodzie `BR-DE-15` obsługuje trasa dla **niemieckich zasad biznesowych** (prefiks `BR-DE-`). Wynik, który nie pasuje do żadnej trasy, trafia do domyślnego agenta powiadomień dostawcy, dzięki czemu organizacje, które nic nie konfigurują, nadal wysyłają standardową wiadomość e-mail do dostawcy.

## Trasy powiadomień

Wybierz, kto obsługuje każdy rodzaj problemu z fakturą. Wszystko, co nie jest wymienione, trafia do agenta domyślnego:

| Trasa | Prefiks kodu | Obsługiwane wyniki |
| ----- | ------------ | ------------------ |
| **Kolumbijskie zasady biznesowe** | `BR-CO-` | Wyniki reguł biznesowych z prefiksem `BR-CO-`. |
| **Niemieckie zasady biznesowe** | `BR-DE-` | Wyniki niemieckich reguł biznesowych XRechnung. |
| **Kontrole IBAN / konta bankowego** | `VAL-IBAN-` | Wyniki dotyczące danych płatności (suma kontrolna IBAN, długość, kraj). |
| **Weryfikacja numeru VAT** | `VAL-VAT-` | Wyniki dotyczące formatu numeru VAT / identyfikatora podatkowego. |
| **Wszystko inne** | `*` | Domyślne przypisanie dla wszystkiego, co nie pasuje powyżej. |

Dla każdej trasy wybierz obsługującego agenta z listy rozwijanej.

* **Cel:** lista rozwijana decyduje, jaką wiadomość dostawca otrzyma dla danego rodzaju problemu.
* **Kiedy zmieniać:** gdy dana grupa wyników wymaga bardziej szczegółowej wiadomości niż ogólna, na przykład prośby o poprawne konto bankowe dla wyników dotyczących IBAN.
* **Zapis:** zmiana jest zapisywana natychmiast po wybraniu agenta i pojawia się komunikat potwierdzający. Nie ma osobnego przycisku zapisu.
* **Wartość domyślna:** każda trasa używa domyślnego powiadomienia dostawcy. Wybranie opcji **Standard (default agent)** usuwa trasę, więc wyniki wracają do agenta domyślnego.
* **Ryzyko:** jeśli trasa wskazuje niewłaściwego agenta, dostawcy otrzymują wiadomość niepasującą do problemu.

## Zaawansowane (niestandardowe reguły kodu)

Sekcja **Zaawansowane (niestandardowe reguły kodu)** jest domyślnie zwinięta. Użyj jej, gdy powyższe trasy są zbyt ogólne, na przykład aby skierować pojedynczą regułę do konkretnego agenta.

1. Rozwiń **Zaawansowane (niestandardowe reguły kodu)**.
2. Kliknij **Add custom route**.
3. W polu **What does this route apply to?** wybierz grupę reguł lub pojedynczą regułę. Tylko jeśli potrzebujesz prefiksu kodu, którego nie ma na liście, włącz **Enter custom prefix (expert)** i wpisz prefiks.
4. Wybierz **Agent**.
5. Pozostaw włączony przełącznik **Active**, aby trasa działała. Wyłącz go, aby zachować trasę bez jej używania.
6. Kliknij **Save**.

Niestandardowa trasa obowiązuje dla każdego wyniku, którego kod zaczyna się od wybranej wartości. Gdy pasuje kilka tras, wygrywa najdłuższy prefiks, więc trasa dla pojedynczej reguły ma pierwszeństwo przed trasą dla grupy. Końcowy znak `*` jest ignorowany, a sam prefiks `*` pasuje do każdego wyniku. Bez niestandardowych tras sekcja pokazuje komunikat „No custom routes.". Niestandardowe trasy można ponownie usunąć z listy.

{% hint style="warning" %}
Sprawdź przypisanie, zanim je zmienisz: jeśli trasa wskazuje niewłaściwego agenta, dostawcy otrzymują wiadomość niepasującą do problemu.
{% endhint %}

## Dostępni agenci

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-pl.png" alt="Rejestr dostępnych agentów"><figcaption><p>Rejestr agentów AI Workforce tylko do odczytu</p></figcaption></figure>

Sekcja **Dostępni agenci** to rejestr tylko do odczytu agentów AI Workforce dostarczonych z Twoim wdrożeniem. Każda karta pokazuje opis agenta, techniczną nazwę zadania oraz prefiksy kodów wyników, które agent obsługuje domyślnie:

| Agent | Przeznaczenie | Prefiksy domyślne |
| ----- | ------------- | ----------------- |
| **Domyślne powiadomienie dostawcy** | Ogólny e-mail powiadamiający dostawcę z kodem reguły, nazwą pola i krótkim uzasadnieniem; agent uniwersalny. | `*` |
| **Banking Bot - IBAN/BIC corrections** | Szablon dla wyników dotyczących danych płatności; prosi dostawcę o poprawne konto bankowe, zanim faktura będzie mogła zostać zapłacona. | `VAL-IBAN-` |
| **Tax Bot - VAT/tax-ID corrections** | Wyjaśnia format numeru VAT właściwy dla danego kraju i prosi dostawcę o korektę. | `VAL-VAT-` |
| **Compliance Bot - KoSIT / B2G** | E-mail skoncentrowany na zgodności, dla odrzuceń według reguł Schematron KoSIT XRechnung i EN 16931; odwołuje się do konkretnej reguły. | `BR-DE-`, `BR-CO-` |
