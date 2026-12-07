# Ustawienia OCR

## Przegląd

W ustawieniach **OCR (optyczne rozpoznawanie znaków)** możesz skonfigurować sposób stosowania OCR podczas przetwarzania dokumentu. Obejmuje to określenie minimalnej wymaganej jakości, wybór, czy używać osadzonego tekstu (e-tekstu), wybór wersji OCR i nie tylko. Na tej stronie znajduje się szczegółowy opis wszystkich dostępnych ustawień.

## Otwieranie ustawień OCR

Aby uzyskać dostęp do ustawień OCR:

*   Przejdź do: **Ustawienia** → **Przetwarzanie dokumentów** → **Ustawienia OCR**

Zrzuty ekranu pokazują przykład bieżącej konfiguracji. Próg 75% i widoczne stany przełączników nie oznaczają ustawień domyślnych.

## Jakość OCR

W tej sekcji możesz ustawić minimalną jakość dokumentu wymaganą do przetwarzania OCR, dostosowując suwak jakości. Przesuń suwak w lewo lub w prawo, aby odpowiednio zmniejszyć lub zwiększyć próg jakości.

Jeżeli dokument nie spełnia określonego poziomu jakości, DocBits udostępnia trzy sposoby postępowania. Poniżej opisano ich znaczenie:

* **Przetwarzanie mimo niskiej jakości**\
  Dokument zostanie rozpatrzony bez względu na jego jakość.
* **Uruchom ponownie po potwierdzeniu**\
  **DocBits** zatrzyma się i poprosi o potwierdzenie, czy kontynuować przetwarzanie.
* **Zatrzymanie z błędem**\
  Przetwarzanie dokumentu zostanie całkowicie zatrzymane i wyświetlony zostanie komunikat o błędzie wskazujący, że dokument nie osiągnął wymaganego progu jakości.

<figure><img src="../../../.gitbook/assets/ocr-quality-current-pl.png" alt="Jakość OCR: próg jakości i sposób postępowania z dokumentami poniżej tego progu."><figcaption><p>Jakość OCR: próg jakości i sposób postępowania z dokumentami poniżej tego progu.</p></figcaption></figure>

## Ogólne ustawienia OCR

* **Użyj E-Textu, jeśli jest dostępny**\
  Po włączeniu **DocBits** użyje osadzonego tekstu elektronicznego (np. z plików PDF) zamiast wykonywać OCR. Poprawia to zarówno szybkość, jak i dokładność, ponieważ tekst jest wyodrębniany bezpośrednio, bez konieczności przetwarzania OCR.
* **Użyj DESKEW, jeśli jest dostępny**\
  Ta opcja automatycznie koryguje wyrównanie zeskanowanych dokumentów. Prostowanie przekrzywionych obrazów pomaga poprawić dokładność OCR.
*   **Wersja AI OCR**\
    Określa, którą wersję rozpoznawania tekstu opartego na AI w DocBits wykorzystuje się do odczytu Twoich dokumentów. Oprócz wersji numerowanych (**1\_2**, **2\_0**, **2\_1**) możesz wybrać **Nexus** lub **Nexus Classic**.

    * **Nexus** to nowa wersja OCR. Odczytuje tekst tak, jak jest wydrukowany. Numer dokumentu, taki jak `D-64372`, jest rozpoznawany jako jeden element.
    * **Nexus Classic** odczytuje te same dokumenty, ale znaki interpunkcyjne, takie jak myślniki, traktuje jako osobne elementy, więc `D-64372` staje się `D - 64372`.

    **Którą wybrać?** Dla nowych konfiguracji używaj **Nexus**. Jeśli masz już reguły ekstrakcji utworzone w starszej wersji OCR, wybierz **Nexus Classic**. Dotychczasowe reguły będą wtedy działać dokładnie tak jak wcześniej i nie musisz ich tworzyć od nowa.

    Wersję możesz też zmienić, jeśli wyniki nie spełniają oczekiwań lub gdy badasz jakość OCR. Najedź kursorem na ikonę pomocy obok **Wersja AI OCR**, aby zobaczyć krótkie wyjaśnienie w aplikacji.

<figure><img src="../../../.gitbook/assets/ocr-general-current-pl.png" alt="Ogólne ustawienia OCR: korzystanie z osadzonego tekstu, prostowanie obrazu i wybór wersji OCR."><figcaption><p>Ogólne ustawienia OCR: korzystanie z osadzonego tekstu, prostowanie obrazu i wybór wersji OCR.</p></figcaption></figure>

## Ustawienia OCR dla tabel

* **Jeśli są dostępne, użyj danych AI w tabelach**\
  Po włączeniu DocBits będzie używać danych OCR w tabelach zamiast osadzonego tekstu elektronicznego (E-Tekst) — nawet jeśli włączona jest opcja **Użyj E-Textu, jeśli jest dostępny**.

<figure><img src="../../../.gitbook/assets/ocr-tables-current-pl.png" alt="Ustawienia OCR dla tabel z opcją korzystania z danych AI, jeśli są dostępne."><figcaption><p>Ustawienia OCR dla tabel z opcją korzystania z danych AI, jeśli są dostępne.</p></figcaption></figure>

## Ustawienia OCR dla pól nagłówka

* **Użyj ekstrakcji reguł**\
  DocBits zastosuje predefiniowane reguły ekstrakcji do identyfikacji pól nagłówka.
* **Użyj ekstrakcji AI**\
  DocBits użyje AI do automatycznego wykrywania i wyodrębniania pól nagłówka.

**Kolejność ekstrakcji:**\
Jeśli obie opcje są włączone, **DocBits** przeprowadzi wyodrębnianie w następującej kolejności:\
**Ekstrakcja reguł → Ekstrakcja AI**\
\
<mark style="color:red;">**Uwaga**</mark>: Aby uzyskać najlepsze wyniki i spójne działanie, włącz obie opcje. Dzięki temu **DocBits** może używać zarówno metod opartych na regułach, jak i metod opartych na AI w połączeniu podczas ekstrakcji nagłówka.

<figure><img src="../../../.gitbook/assets/ocr-header-current-pl.png" alt="Ustawienia OCR dla pól nagłówka z opcjami ekstrakcji opartej na regułach i AI."><figcaption><p>Ustawienia OCR dla pól nagłówka z opcjami ekstrakcji opartej na regułach i AI.</p></figcaption></figure>
