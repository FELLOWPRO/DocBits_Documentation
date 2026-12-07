# Wyjaśnienie różnic jednostek miary na czacie

Jeśli ilość, jednostka lub cena na fakturze nie zgadza się z zamówieniem zakupu, przyjęciem towaru lub konosamentem, Company Brain może Ci powiedzieć, **dlaczego**. Pytasz o pojedynczą fakturę. Asystent porównuje fakturę, zamówienie zakupu, przyjęcie towaru i konosament wiersz po wierszu, przelicza wszystko na jedną jednostkę bazową i podaje przelicznik oraz jego pochodzenie. Bez tej funkcji musiałbyś sprawdzać dwa lub trzy miejsca samodzielnie.

{% hint style="info" %}
Ta funkcja jest opcjonalna i **domyślnie wyłączona**. Administrator włącza ją dla organizacji (zobacz [Konfiguracja uzgadniania jednostek miary](uom-reconcile-setup.md)). Jeśli asystent nie porównuje dokumentów, zapytaj administratora, czy **Unit of measure reconcile** jest włączone.
{% endhint %}

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dokumenty demonstracyjne**. Wartości przeliczono ponownie w automatycznych testach funkcji. To, jak funkcja zachowuje się z Twoimi dokumentami i w Twoim środowisku, nie jest objęte tą stroną.
{% endhint %}

## Co otrzymujesz

Dla jednej faktury asystent porównuje dla każdej pozycji faktury **ilość, jednostkę, cenę za jednostkę i sumę** w następujących dokumentach:

1. **Faktura**
2. **Zamówienie zakupu**
3. **Przyjęcie towaru**
4. **Konosament**

Przelicza każdy dokument na **jednostkę bazową** i podaje **przelicznik** wraz z jego **źródłem**. Podaje także zastosowaną **tolerancję** oraz **identyfikatory dokumentów** użytych jako źródła.

Asystent może zgłaszać następujące rodzaje odchyleń:

| Odchylenie | Znaczenie |
| --- | --- |
| Jednostka | Dokumenty używają różnych jednostek, na przykład kartonów zamiast sztuk. |
| Wielkość opakowania | Ta sama jednostka zawiera inną ilość, na przykład karton 40 lb na zamówieniu i karton 50 lb w dostawie. |
| Ilość | Ilość po przeliczeniu różni się poza tolerancją. |
| Cena za jednostkę | Cena za jednostkę bazową różni się poza tolerancją. Inna cena za karton przy tej samej cenie za jednostkę bazową to **nie** odchylenie ceny. |
| Kwota | Suma różni się, mimo że ilość i cena za jednostkę się zgadzają. |
| Konflikt przelicznika | Przelicznik zapisany dla artykułu jest sprzeczny ze standardową tabelą, na przykład galon brytyjski a galon amerykański. Nic nie jest porównywane z tym przelicznikiem, o czym asystent informuje. |

Jeśli DocBits je ma, odpowiedź zawiera także:

* **przyczynę dopasowania** zapisaną przez DocBits dla pozycji w dopasowaniu zamówienia zakupu albo „not logged”, jeśli jej nie ma,
* **historię dostaw** dostawcy dla artykułu, dzięki czemu zmiana wielkości opakowania staje się widoczna.

## Jak zadać pytanie

1. Otwórz **Company Brain** → **Chat**.
2. Wybierz agenta **Smart Reasoning** pod polem wprowadzania. Zobacz [Wybór odpowiedniego agenta](choose-the-right-agent.md).
3. Zapytaj o jedną fakturę i podaj **numer faktury**, **nazwę pliku** lub **identyfikator dokumentu**.

Przykłady pytań:

* „Dlaczego ilości na fakturze FB-INV-1001B się nie zgadzają?”
* „Dlaczego faktura FB-INV-1002 nie zgadza się z przyjęciem towaru?”
* „Faktura FB-INV-1007B nie przeszła kontroli. Czy dostawca zmienił wielkość kartonu w porównaniu z wcześniejszymi dostawami?”
* „Dlaczego cena na fakturze FB-INV-1008 została oznaczona?”

