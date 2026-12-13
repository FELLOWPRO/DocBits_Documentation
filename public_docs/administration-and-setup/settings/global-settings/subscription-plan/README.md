# Plan subskrypcji

<figure><img src="../../../../.gitbook/assets/subscriptions_overview.png" alt="Plan subskrypcji"><figcaption><p>Strona Plan subskrypcji</p></figcaption></figure>

Strona **Subscription Plan** zapewnia administratorom pełny przegląd subskrypcji DocBits w jednym miejscu: sam plan, subskrypcje aplikacji i funkcji włączone dla Twojej organizacji oraz zużycie tokenów. Otwórz ją w **Settings → Organization & Access → Subscription Plan**.

> **Dostęp:** Strona jest dostępna tylko dla administratorów.

Strona ma cztery zwijane sekcje. **Feature Subscriptions** i **Usage analytics** są rozwinięte po wejściu; **Subscription Plan** i **Subscription Usage** są początkowo zwinięte. Dwie sekcje pokazują zużycie: **Usage analytics** porównuje Twoje zużycie z wliczonym limitem i ostrzega, zanim się wyczerpie, a **Subscription Usage** szczegółowo wymienia zużycie w poszczególnych okresach.

## Subscription Plan

Ta sekcja jest początkowo zwinięta. Pokazuje jedną kartę na każdą subskrypcję podstawową. Nagłówek karty to nazwa planu subskrypcji (na przykład **DocBits**) wraz z liczbą pozostałych dni oraz datą rozpoczęcia i zakończenia. Bez subskrypcji karta pokazuje **No Subscription**. Poniżej znajdują się trzy karty z bieżącymi liczbami dla Twojej organizacji, każda z wierszem **Count**:

| Karta | Opis |
| ----- | ---- |
| **Users** | Liczba użytkowników w Twojej organizacji. |
| **Sub Organization** | Liczba suborganizacji. |
| **Suppliers** | Liczba dostawców (organizacji dostawców udostępnionych Tobie). |

## Feature Subscriptions

<figure><img src="../../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Feature Subscriptions"><figcaption></figcaption></figure>

Ta sekcja jest domyślnie rozwinięta. Wymienia stały zestaw 11 aplikacji i funkcji DocBits i pokazuje, czy każda z nich jest subskrybowana dla Twojej organizacji: AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector i DocScan.

| Kolumna | Opis |
| ------- | ---- |
| **App** | Aplikacja lub funkcja DocBits. |
| **Subscription** | Subskrybowany plan dla tej aplikacji albo **Not subscribed**. |
| **Status** | Zobacz tabelę statusów poniżej. |
| **Start Date / End Date** | Okres subskrypcji (dwie kolumny). |
| **Days Left** | Dni pozostałe do daty zakończenia. |
| **Actions** | Menu wiersza (trzy kropki). Pozycje zależą od statusu aplikacji, zobacz poniżej. |

| Status | Znaczenie |
| ------ | --------- |
| **Active** | Subskrypcja trwa i odnawia się automatycznie. |
| **Cancelling** | Subskrypcja jest nadal aktywna, ale automatyczne odnawianie jest wyłączone, więc kończy się w dniu zakończenia. |
| **Expired** | Subskrypcja nie jest już aktywna. |
| **None** | Aplikacja nigdy nie była subskrybowana. |

### Akcje dla każdej aplikacji

| Akcja | Wyświetlana, gdy | Co robi |
|---|---|---|
| **Subscribe** | Status to **None** lub **Expired** | Otwiera okno **Choose your plan**. |
| **Manage** | Status to **Active** | Otwiera to samo okno, aby zmienić plan tej aplikacji. |
| **Resume subscription** | Status to **Cancelling** | Natychmiast reaktywuje subskrypcję, tak aby trwała dalej zamiast się kończyć. |
| **Change contract start** | Aplikacja ma subskrypcję, i tylko dla globalnych administratorów DocBits | Zmienia datę, od której pozostałe tokeny są liczone dla roku umowy. |

Okno **Choose your plan** pokazuje jedną kartę na każdy dostępny plan wraz z jego nazwą i okresem w dniach. Plakietka oznacza plan, który jest obecnie **Active**, oraz plan **Recommended**. Użyj **Cancel**, aby wyjść bez zmian.

> **Ostrzeżenie:** **Confirm** w tym oknie tworzy lub zmienia rzeczywistą subskrypcję Twojej organizacji. Nie używaj go do zapoznawania się ze stroną.

<figure><img src="../../../../.gitbook/assets/subscriptions-actions-menu-20261207-pl.png" alt="Subskrypcje funkcji z otwartym menu Akcje aplikacji"><figcaption><p>Menu Akcje aplikacji. Nie używaj przycisku Confirm w oknie planu tylko po to, by zapoznać się ze stroną.</p></figcaption></figure>

