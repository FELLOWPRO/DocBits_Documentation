# AI Table

Używaj AI Table do przeglądania odczytanych pozycji, poprawiania kolumn i zapisywania odpowiednich instrukcji dla układu dostawcy. Wybierz poniżej przewodnik dla swojego zadania. Structured Output ma własny przewodnik konfiguracji, z opcjami Domyślne/Tak/Nie, nadpisaniami, podglądem i pełnym przykładem.

* [Ustawienia i nadpisania](configuration.md)
* [Structured Output dla tabel](structured-output.md)
* [Kolumny i poprawki](columns-and-corrections.md)
* [Instrukcje AI](ai-instructions.md)
* [Tagi AI Table](ai-table-tags.md)
* [Wyjaśnianie odczytu i rozwiązywanie problemów](explain-extraction.md)
* [Asystent i uprawnienia](assistant-and-permissions.md)
* [Filmy](videos.md)

<figure><img src="../../../.gitbook/assets/anatomy-ai-table.svg" alt="Izometryczna ilustracja czytnika tabel: głowica czytająca z kasetą instrukcji skanuje tabelę dokumentu, panel krosowy podłącza każdą zwróconą kolumnę do skonfigurowanej kolumny, a skonfigurowane kolumny stoją jako pojemniki, każdy z trzypozycyjnym pokrętłem Use AI."><figcaption><p>AI czyta tabelę i zwraca kolumny. Każda zwrócona kolumna jest mapowana na skonfigurowaną kolumnę tabeli (zwrócona kolumna bez mapowania pozostaje ukryta), każda skonfigurowana kolumna ma własne ustawienie „Użyj sztucznej inteligencji” (Domyślne, Tak lub Nie), a instrukcje AI i <strong>Zapisz jako szkolenie</strong> kształtują sposób odczytu kolejnych dokumentów o układzie tego dostawcy.</p></figcaption></figure>

## Kiedy otrzymujesz tabelę AI

