# Company Brain dla branży chemicznej

Zanim ktokolwiek zacznie działać na podstawie starej wersji, sprzecznego certyfikatu lub przeterminowanej specyfikacji, jedno pytanie pokazuje, która wartość obowiązuje i gdzie jest zapisana.

<!-- VIDEO: rag/chemicals/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: 30 fikcyjnych dokumentów dla tej branży. Nazwy firm, numery dokumentów i wartości są zmyślone.
{% endhint %}

## Co zapewnia szablon

Administrator włącza szablon dla tej branży w **Company Brain** → **Ustawienia** → **Organisation** → **Szablony branżowe**. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#wlaczanie-szablonu-branzowego-administrator). Karta pokazuje wtedy „On · 3 agents · 3 knowledge bases”.

**Bazy wiedzy** (przesyłasz do nich swoje dokumenty):

* Safety data sheets and substance data (niem. Sicherheitsdatenblätter und Stoffdaten)
* Batches and certificates (niem. Chargen und Zertifikate)
* Compliance and deadlines (niem. Compliance und Fristen)

**Agenci** (jednego wybierasz w Czacie):

* Safety data sheet checker (niem. SDB-Prüfer)
* Invoice reconciliation for chemicals (niem. Rechnungsabgleich Chemie)
* Weekly report of deadlines and certificates (niem. Wochenbericht Fristen und Zertifikate)

Nazwy i opisy pochodzą z szablonu. Są tworzone w języku osoby, która włącza szablon; niemiecka nazwa jest tu podana w nawiasie. Te same nazwy pojawiają się na karcie **Baza wiedzy** i w wyborze agenta w Czacie.

## Przykładowe pytania ze zbioru demonstracyjnego

| Pytanie | Odpowiedź |
| --- | --- |
| Jaka wartość obowiązuje obecnie dla progu ilościowego w protokole kontroli PB-2601-4654? | 161 t według wersji 2. Wersja 1 podawała 285 t i nie jest już ważna. Oba pliki są podlinkowane. |
| Czy są sprzeczne stwierdzenia dotyczące zawartości wody w partii CH-2601-6586? | Tak: 0,93 % w oryginale i 1,36 % w kopii, każde z nazwą pliku. |
| Czy specyfikacja SP-2601-6995 jest nadal ważna dzisiaj (23 listopada 2026 r.)? | Nie. Dokument podaje „valid until 27.05.2025”. |

Możesz pytać po niemiecku, angielsku lub francusku. W naszych testach odpowiedź zgadzała się z językiem pytania, niezależnie od języka dokumentu.

## Co zostaje po Twojej stronie

* **Sprawdzenie:** każda odpowiedź wskazuje źródło. Otwórz je i przeczytaj fragment, zanim zaczniesz działać. Jeśli czegoś nie ma w Twoich dokumentach, asystent mówi „nie ma w dokumentach”.
* **Kontrola:** szablon jest wyłączony, dopóki administrator go nie włączy. Wyłączenie usuwa asystentów; Twoje dokumenty zostają.
* **Rozdzielenie:** dokumenty i odpowiedzi są rozdzielone dla każdej organizacji.
* **Decyzja:** asystent wyszukuje i porównuje. Zatwierdzanie, płacenie i ocena pozostają po stronie Twoich specjalistów. Nie udziela porad prawnych.

## Nie testowano ze zbiorem demonstracyjnym

Uzgadniania faktur oraz czytania kart charakterystyki sekcja po sekcji (sekcje od 1 do 16) nie testowano ze zbiorem demonstracyjnym. Asystent jest pomocą w wyszukiwaniu: nie zastępuje karty charakterystyki ani oceny ryzyka i nie udziela porad prawnych.

To, jak dobrze asystent działa z Twoimi dokumentami, na przykład długimi umowami, pismem odręcznym, pieczątkami lub kopiami słabej jakości, pokaże dopiero pilotaż z własnymi dokumentami. Zobacz [Co potrafi, a czego nie](../what-it-can-and-cannot-do.md).
