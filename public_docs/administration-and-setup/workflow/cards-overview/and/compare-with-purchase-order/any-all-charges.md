# Any / All Charges

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_charges_to_po_v2-pl-pl.png" alt="Karta workflow Compare with Purchase Order: opłaty Any/All porównywane z zamówieniem zakupu, tolerancja Tolerance Amount i Tolerance Type, wersja 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_charges_to_po_v3-pl-pl.png" alt="Karta workflow Compare with Purchase Order: opłaty Any/All muszą mieścić się w tolerancji Tolerance Amount i Tolerance Type wobec opłaty dopasowanego zamówienia zakupu, z ustawieniem opłat występujących tylko po jednej stronie, wersja 3" width="634"><figcaption><p>Wersja 3</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_charges_to_po_v4-pl-pl.png" alt="Karta workflow Compare with Purchase Order: opłaty Any/All muszą mieścić się w tolerancji Tolerance Amount i Tolerance Type wobec opłaty dopasowanego Purchase Order; opłata 0,00 też jest porównywana. Jeśli opłata istnieje tylko po jednej stronie (dokument lub PO) — Missing Data Behaviour, wersja 4" width="634"><figcaption><p>Wersja 4</p></figcaption></figure>

## **Cel:**

Ta karta workflow porównuje opłaty dodatkowe dokumentu z opłatami dodatkowymi dopasowanego zamówienia zakupu w ramach określonej tolerancji. Odpowiada na jedno pytanie: czy dokument i zamówienie zakupu są zgodne co do dodatkowych kosztów? Porównywana jest każda opłata, którą dopasowanie zamówienia zakupu sparowało, dlatego na karcie nie trzeba podawać żadnej nazwy pola.

Ta karta różni się od **Compare Total Charges**, która porównuje jedno wskazane pole dokumentu z pojedynczą opłatą zidentyfikowaną przez Charge ID. Użyj tej karty, gdy wszystkie sparowane opłaty dokumentu mają zostać sprawdzone naraz.

Dopasowanie zamówienia zakupu musi zostać wykonane przed tą kartą. Jeśli dokument nie ma dopasowanego zamówienia zakupu, karta zatrzymuje workflow i zgłasza brakujące dane.

## **Elementy karty:**

1. **Any / All:**
   * **Opis**: Jak poszczególne porównania opłat są łączone w jeden wynik karty.
   * **Opcje**:
     * **Any**: co najmniej jedna opłata musi spełnić porównanie.
     * **All**: każda opłata musi spełnić porównanie.
2. **Operator:**
   * **Opis**: Jak kwota każdej opłaty z dokumentu jest porównywana z kwotą zamówienia zakupu dla tej samej opłaty.
   * **Opcje**:
     * **Within**: obie kwoty muszą być zgodne, z uwzględnieniem tolerancji.
     * **Outside**: obie kwoty muszą różnić się o więcej niż tolerancja.
3. **Tolerance Amount:**
   * **Opis**: Dopuszczalne odchylenie między opłatą dokumentu a opłatą zamówienia zakupu.
4. **Tolerance Type:**
   * **Opis**: Jak interpretowana jest kwota tolerancji.
   * **Opcje**:
     * **Percentage**: procent opłaty zamówienia zakupu.
     * **Value**: kwota stała.
5. **Missing Data Behaviour (wersje 3 i 4):**
   * **Opis**: Co zrobić, gdy opłata istnieje tylko po jednej stronie, w dokumencie albo w zamówieniu zakupu, tak że nie ma odpowiednika do porównania. Opcja znajduje się na końcu zdania.
   * **Opcje**:
     * **treat as a mismatch**: workflow zostaje zatrzymany. To ustawienie domyślne.
     * **ignore it and treat as a match**: workflow jest kontynuowany, jak gdyby opłata była zgodna.

## **Jak działa karta:**

Karta przechodzi przez następujące kroki.

