# Knowledge Assistant

Knowledge Assistant odpowiada na pytania na podstawie **Twoich własnych dokumentów**, bezpośrednio w kliencie DocBits. Każda odpowiedź wskazuje dokument źródłowy, a jedno kliknięcie otwiera go obok odpowiedzi w miejscu, w którym znaleziono informację. Nie musisz ufać odpowiedzi bez sprawdzenia: otwórz źródło i zweryfikuj ją.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demonstracja z wymyślonymi danymi · Angielski · 1:23 min · Full HD_

[Angielski film z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Pobierz angielski film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pl.mp4" %}

_Company Brain: od wspólnej wiedzy do automatyzacji przez agentów · Polski · 2:24 min_

[Pobierz film Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pl.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-pl.png" alt="Polska odpowiedź na czacie ze źródłem otwartym po prawej stronie i informacją Znaleziono na stronie 1"><figcaption><p>Odpowiedź ze źródłem: dokument otwiera się obok czatu.</p></figcaption></figure>

{% hint style="info" %}
Wszystkie przykłady w tej sekcji wykorzystują **wymyślone dane demonstracyjne**: fikcyjne firmy, numery dokumentów, kwoty i wartości. Pokazują jedynie sposób działania asystenta. Nie są to dane klientów ani obietnica rezultatów z Twoimi dokumentami.
{% endhint %}

## Co możesz zrobić

* **Zadawać pytania pełnymi zdaniami.** Na przykład: „Jakie warunki płatności i okres wypowiedzenia obowiązują w umowie dostawy LV-2607-9239?” Otrzymasz wartość oraz dokument, z którego ją odczytano.
* **Pracować z obowiązującą wersją.** Jeśli dokument istnieje w dwóch wersjach, asystent podaje wartość z nowszej i wskazuje, którą wersję zastępuje. Jeśli dwa dokumenty są sprzeczne, przedstawia obie wartości ze źródłami zamiast wybierać jedną.
* **Otrzymać informację „nie ma w dokumentach” zamiast wymyślonej liczby.** Jeśli informacji nie ma w przesłanych dokumentach, asystent to komunikuje. To przydatna odpowiedź: brakuje dokumentu.
* **Odczytywać skany i zdjęcia dokumentów.** Zeskanowane pliki PDF są odczytywane przez rozpoznawanie tekstu, dzięki czemu można je przeszukiwać i analizować.
* **Zadawać pytania w swoim języku.** W naszych testach odpowiedź była zgodna z językiem pytania (testowano niemiecki, angielski i francuski), nawet gdy dokument był napisany w innym języku.
* **Rozpocząć od szablonu branżowego.** Administrator włącza szablon dla ośmiu branż i otrzymuje gotowe bazy wiedzy oraz asystentów. Zobacz [Szablony branżowe](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates).

## Jak to działa w czterech krokach

1. **Administrator włącza Knowledge Assistant** dla Twojej organizacji oraz, jeśli jest to potrzebne, szablon branżowy. Zobacz [Zadania i gdzie je znaleźć](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them#switch-on-the-knowledge-assistant-administrator).
2. **Przesyłasz dokumenty** do bazy wiedzy (PDF, zeskanowane PDF, Word, Excel, Markdown, tekst, zdjęcia).
3. **Zadajesz pytanie na czacie** i wybierasz agenta. Zobacz [Wybór odpowiedniego agenta](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent).
4. **Otwierasz źródło** pod odpowiedzią i potwierdzasz wartość w dokumencie.

## Czym nie jest

Knowledge Assistant to **narzędzie badawcze ze źródłami**. Nie zastępuje sprawdzenia oryginału i nie podejmuje decyzji za Ciebie.

* Nie udziela **porad prawnych** i nie podejmuje decyzji dotyczących zatwierdzeń, płatności ani zgodności.
* Nie jest **archiwum**. Twoje archiwum lub system zarządzania dokumentami pozostaje miejscem przechowywania oryginałów.
* Nie **zastępuje raportów i pulpitów DocBits**. Sumy, listy i filtry obejmujące wiele dokumentów („wszystkie otwarte faktury powyżej 10 000 EUR”) pochodzą z pulpitu DocBits i wyodrębnionych pól.
* Nie jest **systemem zwalidowanym**. W obszarach regulowanych, na przykład w naukach przyrodniczych, używaj go wyłącznie jako narzędzia wyszukiwania.

Przeczytaj [Co potrafi, a czego nie](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do), zanim wykorzystasz go przy ważnych decyzjach.

## W tej sekcji

| Strona | Do czego służy |
| --- | --- |
| [Zadania i gdzie je znaleźć](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them) | Znalezienie odpowiednich kliknięć dla każdego zadania: konfiguracja, przesyłanie, pytania, sprawdzanie źródeł i zarządzanie bazami wiedzy |
| [Wybór odpowiedniego agenta](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent) | Poznanie wbudowanych agentów i wybór właściwego do swojego pytania |
| [Sprawdzanie typów połączeń](review-connection-types.md) | Zatwierdzanie, zmienianie lub odrzucanie typów połączeń, które asystent proponuje dla grafu wiedzy, i cofanie każdej decyzji |
| [Wybór, skąd pochodzi połączenie](set-connection-source.md) | Zezwalanie na typ połączenia lub rodzaj elementu tylko z określonych źródeł, na przykład zamówienia wyłącznie z tabeli |
| [Wyjaśnienie różnic jednostek miary na czacie](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile) | Zapytanie, dlaczego ilość, jednostka lub cena na fakturze różni się od zamówienia, przyjęcia i konosamentu, oraz odczytanie odpowiedzi |
| [Wyjaśnienie czasu przetwarzania faktur na czacie](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times) | Zapytanie, dlaczego faktura została opłacona z opóźnieniem, oraz odczytanie odpowiedzi z liczbą dni dla każdego etapu |
| [Konfiguracja czasu przetwarzania faktur](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times-setup) | Administratorzy: włączenie funkcji dla organizacji i jej sprawdzenie |
| [Konfiguracja uzgadniania jednostek miary](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile-setup) | Administratorzy: włączenie funkcji dla organizacji oraz sprawdzenie danych podstawowych i tolerancji |
| [Rozwiązywanie problemów](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/troubleshooting) | Wyszukanie objawu i działania, które pomaga go rozwiązać |
| [Co potrafi, a czego nie](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) | Zrozumienie ograniczeń i zakresu testów |
| [Modele, ograniczenia i słownik pojęć](models-limits-glossary.md) | Sprawdzenie, jakich rodzajów modeli używa asystent, gdzie przechowywany jest graf wiedzy, jakie ma ograniczenia i jakie pojęcia występują w tej sekcji |
| [Korzystanie z wyszukiwania internetowego w asystencie](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-use) | Użytkownicy: zadawanie pytań wymagających informacji publicznych, czytanie źródeł i poznanie ograniczeń |
| [Włączanie i kontrolowanie wyszukiwania internetowego](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-admin) | Administratorzy: włączenie opcjonalnego wyszukiwania internetowego, ustawienie potwierdzania oraz zrozumienie ochrony danych i ograniczeń |
| [Szablony branżowe](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates) | Sprawdzenie, co oferuje szablon dla Twojej branży, wraz z przykładowymi pytaniami |

{% hint style="warning" %}
Dokumenty demonstracyjne użyte w naszych testach są krótkie i czytelne. Dopiero pilotaż z własnymi dokumentami pokaże, jak asystent poradzi sobie na przykład z długimi umowami, pismem odręcznym lub kopiami o słabej jakości.
{% endhint %}