Asystent potrzebuje **jednej faktury**. Jeśli do Twoich danych pasuje kilka faktur, wyświetla je i pyta, o którą chodzi. Pytanie o wiele faktur naraz nie jest obsługiwane przez tę funkcję. Zobacz [Ograniczenia](#ograniczenia).

## Jak czytać odpowiedź

Odpowiedź ma za każdym razem te same elementy. Sformułowanie różni się w zależności od przypadku.

* **Dokumenty dla pozycji.** Ilość, jednostka, cena za jednostkę i suma każdego dokumentu, z identyfikatorem dokumentu.
* **Jednostka bazowa i przelicznik.** Każda ilość jest pokazana po przeliczeniu na jednostkę bazową. Asystent podaje przelicznik i jego źródło (zobacz [Skąd pochodzi przelicznik](#skad-pochodzi-przelicznik)).
* **Rodzaj odchylenia.** Jeden lub kilka rodzajów z powyższej tabeli albo brak odchylenia.
* **Tolerancja.** Wartość, informacja, czy jest procentowa czy bezwzględna, i skąd pochodzi.
* **Ocena.** Dla każdej pozycji: brak odchylenia, w granicach tolerancji (różnią się tylko jednostki albo reszta to zaokrąglenie), odchylenie lub nie do zweryfikowania.
* **Źródła.** Identyfikatory dokumentów, z których asystent skorzystał.

### Skąd pochodzi przelicznik

| Źródło | Znaczenie |
| --- | --- |
| Kartoteka materiałowa | Jednostka bazowa i przelicznik zapisane dla artykułu w pozycji zamówienia zakupu. |
| Konosament | Wyprowadzony z konosamentu, na przykład ilość netto na sztukę. Asystent oznacza go jako **derived** (wyprowadzony). |
| Przyjęcie towaru | Wyprowadzony z przyjęcia towaru. Asystent oznacza go jako **derived** (wyprowadzony). |
| Przeliczenie standardowe | Stała tabela dla masy (lb, kg, oz, g) i objętości (gal, l, ml). |

Kolejność, w jakiej asystent ufa źródłom:

* Dla **pozycji zamówienia zakupu**: kartoteka materiałowa, następnie tabela standardowa, potem dostawa.
* Dla **faktury, przyjęcia towaru i konosamentu**: konosament, następnie kartoteka materiałowa, potem tabela standardowa.

Przelicznik wyprowadzony **wyłącznie z przyjęcia towaru** nie może potwierdzić tego samego przyjęcia towaru. Asystent podaje wtedy dla tego porównania **„not verifiable”** i nie nazywa go poprawnym. Jeśli nie jest znany żaden przelicznik, widzisz **„factor not determinable”**. Asystent nigdy nie zgaduje przelicznika.

### Tolerancja

Asystent odczytuje tolerancje z DocBits, tak samo jak dopasowanie zamówienia zakupu:

* **Ilość i cena jednostkowa:** tolerancja artykułu, w przeciwnym razie ustawienie typu dokumentu **INVOICE**. Ustawienie typu dokumentu liczy się tylko wtedy, gdy tolerancja jest tam aktywowana.
* **Suma:** tolerancja sumy typu dokumentu INVOICE, w przeciwnym razie ustawienia zaokrąglania organizacji.

Jeśli Twoja organizacja nie skonfigurowała żadnej z nich, asystent używa **standardu** 0,1 procent dla ilości i ceny jednostkowej oraz 2,00 dla sumy i oznacza to w odpowiedzi jako **„Standard”**. Odpowiedź podaje wartość, jej jednostkę i źródło.

## Przykłady

Wartości pochodzą z wymyślonych dokumentów demonstracyjnych. Wszystkie kwoty są w USD.

### Przykład 1: wielkość opakowania, karton 40 lb a karton 50 lb

Faktura FB-INV-1001B: 80 kartonów (CS) po 97,50. Zamówienie zakupu FB-PO-1001B: 100 CS po 78,00. Kartoteka materiałowa podaje 1 CS = 40 lb. Dostawca wysłał kartony po 50 lb.

| Dokument | Ilość | Cena za jednostkę | Suma | Przelicznik | Ilość bazowa |
| --- | ---: | ---: | ---: | --- | ---: |
| Faktura FB-INV-1001B | 80 CS | 97,50 | 7 800,00 | 50 lb na CS, konosament (wyprowadzony) | 4 000 lb |
| Zamówienie zakupu FB-PO-1001B | 100 CS | 78,00 | 7 800,00 | 40 lb na CS, kartoteka materiałowa | 4 000 lb |
| Przyjęcie towaru FB-GR-1001B | 4 000 lb | | | jednostka bazowa | 4 000 lb |
| Konosament FB-BOL-1001B | 80 kartonów, netto 4 000 lb | | | | 4 000 lb |

* Rodzaje odchyleń: **Jednostka** i **Wielkość opakowania** („40 lb w kartotece materiałowej, 50 lb według konosamentu”).
* Cena za lb wynosi 1,95 na fakturze i na zamówieniu. To **nie jest odchylenie ceny**.
* Asystent pokazuje także, co dałby przelicznik z kartoteki materiałowej: 80 x 40 lb = 3 200 lb.
* Ocena: **odchylenie** (wielkość opakowania).

### Przykład 2: kartony a sztuki, przelicznik tylko z przyjęcia towaru

Faktura FB-INV-1002: 50 CS po 42,00, suma 2 100,00. Przyjęcie towaru FB-GR-1002 księguje 300 sztuk (EA). Konosament podaje 50 kartonów. W kartotece materiałowej nie ma zapisanego przelicznika.

* Asystent wyprowadza 1 CS = 6 EA z dostawy i oznacza to jako **derived**: 50 CS = 300 EA, 42,00 za CS = 7,00 za EA.
* Rodzaj odchylenia: **Jednostka**.
* Ponieważ przelicznik pochodzi wyłącznie z przyjęcia towaru, nie może potwierdzić przyjęcia towaru. Ocena to **not verifiable**.
* Administrator może utrzymywać jednostkę bazową i przelicznik w kartotece materiałowej, aby przelicznika nie trzeba było wyprowadzać z dostawy. Zobacz [Konfiguracja uzgadniania jednostek miary](uom-reconcile-setup.md).

### Przykład 3: kilogram a funt, zaokrąglenie

Faktura FB-INV-1003: 1 200 kg po 5,80, suma 6 960,00. Zamówienie zakupu FB-PO-1003: 2 646 lb po 2,63, suma 6 958,98. Przyjęcie towaru FB-GR-1003: 2 645 lb.

* Źródło przelicznika: **przeliczenie standardowe** (nie wyprowadzone). 1 200 kg = 2 645,55 lb.
* Cena za lb: 2,63 na fakturze (5,80 za kg) i 2,63 na zamówieniu.
* Suma różni się o 1,02. Przy standardowej tolerancji 2,00 mieści się to w tolerancji.
* Rodzaj odchylenia: **Jednostka**. Ocena: **w granicach tolerancji**. Wszystkie porównania ilości również mieszczą się w tolerancji.

### Przykład 4: dostawca zmienił wielkość opakowania

Faktura FB-INV-1007B: 120 kartonów (CTN) po 60,00. Zamówienie zakupu: 100 CTN po 72,00, kartoteka materiałowa 1 CTN = 30 lb. Przyjęcie towaru FB-GR-1007B: 3 000 lb. Wcześniejsza dostawa tego samego dostawcy, FB-GR-1007A, miała kartony po 30 lb.

* Cena za lb wynosi 2,40 na fakturze i na zamówieniu.
* Rodzaje odchyleń: **Jednostka** i **Wielkość opakowania**.
* Z historii dostaw asystent dodaje: „wcześniejsza dostawa FB-GR-1007A: 1 CTN = 30 lb, teraz 25 lb”.
* Ocena: **odchylenie** (wielkość opakowania). Masa i cena za lb są takie same; zmieniła się tylko wielkość kartonu.

## Co oznaczają „not logged” i „not verifiable”

* **not logged:** DocBits nie ma wpisu z przyczyną dopasowania zamówienia zakupu dla tej pozycji. Asystent nie zgaduje przyczyny.
* **not verifiable:** dokumentu nie dało się przeliczyć lub porównać, na przykład dlatego, że przelicznik pochodzi tylko z tego samego przyjęcia towaru, waluta jest inna albo brakuje przelicznika. **Nie** oznacza to, że pozycja jest w porządku.

## Dlaczego pojawia się „no invoice found”

Widzisz tylko faktury **własnego widoku**. Jeśli Twój użytkownik pracuje w sub-organizacji, faktury innych sub-organizacji **nie są znajdowane**. Asystent odpowiada wtedy, że nie znalazł faktury, i nie mówi, czy faktura istnieje gdzie indziej. Jeśli spodziewasz się, że faktura istnieje, sprawdź numer faktury i zapytaj administratora, w której organizacji pracujesz.

## Ograniczenia

* **Czytanie, nie zmienianie.** Asystent wyjaśnia. Nie zmienia przeliczników, jednostek ani dokumentów. Propozycja poprawki nie należy do tej funkcji.
* **Jedna faktura na pytanie.** Funkcja działa dla faktur. Dla innych typów dokumentów nie znajduje punktu wyjścia.
* **Najwyżej 50 pozycji faktury i 5 zamówień zakupu na pytanie.** Jeśli faktura ma ich więcej, odpowiedź informuje o tym („gaps”) i porównuje tylko pierwsze.
* **Dostawy częściowe, faktury częściowe i noty kredytowe nie są oceniane jako odchylenie.** Ilość poniżej zamówienia lub dostawy nie jest zgłaszana jako odchylenie. Pozycje z ujemną ilością lub kwotą (nota kredytowa, storno) nie są porównywane.
* **Waluta.** Waluta faktury jest porównywana z walutą zamówienia zakupu. Jeśli się różni lub jest nieznana, cena i suma są **nieporównywalne**.
* **Brak zgadywania liczb.** Liczba, którą można odczytać na dwa sposoby, taka jak „12,500”, nie jest porównywana.
* **Dane muszą istnieć w DocBits.** Zamówienie zakupu, przyjęcie towaru i konosament muszą być dostępne w DocBits, na przykład dzięki synchronizacji z ERP. Jeśli brakuje dokumentu, odpowiedź pokazuje to jako lukę.

## Komunikaty, które możesz zobaczyć

| Komunikat | Co oznacza | Co zrobić |
| --- | --- | --- |
| no invoice found | W Twoim widoku nie istnieje faktura o tym numerze, nazwie pliku lub identyfikatorze albo należy ona do innej sub-organizacji. | Sprawdź numer lub identyfikator. Zapytaj administratora, w której organizacji pracujesz. |
| several invoices match | Do Twoich danych pasuje więcej niż jedna faktura. | Podaj, o którą chodzi, na przykład identyfikatorem dokumentu. |
| factor not determinable | Dla jednostki nie jest znany żaden przelicznik. | Poproś administratora o uzupełnienie jednostki bazowej i przelicznika w kartotece materiałowej. |
| not verifiable | Porównania nie da się wykonać w wiarygodny sposób. | Przeczytaj przyczynę w odpowiedzi, na przykład „przelicznik wyprowadzony z tego samego przyjęcia towaru”. |
| not logged | DocBits nie ma zapisanej przyczyny dopasowania dla tej pozycji. | Nie trzeba nic robić. |
| Standard (tolerancja) | Nie znaleziono tolerancji Twojej organizacji; obowiązują wartości standardowe. | Zapytaj administratora, czy należy skonfigurować tolerancję. |

Zobacz też: [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md), [Wybór odpowiedniego agenta](choose-the-right-agent.md), [Wyjaśnienie czasu przetwarzania faktur na czacie](invoice-processing-times.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
