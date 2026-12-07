# Czym jest baza wiedzy DocBits?

**Baza wiedzy DocBits** to Twoja własna biblioteka w Company Brain. Wkładasz do niej dokumenty, a asystent odpowiada na pytania dokładnie na ich podstawie. Każda odpowiedź wskazuje dokument źródłowy, a jedno kliknięcie otwiera go obok odpowiedzi w miejscu, w którym znaleziono informację.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-pl.png" alt="Przegląd w trzech kolumnach: dodaj dokumenty, zadaj pytanie, sprawdź źródło. Każda kolumna pokazuje trzy kroki."><figcaption><p>Baza wiedzy w trzech krokach: dokumenty trafiają do bazy, pytasz zwykłym językiem, każda odpowiedź pokazuje swoje źródło.</p></figcaption></figure>

## W skrócie

* **Czym jest:** zbiorem Twoich własnych dokumentów, które asystent może przeszukiwać. Możesz utworzyć kilka baz wiedzy, na przykład po jednej na temat lub dział.
* **Do czego służy:** do znajdowania informacji w umowach, wytycznych, dokumentach dostawy i innych dokumentach przez zadanie pytania zamiast przeglądania plików.
* **Jak działa:** DocBits odczytuje każdy dokument, umożliwia jego przeszukiwanie i odpowiada, wskazując dokument jako źródło.
* **Czym nie jest:** archiwum, narzędziem raportowym ani decydentem (patrz niżej).

## Co możesz dodać

* **Pliki:** PDF, zeskanowany PDF, Word, Excel, Markdown, tekst i zdjęcia. Ekran podaje maksimum 50 MB na plik.
* **Całe foldery:** struktura folderów zostaje zachowana.
* **Tekst napisany samodzielnie:** za pomocą **Online Edit** piszesz dokument Markdown bezpośrednio w bazie wiedzy.
* **Dokumenty, które DocBits już przechowuje,** na przykład faktury: użyj **From DocBits** zamiast wgrywać je ponownie.

{% hint style="warning" %}
Każdy, kto może otworzyć bazę wiedzy, może czytać treść dodanych dokumentów, nawet jeśli nie może ich otworzyć w DocBits. Dodawaj tylko dokumenty, które mogą zobaczyć wszyscy czytelnicy bazy wiedzy.
{% endhint %}

## Co dzieje się z dokumentem

1. DocBits go **odczytuje**. Zeskanowane pliki PDF są odczytywane przez rozpoznawanie tekstu.
2. Tekst jest **dzielony na sekcje**. Możesz przeglądać sekcje i je poprawiać (**View Chunks**).
3. Dokument staje się **przeszukiwalny**. Kolumna statusu pokazuje Completed, Failed lub May be stuck.

Dokumenty porządkujesz za pomocą folderów i tagów, a do każdego dokumentu możesz dodać do 20 własnych pól.

## Jak z niej korzystać

1. Otwórz **Company Brain** → **Chat**, wybierz agenta i zadaj pytanie własnymi słowami.
2. Przeczytaj odpowiedź i kliknij odnośnik do źródła pod nią. Dokument otwiera się obok odpowiedzi w miejscu, w którym znaleziono informację.
3. Jeśli informacji nie ma w Twoich dokumentach, asystent to mówi („nie ma w dokumentach”) zamiast zmyślać wartość.

Odpowiedź ma język pytania, nawet jeśli dokument jest napisany w innym języku.

## Czym nie jest

* To **nie archiwum.** Miejscem na oryginały pozostaje Twoje archiwum lub system zarządzania dokumentami.
* **Nie zastępuje raportów i pulpitów** w DocBits. Sumy, listy i filtry dotyczące wielu dokumentów pochodzą z pulpitu DocBits i wyodrębnionych pól.
* **Nie udziela porad prawnych** i nie podejmuje decyzji o zatwierdzeniu, płatności ani zgodności.
* To **nie system zwalidowany.** Otwórz źródło i sprawdź wartość, zanim podejmiesz decyzję.

## Tło techniczne

Technicznie baza wiedzy działa w oparciu o Retrieval-Augmented Generation (RAG): dokumenty są dzielone na sekcje i indeksowane; dla każdego pytania wyszukiwane są najlepiej pasujące sekcje i przekazywane modelowi językowemu jako podstawa odpowiedzi.

## Kolejne kroki

[Company Brain](README.md) · [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) · [Co potrafi, a czego nie](what-it-can-and-cannot-do.md)
