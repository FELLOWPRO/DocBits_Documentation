# Routing powiadomień

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-pl.png" alt="Trasy powiadomień"><figcaption><p>Przypisywanie wyników walidacji do agentów</p></figcaption></figure>

Gdy przychodząca e-faktura nie przejdzie walidacji, DocBits może powiadomić dostawcę o problemie. **Routing powiadomień** pozwala zdecydować, który agent powiadomień (agent AI Workforce przygotowujący wiadomość) obsługuje który rodzaj wyniku, tak aby na przykład problemy z danymi bankowymi i problemy z numerem VAT otrzymywały odpowiednie wiadomości.

Otwórz go w **Ustawienia** → **Przetwarzanie dokumentów** → **Dokumenty elektroniczne** → **Routing powiadomień**. Działa tylko wtedy, gdy w [ustawieniach Dokumentów elektronicznych](README.md) włączono **Waliduj przychodzące e-faktury**.

Każdy blokujący wynik uruchamia dokładnie jednego agenta: tego, którego prefiks kodu wyniku pasuje najdokładniej (najdłuższy pasujący prefiks). Na przykład wynik, którego kod zaczyna się od niemieckiego prefiksu reguł biznesowych, jest obsługiwany przez trasę **Niemieckie reguły biznesowe**. Wynik, który nie pasuje do żadnej trasy, trafia do domyślnego agenta powiadomień dostawcy.

## Trasy powiadomień

Wybierz, kto obsługuje każdy rodzaj problemu z fakturą. Wszystko, co nie jest wymienione, trafia do agenta domyślnego:

| Trasa | Obsługiwane wyniki |
|-------|--------------------|
| **Kolumbijskie reguły biznesowe** | Wyniki reguł biznesowych specyficznych dla Kolumbii. |
| **Niemieckie reguły biznesowe** | Wyniki reguł biznesowych specyficznych dla Niemiec. |
| **Kontrole IBAN / konta bankowego** | Wyniki dotyczące danych płatności (suma kontrolna IBAN, długość, kraj). |
| **Kontrole numeru VAT** | Wyniki dotyczące formatu numeru VAT. |
| **Wszystko inne** | Domyślny element zastępczy dla wszystkiego, co nie pasuje powyżej. |

Dla każdej trasy wybierz obsługującego agenta z listy rozwijanej. **Zaawansowane (własne reguły kodu)** umożliwia routing według dokładnego kodu wyniku, gdy potrzebujesz dokładniejszej kontroli niż zapewniają powyższe trasy.

{% hint style="warning" %}
Sprawdź przypisanie, zanim je zmienisz: jeśli trasa wskazuje niewłaściwego agenta, dostawcy otrzymują wiadomość niepasującą do problemu.
{% endhint %}

## Dostępni agenci

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-pl.png" alt="Rejestr dostępnych agentów"><figcaption><p>Rejestr agentów AI Workforce tylko do odczytu</p></figcaption></figure>

Sekcja **Dostępni agenci** to rejestr tylko do odczytu agentów AI Workforce dostarczonych z Twoim wdrożeniem, na przykład:

| Agent | Przeznaczenie |
|-------|---------------|
| **Domyślne powiadomienie dostawcy** | Ogólny e-mail powiadomienia dostawcy; agent uniwersalny, gdy żaden bardziej szczegółowy agent nie pasuje. |
| **Banking Bot** | Wyspecjalizowany szablon dla wyników danych płatności (korekty IBAN/BIC). |
| **Tax Bot** | Powiadomienie dostawcy specyficzne dla numeru VAT. |
| **Compliance Bot** | Agent powiadomień dla wyników dotyczących zgodności. |

Każdy agent pokazuje także prefiksy kodów wyników, które obsługuje domyślnie.
