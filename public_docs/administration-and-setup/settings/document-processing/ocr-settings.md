# Ustawienia OCR

## Przegląd

OCR (optyczne rozpoznawanie znaków) zamienia zeskanowane strony na tekst. Te ustawienia określają, jak ściśle DocBits sprawdza jakość skanu, czy odczytuje tekst już osadzony w pliku PDF, której wersji OCR używa oraz jak wyodrębniane są pola nagłówka i tabele. Dotyczą całej organizacji i są używane przez administratorów, gdy dokumenty są słabo odczytywane lub wyniki ekstrakcji zmieniają się po aktualizacji OCR. Zmiany wpływają na dokumenty przetwarzane później.

## Które ustawienie na jaki problem?

| Problem, który widzisz | Ustawienie do sprawdzenia | Co zmienia | Ryzyko lub skutek uboczny |
| --- | --- | --- | --- |
| Słabe skany są przetwarzane i dają błędne wartości | Próg **Jakość OCR** i sposób postępowania przy niskiej jakości | Dokumenty poniżej progu są mimo to przetwarzane, czekają na Twoje potwierdzenie albo kończą się błędem | Wysoki próg z opcją **Zatrzymanie z błędem** całkowicie zatrzymuje dotknięte dokumenty; nie są dalej przetwarzane |
| Przekrzywione skany są źle odczytywane | **Użyj DESKEW, jeśli jest dostępny** | Prostuje zeskanowane strony przed odczytem | Zmienia sposób odczytu skanów, więc wyniki ponownie zeskanowanych lub przetworzonych dokumentów mogą się nieznacznie różnić |
| Cyfrowe pliki PDF są wolne lub odczytywane inaczej, niż oczekujesz | **Użyj E-Textu, jeśli jest dostępny** | Strony z osadzonym tekstem używają tego tekstu; pozostałe strony są odczytywane przez OCR | Wyłączenie kieruje każdą stronę przez OCR, co jest wolniejsze i może zmienić wartości |
| Kolumny tabel lub kwoty są błędne | **Jeśli są dostępne, użyj danych AI w tabelach** | Komórki tabel dokumentów odczytanych przez OCR są wypełniane tekstem rozpoznanym przez AI | Zawartość tabel może się zmienić w dokumentach odczytanych przez OCR; nie dotyczy dokumentów odczytanych z osadzonego tekstu |
| Pola nagłówka brakują lub są błędne | **Użyj ekstrakcji reguł** i **Użyj ekstrakcji AI** | Które metody znajdują pola nagłówka, w kolejności: najpierw reguły, potem AI | Wyłączenie jednej z nich usuwa tę metodę z ekstrakcji nagłówka |
| Istniejące reguły ekstrakcji przestały pasować po aktualizacji OCR albo konfigurujesz nową organizację | **Wersja AI OCR** (**Nexus** lub **Nexus Classic**) | Sposób dzielenia tekstu takiego jak `D-64372` na elementy; zobacz objaśnienie w [Ogólne ustawienia OCR](#ogólne-ustawienia-ocr) | Zmiana wersji może zmienić wartości dokumentów przetwarzanych później |

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR & E-Text Explained: Settings, Quality & Header Extraction
{% endembed %}

## Otwieranie ustawień OCR

Aby uzyskać dostęp do ustawień OCR:

*   Przejdź do: **Ustawienia** → **Przetwarzanie dokumentów** → **Ustawienia OCR**

<figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207-pl.png" alt="Pasek boczny ustawień z rozwiniętą grupą Przetwarzanie dokumentów i wyróżnionymi Ustawieniami OCR"><figcaption><p>Ustawienia OCR w grupie Przetwarzanie dokumentów na pasku bocznym ustawień.</p></figcaption></figure>

Zrzuty ekranu pokazują przykład bieżącej konfiguracji. Próg 75% i widoczne stany przełączników nie oznaczają ustawień domyślnych.

## Jakość OCR

W tej sekcji możesz ustawić minimalną jakość dokumentu wymaganą do przetwarzania OCR, dostosowując suwak jakości. Przesuń suwak w lewo lub w prawo, aby odpowiednio zmniejszyć lub zwiększyć próg jakości.

Jeżeli dokument nie spełnia określonego poziomu jakości, DocBits udostępnia trzy sposoby postępowania. Poniżej opisano ich znaczenie:

* **Przetwarzanie mimo niskiej jakości**\
  Dokument zostanie rozpatrzony bez względu na jego jakość. Słabe skany mogą wtedy dawać błędne wartości.
* **Uruchom ponownie po potwierdzeniu**\
  **DocBits** zatrzyma się i poprosi o potwierdzenie, czy kontynuować przetwarzanie.
* **Zatrzymanie z błędem**\
  Przetwarzanie dokumentu zostanie całkowicie zatrzymane (używaj ostrożnie: dotknięte dokumenty nie są dalej przetwarzane) i wyświetlony zostanie komunikat o błędzie wskazujący, że dokument nie osiągnął wymaganego progu jakości.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-pl.png" alt="Jakość OCR: próg jakości i sposób postępowania z dokumentami poniżej tego progu."><figcaption><p>Jakość OCR: próg jakości i sposób postępowania z dokumentami poniżej tego progu.</p></figcaption></figure>

## Ogólne ustawienia OCR

<figure><img src="../../../.gitbook/assets/ocr-general-20261207-pl.png" alt="Ogólne ustawienia OCR z przełącznikami Użyj E-Textu i Użyj DESKEW oraz listą Wersja AI OCR"><figcaption><p>Ogólne ustawienia OCR: E-Text, DESKEW i wersja AI OCR.</p></figcaption></figure>

* **Użyj E-Textu, jeśli jest dostępny**\
  E-tekst to tekst już osadzony w cyfrowo utworzonych („born-digital”) plikach PDF. Po włączeniu **DocBits** sprawdza każdą stronę: strony z osadzonym tekstem używają tego tekstu zamiast OCR, a strony zeskanowane lub obrazowe nadal są odczytywane przez OCR. Zwykle jest to szybsze, ponieważ cyfrowego tekstu nie trzeba rozpoznawać. Jeśli osadzony tekst pliku PDF jest bezużyteczny (na przykład zniekształcone znaki), DocBits odczytuje dokument przez OCR. To ustawienie jest domyślnie włączone. Wyłączenie kieruje każdą stronę przez OCR.
* **Użyj DESKEW, jeśli jest dostępny**\
  Ta opcja automatycznie koryguje wyrównanie zeskanowanych dokumentów. Prostowanie przekrzywionych obrazów może poprawić dokładność OCR. Dotyczy tylko zeskanowanych stron i może nieznacznie zmienić sposób ich odczytu.
*   **Wersja AI OCR**\
    Określa, którą wersję rozpoznawania tekstu opartego na AI w DocBits wykorzystuje się do odczytu Twoich dokumentów. Oprócz wersji numerowanych (**1\_2**, **2\_0**, **2\_1**) możesz wybrać **Nexus** lub **Nexus Classic**.

    * **Nexus** to nowa wersja OCR. Odczytuje tekst tak, jak jest wydrukowany. Numer dokumentu, taki jak `D-64372`, jest rozpoznawany jako jeden element.
    * **Nexus Classic** odczytuje te same dokumenty, ale znaki interpunkcyjne, takie jak myślniki, traktuje jako osobne elementy, więc `D-64372` staje się `D - 64372`.

    **Którą wybrać?** Dla nowych konfiguracji używaj **Nexus**. Jeśli masz już reguły ekstrakcji utworzone w starszej wersji OCR, wybierz **Nexus Classic**. Dotychczasowe reguły będą wtedy działać dokładnie tak jak wcześniej i nie musisz ich tworzyć od nowa.

    Wersję możesz też zmienić, jeśli wyniki nie spełniają oczekiwań lub gdy badasz jakość OCR. Najedź kursorem na ikonę pomocy obok **Wersja AI OCR**, aby zobaczyć krótkie wyjaśnienie w aplikacji. Zmiana wersji dotyczy dokumentów przetwarzanych później i może zmienić wartości znajdowane przez reguły ekstrakcji.

<figure><img src="../../../.gitbook/assets/ocr-version-nexus-pl.png" alt="Ogólne ustawienia OCR z otwartą listą wersji AI OCR: 1_2, 2_0, 2_1, Nexus i Nexus Classic"><figcaption><p>Ogólne ustawienia OCR z otwartą listą wersji AI OCR: 1_2, 2_0, 2_1, Nexus i Nexus Classic</p></figcaption></figure>

## Ustawienia OCR dla tabel

* **Jeśli są dostępne, użyj danych AI w tabelach**\
  Po włączeniu zawartość komórek tabeli (kolumny i kwoty) pochodzi z rozpoznawania tekstu AI dla dokumentu, a nie z tekstu znalezionego przez wykrywanie tabel. Dotyczy dokumentów, które DocBits odczytał przez OCR, na przykład skanów. Dla dokumentów, których tekst odczytano z osadzonego E-Tekstu, DocBits nadal używa w tabelach osadzonego tekstu. Ustawienie jest domyślnie włączone. Jeśli wartości w tabelach na skanach wyglądają błędnie, porównaj wynik z włączonym i wyłączonym ustawieniem na kilku typowych dokumentach.

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-pl.png" alt="Ustawienia OCR dla tabel z opcją korzystania z danych AI, jeśli są dostępne."><figcaption><p>Ustawienia OCR dla tabel z opcją korzystania z danych AI, jeśli są dostępne.</p></figcaption></figure>

## Ustawienia OCR dla pól nagłówka

* **Użyj ekstrakcji reguł**\
  DocBits zastosuje predefiniowane reguły ekstrakcji do identyfikacji pól nagłówka. Wyłącz tylko wtedy, gdy nie chcesz, aby o wartościach decydowały wytrenowane reguły.
* **Użyj ekstrakcji AI**\
  DocBits użyje AI do automatycznego wykrywania i wyodrębniania pól nagłówka. Wyłącz tylko wtedy, gdy wartości AI nie powinny być używane dla pól nagłówka.

Jeśli obie opcje są włączone, DocBits przeprowadza ekstrakcję w tej kolejności: **Ekstrakcja reguł → Ekstrakcja AI**.

{% hint style="info" %}
Aby uzyskać najlepsze wyniki i spójne działanie, włącz obie opcje. Dzięki temu DocBits używa metod opartych na regułach i na AI w połączeniu podczas ekstrakcji nagłówka.
{% endhint %}

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-pl.png" alt="Ustawienia OCR dla pól nagłówka z opcjami ekstrakcji opartej na regułach i AI."><figcaption><p>Ustawienia OCR dla pól nagłówka z opcjami ekstrakcji opartej na regułach i AI.</p></figcaption></figure>

**Powiązane instrukcje** · [Przetwarzanie Dokumentów](README.md)
