# Zatwierdzenia i poziomy dostępu

Asystent DocBits potrafi więcej niż odpowiadać. Może utworzyć agenta, skonfigurować automatyzację albo wypełnić formularz. Zanim cokolwiek zmieni, pyta Cię o zgodę, chyba że wybierzesz inaczej. Ta strona wyjaśnia trzy poziomy dostępu oraz sposób zatwierdzania i odrzucania zmian.

Asystent działa jako Ty. Widzi i zmienia dokładnie to, na co pozwala Twoja rola w przestrzeni roboczej. Poziom dostępu tylko zawęża ten zakres i nigdy go nie poszerza.

## Trzy poziomy dostępu

| Poziom | Co robi asystent |
| --- | --- |
| **Tylko do odczytu** | Przegląda, niczego nie zmienia. |
| **Zapytaj najpierw** | Pyta Cię przed każdą zmianą lub usunięciem. |
| **Automatyczny** | Wprowadza odwracalne zmiany bezpośrednio. Przed usunięciem nadal pyta. |

## Wybór poziomu

1. Otwórz **Company Brain** → **Ustawienia** i pozostań na **My settings**.
2. Otwórz kartę **Assistant**.
3. W sekcji **Twoje preferencje** wybierz **Poziom dostępu**.

Poziom możesz też przełączyć pod polem wprowadzania asystenta.

<figure><img src="../../.gitbook/assets/cb-access-level-pl.png" alt="Company Brain Ustawienia, karta Assistant, My settings: informacja, że asystent może zrobić tylko to, co Ty możesz, oraz poziom dostępu z wyborem Tylko do odczytu, Zapytaj najpierw i Automatyczny"><figcaption><p>Poziom dostępu w Ustawieniach, Assistant. W tym przykładzie administrator przestrzeni roboczej ograniczył go do „Zapytaj najpierw”, więc Automatyczny jest niedostępny.</p></figcaption></figure>

Na tej samej stronie wybierasz, skąd otwiera się asystent (**Punkt wejścia**: **Krawędź strony** lub **Tylko paleta poleceń**), oraz jego **Układ** (**Zadokowany** lub **Ruchomy**). Paleta poleceń otwiera asystenta w każdej chwili.

### Górna granica ustawiona przez administratora

Administrator przestrzeni roboczej ustala **Najwyższy poziom dostępu**, który członkowie mogą wybrać, w sekcji **Przestrzeń robocza** na tej samej stronie. Jeśli administrator ograniczył go do „Zapytaj najpierw”, **Automatyczny** jest niedostępny, o czym informuje strona. Przy granicy **Tylko do odczytu** asystent niczego nie zmienia w przestrzeni roboczej. Administratorzy mogą też nadać asystentowi nazwę widoczną dla każdego członka (**Imię asystenta**).

## Zatwierdzanie lub odrzucanie zmiany

Na poziomie **Zapytaj najpierw** zmiana zostaje wstrzymana, a czat pokazuje kartę zatwierdzenia z nagłówkiem **Approval** lub **Needs your review**. Karta podaje, co asystent chce zrobić, oraz jego argumenty.

* **Approve & run** wykonuje zmianę.
* **Reject** ją odrzuca.
* **Allow this for the rest of the conversation** zatwierdza ten sam rodzaj zmiany w bieżącej rozmowie.

Kilka otwartych próśb pojawia się kolejno na pasku z przyciskami **Previous** i **Next**. Prośba bez odpowiedzi czeka w tle. Możesz odpowiedzieć później.

## Zatwierdzenia w automatyzacjach

Automatyzacja działa bez Ciebie, więc nie może zadawać pytań. Na poziomie **Zapytaj najpierw** każda zmiana wstrzymuje uruchomienie i wysyła Ci powiadomienie („Automation needs approval”). Na poziomie **Automatyczny** zmiany odwracalne wykonują się bezpośrednio, a usunięcia i podobne działania nadal wstrzymują uruchomienie. Na poziomie **Tylko do odczytu** automatyzacja tylko czyta.

* Pole **Approval wait** ogranicza, jak długo uruchomienie czeka. Uruchomienie, które czeka dłużej, kończy się błędem.
* **Standing approvals** to lista wywołań, na które zezwolono dla późniejszych uruchomień. Każde obejmuje konkretne zasoby. Wygasają, gdy zmieni się konfiguracja agenta automatyzacji, Twoja rola lub granica dostępu, gdy upłynie ich termin albo gdy przez długi czas nie są używane. Narzędzia, które zawsze wymagają zatwierdzenia, nigdy się tam nie pojawiają.

Zobacz [Automatyzacje](automations.md).

## Czego zatwierdzenia nie obejmują

Zatwierdzenie kontroluje zmiany, które wprowadza asystent. Nie sprawdza, czy odpowiedź jest poprawna. Przed działaniem otwórz źródło każdej odpowiedzi. Zobacz [Czat ze źródłami](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->