1. **Wymaga dopasowanego zamówienia zakupu.** Bez dopasowanego zamówienia zakupu karta zatrzymuje się natychmiast i zgłasza brakujące dane.
2. **Odczytuje tolerancję** z **Tolerance Amount** i **Tolerance Type** ustawionych na karcie.
3. **Wersje 3 i 4 klasyfikują każdą dopasowaną pozycję zamówienia zakupu** do jednej z czterech sytuacji: opłaty po obu stronach, brak opłat po obu stronach, opłaty tylko w dokumencie lub opłaty tylko w zamówieniu zakupu. Wersja 3 pyta tylko, czy każda strona ma opłatę powyżej 0,00. Wersja 4 sprawdza każdą parę opłat i liczy 0,00 jako wartość; za brakującą uznaje tylko opłatę bez żadnej kwoty. Zobacz **Różnice między wersjami** poniżej. Pozycja, której nie można powiązać z danymi zamówienia zakupu na dokumencie, jest błędem danych i karta zatrzymuje się.
4. **Opłata tylko po jednej stronie rozstrzyga całą kartę.** Gdy tylko jedna dopasowana pozycja ma opłaty po jednej stronie i żadnych po drugiej, **Missing Data Behaviour** decyduje o wyniku i żadna opłata nie jest porównywana, łącznie z opłatami na poprawnie sparowanych pozycjach. Operator i tolerancja nie są brane pod uwagę.
5. **Jeśli żadna pozycja nie ma opłat po żadnej ze stron**, obie strony zgadzają się, że nie ma dodatkowych kosztów. Operator **Outside** nie jest wtedy spełniony, ponieważ nic nie odbiega poza tolerancję, więc workflow się zatrzymuje. Każdy inny operator uznaje zgodność za spełnioną i workflow jest kontynuowany. **Missing Data Behaviour** nie ma tu wpływu.
6. **W przeciwnym razie każda opłata jest porównywana**, kwota dokumentu z kwotą zamówienia zakupu, z użyciem operatora i tolerancji. Kwota opłaty, która nie jest liczbą, zatrzymuje kartę z brakującymi danymi.
7. **Porównania są zbierane i łączone jednorazowo.** Każda opłata na każdej dopasowanej pozycji wnosi do jednego zbioru wyników, który ustawienie **Any / All** redukuje do jednego wyniku karty. Zbieranie odbywa się w skali dokumentu, a nie na pozycję, dlatego **Any** oznacza dowolną opłatę w dowolnym miejscu dokumentu. Jeśli połączony wynik jest prawdziwy, workflow jest kontynuowany, w przeciwnym razie zatrzymuje się na niespełnionym warunku.

Trzy konsekwencje warto znać przed skonfigurowaniem karty.

* **Within z tolerancją 0 wymaga dokładnej równości.** Obie kwoty muszą być zgodne co do grosza.
* **Opłata tylko po jednej stronie ma pierwszeństwo przed wszystkim innym.** Ponieważ krok 4 odbywa się przed jakimkolwiek porównaniem, **ignore it and treat as a match** pomija także sprawdzenie kwot każdej poprawnie sparowanej opłaty w dokumencie. Zachowaj **treat as a mismatch**, jeśli kwoty mają być weryfikowane.
* **treat as a mismatch zatrzymuje workflow jako błąd, a nie jako niespełniony warunek.** Wbrew brzmieniu karta zgłasza brakujące dane, co log workflow i test karty pokazują na czerwono, a nie na pomarańczowo jak niespełniony warunek. Workflow zatrzymuje się w obu przypadkach.

## **Konfiguracja:**

Dodaj kartę jako warunek And po dopasowaniu zamówienia zakupu. Wybierz, czy każda opłata, czy dowolna opłata musi spełnić porównanie, wybierz operator **Within** lub **Outside** i wprowadź kwotę oraz typ tolerancji. W wersjach 3 i 4 wybierz, co ma się stać, gdy opłaty występują tylko po jednej stronie.

Aby wypróbować konfigurację bez czekania na dokument, otwórz menu karty w Workflow Builder, wybierz **Test Card**, wybierz dokument, a następnie **Test on Document**. Log karty wymienia każdą porównaną opłatę z obiema kwotami, operatorem i użytą tolerancją, a także zapisuje, która wartość **Missing Data Behaviour** rozstrzygnęła wynik, gdy opłata była obecna tylko po jednej stronie.

## **Przykładowy scenariusz:**

Potwierdzenie zamówienia zawiera opłatę transportową 100,00, a dopasowana pozycja zamówienia zakupu zawiera tę samą opłatę transportową 100,00. Przy **All**, operatorze **Within** i tolerancji 0 jako wartości kwoty są równe, karta jest spełniona i workflow jest kontynuowany.

Przy 120,00 na potwierdzeniu zamówienia wobec 100,00 w zamówieniu zakupu ta sama konfiguracja nie jest spełniona i workflow zatrzymuje się na niespełnionym warunku.