Anulowana subskrypcja pozostaje aktywna do daty zakończenia. Sprawdź datę zakończenia, zanim anulujesz aplikację, od której zależą Twoje procesy.

## Usage analytics

<figure><img src="../../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Usage analytics"><figcaption><p>Karta Usage analytics</p></figcaption></figure>

Ta sekcja jest domyślnie rozwinięta. Pokazuje, jaką część wliczonego limitu tokenów Twoje subskrybowane aplikacje zużyły w bieżącym okresie rozliczeniowym. Wiersz nagłówka podaje ten okres, na przykład `Current billing period: Jan 1, 2026 – Dec 31, 2026`. Okres to Twój rok umowy: biegnie od jednej rocznicy rozpoczęcia subskrypcji do następnej, więc jest rokiem kalendarzowym tylko wtedy, gdy umowa zaczyna się 1 stycznia. Uwzględniane są tylko własne subskrypcje Twojej organizacji, które nie wygasły.

Każda aplikacja z limitem tokenów ma jeden wiersz:

| Element | Opis |
| ------- | ---- |
| **App** i plan | Aplikacja i subskrypcja, do której należy limit (np. AI Workforce, DocNet). |
| Pasek postępu | Udział już zużytych wliczonych tokenów. |
| Tekst zużycia | Zużyte tokeny z wliczonej ilości wraz z procentem, np. `5,040,000 of 12,000,000 tokens used (42%)`. |
| Status | **Within limit**, **Approaching limit** od 80% wliczonej ilości lub **Over limit** od 100%. |

Gdy wiersz przekracza limit, dodaje linię **Over the included amount by N tokens**. Jeśli zużycie nie zostało jeszcze obliczone dla subskrypcji, wiersz pokazuje **Usage is not available yet for this subscription**, a jeśli ładowanie się nie powiedzie, karta pokazuje **Usage data could not be loaded. Please try again later.** Przypis karty podaje progi: ostrzeżenie od 80% wliczonej ilości, przekroczenie od 100%.

Strona raportuje tylko status. Ta dokumentacja nie wypowiada się na temat tego, co dzieje się z przetwarzaniem po przekroczeniu limitu; zapytaj swój kontakt w DocBits, jeśli umowa określa konsekwencje.

### Zużycie w ostatnich sześciu miesiącach

Wykres pod wierszami pokazuje miesięczne zużycie tokenów jednej aplikacji dla bieżącego miesiąca i pięciu poprzednich. Wybierz aplikację na liście **App** nad wykresem.

Jeśli żadna subskrypcja nie ma limitu tokenów, karta pokazuje **No active subscription with a token allowance**, a wykres **No usage recorded in the last six months**.

## Subscription Usage

Sekcja **Subscription Usage** (podtytuł: Monitor your token and workflow usage) jest początkowo zwinięta. Otwórz ją, aby zobaczyć, ile Twoja organizacja zużyła w danym okresie.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-20261207-pl.png" alt="Otwarta sekcja Wykorzystanie subskrypcji z tabelą zużycia według typu, okresu i tokenów"><figcaption><p>Otwarta sekcja Wykorzystanie subskrypcji.</p></figcaption></figure>

| Kolumna | Opis |
| --- | --- |
| **Type** | Kategoria zużycia. **Document** jest zawsze wymieniony. **Workflow**, **Advanced Workflow** i **DocNet** są wymienione tylko wtedy, gdy odpowiednia funkcja jest włączona dla Twojej organizacji. |
| **From / To** | Okres, którego dotyczy raportowane zużycie. |
| **Tokens Used** | Tokeny zużyte w okresie. |
| **Remaining tokens** | Pozostały kredyt Twojej aktywnej subskrypcji. Ta wartość nie zależy od wybranego okresu i może być ujemna, gdy zużyto więcej tokenów, niż było wliczonych. |

Domyślnie tabela obejmuje bieżący miesiąc kalendarzowy. Użyj **Select**, aby otworzyć kalendarz i wybrać inny zakres, a następnie potwierdź przyciskiem **OK** (lub wyjdź przyciskiem **Close**). Wybranie jednego dnia raportuje tylko ten dzień. Aby posortować, kliknij małą strzałkę w górę lub w dół obok etykiety **Type**, **From**, **To** lub **Remaining tokens**; kliknięcie samej etykiety nie sortuje.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-calendar-20261207-pl.png" alt="Tabela Wykorzystanie subskrypcji z otwartym kalendarzem wyboru okresu"><figcaption><p>Kalendarz wyboru innego okresu.</p></figcaption></figure>

**Powiązane instrukcje** · [Ustawienia globalne](../README.md)