* Administrator włączył **Ekstrakcja tabeli AI** (Ustawienia → Przetwarzanie dokumentów → Klasyfikacja i ekstrakcja, patrz [Ustawienia dla administratorów](.#settings-for-admins)). Jeśli jest wyłączona, w obszarze tabeli wyświetla się _Tutaj wyświetli się tabela AI. Włącz w …_.
* Sprawdź czytelny tekst lub wybrane wejście Vision. Zapisane klasyczne reguły tabel mogą nadal określać efektywną ścieżkę odczytu tabeli; sprawdź [która ścieżka odczytu została faktycznie użyta](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).
* Poszczególne kolumny mają własny, trójstanowy wybór „Użyj sztucznej inteligencji”. Oprócz tego wyboru sprawdź też faktyczne źródło i reguły zapisane dla układu; włączenie Structured Output nie zastępuje każdej tabeli opartej na regułach.

Który poziom AI odczytuje tabelę (Fast, Full, Nexus) jest ustawiany dla organizacji i można go nadpisać dla układu, patrz [Supplier-Specific AI Model](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

## Tabela AI w skrócie

<figure><img src="../../../.gitbook/assets/ai-table-overview-pl.png" alt="Wyodrębniona tabela AI z nagłówkami kolumn i czterema wierszami"><figcaption><p>Dwie zakładki, wyodrębniona tabela AI i jej nagłówki kolumn.</p></figcaption></figure>

* **Zakładki.** _Wyodrębniona tabela AI_ to to, co odczytała AI. _Wyodrębniona tabela_ to klasyczna tabela z wytrenowanych reguł. Zakładka AI otwiera się domyślnie, gdy dokument ma tabelę AI.
* **Nagłówek kolumny.** Każda kolumna pokazuje swoją nazwę, mały symbol **pochodzenia** (najedź na niego kursorem: _AI · mapowanie_, _AI · synonim_ itd. informują, jak AI dopasowała kolumnę), menu **trzech kropek** oraz, dla kolumny zmapowanej, **przycisk z nazwą**, który możesz kliknąć, aby zmienić, którą kolumną jest.
* **Przyciski wierszy.** **x** na początku wiersza usuwa ten wiersz. Kliknij wiersz prawym przyciskiem myszy, aby wybrać _Wybierz jako koszt dodatkowy_ / _Usuń jako dodatkowy koszt_.
* **Pasek narzędzi w stopce.** Ikony na dole ekranu dodają lub ukrywają kolumny i wiersze, patrz [Pasek narzędzi w stopce](columns-and-corrections.md#pasek-narzedzi-w-stopce).
* **Karta Instrukcje dla sztucznej inteligencji** pod tabelą: prompt, dodatkowe kolumny, **Zmiana testu**, **Zastosuj**, **Zapisz jako szkolenie**, **Usuwać**, **Eksport**, patrz [Podaj instrukcje dla AI](.#give-the-ai-instructions).

{% hint style="info" %}
Elementy sterowania kolumnami działają tylko wtedy, gdy możesz edytować dokument. Jeśli są wyszarzone, dokument jest tylko do odczytu lub zablokowany w innej sesji. Gdy czerwony baner informuje, że dokument jest zablokowany przez Twojego użytkownika w innej sesji, **Odblokować** przejmuje blokadę.
{% endhint %}

## Ponowne wyodrębnianie tabeli AI <a id="re-extract-the-ai-table"></a>

Nie ma jednego przycisku do ponownego uruchomienia AI. To, co się stanie, zależy od tego, co zmienisz:

| Chcesz | Użyj | Co się dzieje |
| --- | --- | --- |
| Aby AI inaczej odczytała tabelę | **Prompt dla sztucznej inteligencji** lub **Dodatkowe kolumny dla sztucznej inteligencji**, a następnie **Zastosuj** | AI ponownie odczytuje tabelę tego dokumentu. |
| Zmienić mapowanie kolumn, ukryte kolumny lub **Extract From** | Funkcje kolumn | DocBits odbudowuje tabelę z zapisanego wyniku AI. Bez nowego uruchomienia AI. |
| Najpierw zobaczyć wynik | **Zmiana testu** (pojawia się po zmianie) | Pokazuje porównanie. Nic nie jest zapisywane. |
| Wyodrębnić bez zapisanych reguł | **Usuwać** na karcie instrukcji AI | Usuwa zapisane reguły tabeli tego układu, także dla kolejnych dokumentów, i ponownie wyodrębnia tabelę. |
| Użyć innego modelu AI, ekstrakcji strukturalnej lub E-Text | **Więcej opcji** (tylko administratorzy) | Zapisuje ustawienie dla tego układu i ponownie uruchamia dokument. |
| Ponownie przetworzyć cały dokument | [Uruchom dokument ponownie](../dashboard/row-actions.md) | Ponownie odczytuje wszystkie pola i tabelę z bieżącymi ustawieniami i zapisanym szkoleniem. |

{% hint style="info" %}
**Zastosuj** nie uruchamia AI ponownie, jeśli prompt i dodatkowe kolumny się nie zmieniły. Także po użyciu **Usuwać** lub ponownym uruchomieniu DocBits może wykorzystać zapisaną odpowiedź AI dla tego dokumentu, jeśli treść, instrukcje i ustawienia są takie same. Tabela może wtedy wyglądać tak samo jak wcześniej.
{% endhint %}

Kroki: [Ponowne wyodrębnianie tabeli AI krok po kroku](ai-instructions.md#re-extract-the-ai-table-step-by-step).


## Ustawienia dla administratorów <a id="settings-for-admins"></a>

Czytaj dalej: [Ustawienia i nadpisania](configuration.md).

### Użyj AI dla poszczególnych kolumn

Czytaj dalej: [Structured Output dla tabel](structured-output.md).

<a id="pick-the-right-column-remap"></a>
<a id="the-three-dots-menu"></a>
<a id="footer-toolbar"></a>

## Zmiana kolumny

Czytaj dalej: [Kolumny i poprawki](columns-and-corrections.md).

<a id="suggest-with-nexus"></a>
<a id="test-apply-save-what-each-button-does"></a>

## Podaj instrukcje dla AI <a id="give-the-ai-instructions"></a>

Czytaj dalej: [Instrukcje AI](ai-instructions.md).


## Sprawdź, co zrobiła AI

Czytaj dalej: [Wyjaśnianie odczytu i rozwiązywanie problemów](explain-extraction.md).


## Praktyczne przykłady

Czytaj dalej: [Wyjaśnianie odczytu i rozwiązywanie problemów](explain-extraction.md).

<a id="suggest-a-rule-to-your-admin"></a>

## Asystent a tabela AI

Czytaj dalej: [Asystent i uprawnienia](assistant-and-permissions.md).


## Kto co może

Czytaj dalej: [Asystent i uprawnienia](assistant-and-permissions.md).

<a id="1-read-the-ai-table"></a>
<a id="2-fix-a-column-and-teach-docbits"></a>
<a id="3-three-typical-problems"></a>
<a id="4-discount-tax-and-zero-quantity-lines"></a>
<a id="5-what-the-ai-already-reads-correctly"></a>
<a id="6-the-assistant-and-who-can-change-what"></a>

## Seria filmów

Czytaj dalej: [Filmy](videos.md#video-series).


## Film dla administratorów: zmiana kolumny

Czytaj dalej: [Filmy](videos.md#admin-column).

## Powiązane strony

* [Tagi i instrukcje AI Table](ai-table-tags.md)
* [Training Line Fields / Table Training](../../../administration-and-setup/setup/document-training/training-line-fields-table-training)
* [Supplier-Specific AI Model](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)
* [Which Extraction Path Was Used?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md)
* [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence)