Jeśli ani potwierdzenie zamówienia, ani zamówienie zakupu nie zawiera żadnej opłaty, operator **Within** uznaje to za zgodność i workflow jest kontynuowany, natomiast **Outside** go zatrzymuje.

Jeśli potwierdzenie zamówienia zawiera opłatę transportową, a zamówienie zakupu żadnej, operator przestaje mieć zastosowanie. Przy **treat as a mismatch** workflow zatrzymuje się, aby ktoś mógł sprawdzić, dlaczego opłata występuje tylko po jednej stronie.

Jeśli potwierdzenie zamówienia wykazuje opłatę transportową 0,00, a zamówienie zakupu 204,00, wersja 4 porównuje obie kwoty i workflow zatrzymuje się na niespełnionym warunku. Wersja 3 odczytałaby 0,00 jako „brak opłaty w dokumencie” i pozostawiła wynik ustawieniu **Missing Data Behaviour**.

## **Różnice między wersjami:**

Wersję 4 stosują nowe karty. Wersje 2 i 3 pozostają wspierane w istniejących workflow.

### Wersja 4 w porównaniu z wersją 3

Obie wersje mają te same ustawienia i te same kroki. Różnią się wyłącznie sposobem traktowania opłaty 0,00:

* **Wersja 3 traktuje 0,00 jako brak opłaty.** Opłata dokumentu 0,00 sparowana z opłatą zamówienia zakupu 204,00 liczy się jako „zamówienie zakupu ma opłaty, dokument nie ma żadnych”, dlatego decyduje **Missing Data Behaviour**, a kwoty nigdy nie są porównywane. Przy **ignore it and treat as a match** workflow jest kontynuowany, mimo że kwoty się różnią.
* **Wersja 4 porównuje 0,00 jako kwotę.** Ta sama para jest porównywana jak każda inna: 0,00 wobec 204,00 nie mieści się w tolerancji, dlatego workflow zatrzymuje się na niespełnionym warunku. Para z 0,00 po obu stronach również jest porównywana i jest zgodna.
* **Opłata bez kwoty pozostaje w wersji 4 brakująca.** Gdy jedna strona pary nie ma żadnej kwoty, na przykład opłaty, której zamówienie zakupu nie zawiera, decyduje **Missing Data Behaviour**, tak jak w wersji 3.

Aby uzyskać to zachowanie w istniejącym workflow, zastąp kartę w wersji 3 kartą w wersji 4 i ustaw te same wartości.

### Wersja 2

Wersja 2 również porównuje opłatę po opłacie i łączy wyniki w skali dokumentu ustawieniem **Any / All**, ale nie ma klasyfikacji przypadków, co zmienia to, co się dzieje, gdy opłaty nie są obecne po obu stronach:

* Wersja 2 nie ma opcji **Missing Data Behaviour**. Jej ustawienia kończą się na typie tolerancji.
* Wersja 2 nie klasyfikuje dopasowanych pozycji i dlatego nie rozpoznaje opłaty istniejącej tylko po jednej stronie. Porównuje obecną kwotę z 0,00 przyjętym dla brakującej strony, a decyduje operator: **Within** nie jest spełniony i workflow zatrzymuje się, **Outside** jest spełniony i workflow jest kontynuowany. Log karty pokazuje porównanie z 0,00.
* Jeśli żadna ze stron nie zawiera opłat, wersja 2 nie ma czego porównywać i zgłasza brakujące dane, zamiast uznać brak po obu stronach za zgodność.

## **Wnioski:**

Karta "Any / All Charges" automatyzuje sprawdzenie, że zafakturowane lub potwierdzone opłaty dodatkowe odpowiadają zamówionym opłatom dodatkowym. Ponieważ brak opłat po obu stronach liczy się w wersjach 3 i 4 jako zgodność, dokumenty bez opłat dodatkowych przechodzą bez ręcznej interwencji, natomiast opłaty występujące tylko po jednej stronie są wstrzymywane do weryfikacji, o ile nie zostanie to celowo dopuszczone.

**Powiązane instrukcje** · [Jednoznaczny punkt odniesienia tolerancji i porównania PO](../../../masterclass/tolerances-and-po.md) · [Karty dopasowania PO - kompletny przewodnik](../../../and/compare-with-purchase-order/po-matching-complete-guide.md)
