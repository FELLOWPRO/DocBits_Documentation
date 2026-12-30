# Settings Assistant: co potrafi czat

Czat [Settings Assistant](README.md) odpowiada na pytania o Twoje ustawienia, ostrzega, gdy import przestaje działać, i, po Twoim potwierdzeniu, zmienia za Ciebie ustawienie. Oszczędza szukania w menu Settings, gdy wiesz, **co** chcesz osiągnąć, ale nie wiesz, **gdzie** jest ustawienie, albo gdy zastanawiasz się, **dlaczego** coś się nie dzieje.

{% hint style="warning" %}
Asystent może zmieniać ustawienia Twojej działającej organizacji, w tym wyłączać typy dokumentów oraz usuwać pole lub połączenie importu. Nigdy nie zmienia niczego samodzielnie: zawsze najpierw widzisz podgląd i potwierdzasz. Czytaj podgląd uważnie, zwłaszcza wartości **current → proposed**. Zobacz [Bezpieczna zmiana ustawień](#bezpieczna-zmiana-ustawien).
{% endhint %}

## Co potrafi

| Chcesz… | Przykład | Co otrzymujesz |
|---|---|---|
| Znaleźć ustawienie | „Gdzie znajdę ustawienia importu e-mail?" | Ścieżkę (na przykład Settings / Import) i przycisk **Open setting**, który przechodzi do ustawienia i je podświetla |
| Zrozumieć ustawienie | „Jak włączyć wykrywanie kodów kreskowych?" | Krótkie wyjaśnienie każdego pasującego ustawienia: kiedy je włączyć, a kiedy zostawić wyłączone |
| Sprawdzić swoją konfigurację | „Dlaczego PO matching nie jest aktywny?" | Bieżącą wartość każdego powiązanego ustawienia w Twojej organizacji (**Current: On** lub **Current: Off**) i które z nich Cię blokuje |
| Wykryć zepsuty import | Czerwona karta u góry panelu | Która skrzynka lub które połączenie FTP zawodzi, jak często i prawdopodobną przyczynę |
| Bezpiecznie zmienić ustawienie | **Switch off** przy niedziałającej skrzynce na karcie ustalenia | Podgląd zmiany. Nic nie jest zapisywane, dopóki nie potwierdzisz. |
| Poznać stronę | **Watch video explanation** | Krótki film o stronie, na której jesteś (tylko wybrane strony) |

## Zadawanie pytań

Wpisz pytanie w polu na dole („Ask a question about your settings…") i naciśnij **Enter**. Asystent pokazuje, co robi („Reading configuration…", „Searching documentation…", „Writing answer…"), a w każdej chwili możesz go zatrzymać przyciskiem **Stop**.

Gdy otwierasz panel na stronie ustawień, wita Cię w kontekście **tej strony** i proponuje trzy pasujące pytania. Kliknij pytanie, a zostanie wysłane od razu. W trakcie rozmowy na dole pozostaje znacznik **Help with this page**, który pyta „What can I configure on this page?".

| Strona | Przykładowe pytania |
|---|---|
| Company Information | „Jak zmienić adres naszej firmy?", „Gdzie wgrać nasze logo?", „Które domeny są zarejestrowane dla naszej organizacji?" |
| Import | „Czy import e-mail jest u nas aktywny?", „Na jaki adres e-mail wysyłamy dokumenty?", „Jak skonfigurować import FTP lub SFTP?" |
| Classify & Extract | „Który model AI jest używany do ekstrakcji?", „Czy dzielenie dokumentów według kodów kreskowych jest u nas aktywne?", „Czy mogę użyć innego modelu AI dla jednego dostawcy?" |
| Users | „Jak zaprosić nowego użytkownika?", „Jak nadać użytkownikowi prawa administratora?", „Jak dezaktywować użytkownika?" |
| Przegląd Settings | „Jak włączyć wykrywanie kodów kreskowych?", „Dlaczego PO matching nie jest aktywny?", „Gdzie znajdę ustawienia importu e-mail?" |

### Wybór eksperta

Przycisk obok pola pytania pokazuje **Automatic**, dopóki nie wybierzesz eksperta. Kliknij go, aby otworzyć **Choose an expert**:

| Ekspert | Obejmuje |
|---|---|
| Automatic | Na podstawie pytania |
| DocBits Table Expert | Wiersze, kolumny i trenowanie |
| PO-Matching | Zamówienia zakupu i przyjęcia |
| Export | Błędy, mapowanie i Infor IDM |
| Touchless & readiness | Ograniczanie kroków ręcznych |
| Rules & scripts | Projektowanie i testowanie walidacji |
| Document types & fields | Rozpoznawanie, układ i pola wymagane |

Wybierz eksperta, gdy znasz już obszar swojego pytania; z **Automatic** asystent decyduje na podstawie pytania. Gdy ekspert jest wybrany, a rozmowa jest pusta, panel oferuje jedno sugerowane pytanie dla tego eksperta. Ekspert pozostaje wybrany dla wysyłanych pytań, dopóki nie przełączysz z powrotem na **Automatic** lub nie rozpoczniesz nowej rozmowy. Gdy trwa generowanie odpowiedzi, selektor jest niedostępny.

### Przykład: znajdowanie ustawienia

Pytasz **„Jak zmienić adres naszej firmy?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address-pl.png" alt="Asystent odpowiada ścieżką do adresu firmy i przyciskiem Open setting"><figcaption><p>Odpowiedź wskazuje miejsce; karta podaje dokładną ścieżkę i przycisk <strong>Open setting</strong>.</p></figcaption></figure>

Kliknij **Open setting**: DocBits otwiera stronę, przewija do ustawienia i podświetla je na kilka sekund.

### Przykład: zrozumienie ustawienia o kilku nazwach

Pytasz **„Jak włączyć wykrywanie kodów kreskowych?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode-pl.png" alt="Asystent wyjaśnia trzy ustawienia kodów kreskowych i kiedy włączyć każde z nich"><figcaption><p>Gdy słowo pasuje do kilku ustawień, asystent wymienia każde z nich z <strong>Enable when</strong> i <strong>Leave off when</strong>.</p></figcaption></figure>

„Wykrywanie kodów kreskowych" może oznaczać trzy różne ustawienia, więc asystent pyta _Did you mean: QR Code Extraction, Barcode Assignment, or Split Document on Barcode?_ i wyjaśnia każde z nich:

* **QR Code Extraction**: automatycznie odczytuje obsługiwane kody kreskowe i kody QR podczas przetwarzania. Włącz je, gdy Twoje dokumenty zawierają przydatne kody.
* **Barcode Assignment**: pozwala recenzentowi ręcznie przypisywać zdekodowane wartości kodów kreskowych do pól podczas walidacji. Wymaga, aby ekstrakcja najpierw wykryła kod, i nie sprawia, że przetwarzanie jest touchless.
* **Split Document on Barcode**: dzieli jeden przesłany plik na osobne dokumenty na stronach separujących. Używaj go tylko wtedy, gdy kody separujące są niezawodne.

### Przykład: ustalenie, dlaczego coś się nie dzieje

Pytasz **„Dlaczego PO matching nie jest aktywny?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching-pl.png" alt="Asystent pokazuje bieżącą wartość każdego ustawienia PO matching"><figcaption><p>Przy pytaniu „dlaczego" asystent odczytuje Twoją konfigurację i pokazuje każde ustawienie z jego wartością <strong>Current</strong>.</p></figcaption></figure>

W tym przykładzie PO Matching jest **On** dla wszystkich czterech typów dokumentów, a ustawienie **Auto export if PO matched 100%** jest **Off**, więc automatyczne dopasowanie i eksport nie działają. Każda karta pokazuje **Current: On / Off** i przycisk **Open setting**, więc możesz to od razu poprawić. Zasady dopasowania i tolerancje opisuje [Reguły dopasowania zamówień zakupu](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). Aby zobaczyć, dlaczego dokumenty dostawcy się nie dopasowują, otwórz [Touchless Intelligence: diagnoza PO Matching](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Przykład: niestandardowe reguły walidacji

Na **Settings → Document Types → Custom Validation Rules** panel sugeruje pytania dla tej strony, takie jak **Which validation rules exist for this document type?** i **What happens when a validation rule fails?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules-pl.png" alt="Strona Custom Validation Rules z listą reguł pośrodku i Settings Assistant z trzema sugerowanymi pytaniami po prawej"><figcaption><p>Strona <strong>Custom Validation Rules</strong> z asystentem po prawej.</p></figcaption></figure>

Użyj asystenta tutaj, aby znaleźć właściwe ustawienie i dowiedzieć się, co robi reguła. Aby utworzyć lub zmienić regułę, pracuj na samej stronie: zobacz [Niestandardowe reguły walidacji](../global-settings/document-types/custom-validation-rules.md) i [Duplikowanie niestandardowej reguły walidacji](../global-settings/document-types/duplicate-a-custom-validation-rule.md). Nie myl **Custom Validation Rules** (reguły dla pól typu dokumentu) z **E-Invoice Validation** (kontrola plików XRechnung, ZUGFeRD i Factur-X).

### Linki i zrzuty ekranu w odpowiedziach

* Odpowiedzi mogą zawierać linki **View documentation**. Prowadzą wyłącznie do docs.docbits.com i otwierają się w nowej karcie. Pojawiają się, gdy wyszukiwanie dokumentacji jest dostępne w Twoim środowisku.
* Odpowiedzi mogą pokazywać **zrzuty ekranu** z dokumentacji. Kliknij miniaturę, aby ją powiększyć.
* **Copy answer** (mała ikona kopiowania obok odpowiedzi) kopiuje tekst.

Jeśli pytanie wykracza poza obszar ustawień albo asystent nie znajduje nic na ten temat w posiadanych informacjach o DocBits, mówi o tym (_I can't find anything about … in the DocBits information available here_) i linkuje do najbliższej strony. Nie zgaduje.

## Ustalenia: asystent Cię ostrzega

Gdy coś w Twojej konfiguracji przestało działać, u góry panelu pojawia się **czerwona karta**. Nie musisz pytać. Asystent sprawdza ponownie za każdym razem, gdy otwierasz panel i gdy wracasz do karty przeglądarki.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded-pl.png" alt="Rozwinięta karta ustalenia pokazująca jedną skrzynkę wyłączoną po trzech nieudanych próbach"><figcaption><p>Rozwinięte ustalenie: skrzynka, jej stan (<strong>Switched off</strong>), liczba nieudanych prób i powód.</p></figcaption></figure>

Obecnie są dwie kontrole:

| Kontrola | Tytuł karty | Co liczy |
|---|---|---|
| Import e-mail | „Email import: 1 mailbox affected" | Skrzynki z nieudanymi logowaniami |
| Import FTP | „FTP import: 2 connections affected" | Połączenia z nieudanymi próbami połączenia lub logowania |

Każda karta ma trzy przyciski:

* **Show errors** (potem **Hide**) wymienia do dziesięciu dotkniętych skrzynek lub połączeń ze stanem (**Switched off** lub **Retrying**), liczbą nieudanych prób i powodem.
* **Open import settings** otwiera **Settings → Import**.
* **Help me fix this** rozpoczyna czat, w którym asystent przeprowadza Cię przez powód.

Linia podsumowania mówi, jak poważna jest sytuacja: _Switched off: nothing is being imported from here._ oznacza, że nic nie dociera; _Still being retried, but imports are probably failing._ oznacza, że DocBits nadal próbuje, ale logowanie nie działa; mieszanka obu jest pokazywana na przykład jako _1 switched off, 2 still being retried._

### Powody, które możesz zobaczyć

| Wyświetlany powód | Co zrobić |
|---|---|
| Logowanie zablokowane przez politykę (na przykład wyłączone uwierzytelnianie podstawowe albo wymagane hasło aplikacji/MFA) | Poproś administratora poczty o hasło aplikacji lub przełącz skrzynkę na nowoczesne uwierzytelnianie |
| Logowanie odrzucone (sprawdź nazwę użytkownika i hasło) | Hasło się zmieniło. Wpisz nowe w ustawieniach importu |
| Nie znaleziono skrzynki lub ścieżki | Skrzynka została zmieniona lub usunięta. Sprawdź adres lub folder |
| Serwer nieosiągalny | Sprawdź nazwę serwera i swoją zaporę |
| Przekroczono czas połączenia | Serwer jest wolny lub zablokowany. Spróbuj ponownie później |
| Połączenie certyfikatu lub TLS nie powiodło się | Sprawdź ustawienie szyfrowania i certyfikat serwera |
| Nie udało się ustalić powodu | Otwórz ustawienia importu i przetestuj połączenie |

### Wyłączanie lub usuwanie niedziałającego połączenia

W rozwiniętym wierszu możesz użyć **Switch off** (pokazywane tylko, gdy połączenie jest włączone) lub **Delete**. Oba najpierw proszą o potwierdzenie. Po **Switch off** pojawia się linia wyniku z przyciskiem **Undo**. **Delete jest trwałe**: _It is removed permanently and cannot be undone_, a linia wyniku nie ma **Undo**. Jeśli ktoś inny zmienił w międzyczasie skrzynkę, zobaczysz _This mailbox was changed in the meantime. Please check it and try again._ i nic nie zostanie zmienione.

## Bezpieczna zmiana ustawień

Asystent nigdy nie zmienia niczego samodzielnie. Każda zmiana przebiega według tych samych kroków:

1. **Podgląd**: widzisz ustawienie, jego zakres (**Organization**) oraz wartość **current → proposed**. Nic nie jest jeszcze zapisane.
2. **Twoje potwierdzenie**: klikasz **Confirm** (lub **Yes**). Może to zrobić tylko administrator organizacji.
3. **Linia wyniku**: czat pokazuje **Changed: (ustawienie) → (wartość)**.
4. **Undo**: tam, gdzie zmianę można cofnąć, przycisk z odliczaniem (na przykład „14 min left") pozwala ją wycofać w ciągu 15 minut. Zmiana jest też zapisywana w dzienniku.

Jeśli wartość zmieniła się od chwili otwarcia okna, zobaczysz _This setting changed since you opened this dialog. Preview it again._ i nic nie zostanie zastosowane.

**Przykład (poglądowy).** Karta rekomendacji dla **Auto export if PO matched 100%** pokazuje przycisk **Apply** obok **Open setting**. Klikasz **Apply**; okno **Apply this change?** pokazuje _Current: Off → Proposed: On_; klikasz **Confirm**; pojawia się **Setting updated.** z przyciskiem **Undo**. Karty bez przycisku **Apply** służą tylko do nawigacji: użyj **Open setting** i zmień wartość samodzielnie.

### Co asystent może zmienić

| Zmiana | Przykładowe polecenie (poglądowe) |
|---|---|
| Pojedyncze ustawienie organizacji (**Apply** przy rekomendacji) | „Włącz automatyczne dopasowanie PO i eksport" |
| Włączenie lub wyłączenie typów dokumentów | „Dezaktywuj typ dokumentu Delivery Note" |
| Zmiana nazwy grupy dostępu | „Zmień nazwę grupy Buyers na Purchasing" |
| Tryb wyszukiwania pola lookup (Auto lub Manual) | „Szukaj dostawców ręcznie zamiast automatycznie" |
| Usunięcie pola | „Usuń pole Cost Center" |
| Utworzenie nieaktywnej reguły walidacji z katalogu | Otwórz **Custom Validation Rules** i opisz kontrolę |
| Utworzenie nieaktywnej reguły transformacji | „Utwórz regułę, która usuwa myślniki z numeru VAT dostawcy" |
| Wyłączenie lub usunięcie połączenia importu | Użyj przycisków na karcie ustalenia |

Wyłączenie typu dokumentu, usunięcie pola i usunięcie połączenia importu wpływają na bieżące przetwarzanie. Sprawdź podgląd dwa razy. Usunięcia połączenia importu nie można cofnąć, a przy pozostałych zmianach nie zakładaj, że oferowane jest **Undo**.

### Szkice reguł

Jeśli poprosisz o **regułę transformacji**, asystent najpierw pokazuje **Rule preview**: nazwę reguły i zwykłe zdanie („Remove dashes from the supplier VAT number"), cel (pole nagłówka, kolumna tabeli, wiersze tabeli, atrybut dokumentu) oraz test na dokumentach przykładowych, na przykład **Applies to 4 of 5 samples** (liczby są przykładem), przy czym każdy dokument jest oznaczony jako **Applies**, **Does not apply** lub **Applies, no change**.

Przyciskiem **Create rule** zapisujesz regułę. Reguła jest tworzona jako **nieaktywna**: aktywujesz ją sam po sprawdzeniu. Utworzenie można cofnąć przez 15 minut; potem usuń regułę na liście reguł.

## Przewodniki krok po kroku

Przy większych zadaniach asystent prowadzi Cię krok po kroku:

* [Ratowanie nieudanych eksportów](rescue-failed-exports.md): `/export`
* [Go-live krok po kroku](go-live-step-by-step.md): `/golive`
* [Ulepszanie dostawcy](improve-a-supplier.md): `/suppliers`
* [Przenoszenie ustawień do innej organizacji](bring-settings-to-another-organisation.md): `/transport`
* [Dlaczego nie mogę zobaczyć lub zmienić dokumentu?](ask-for-document-access.md): dla wszystkich użytkowników, na pulpicie i w dokumencie

## Wyjaśnienia wideo

Na wybranych stronach (obecnie **Layouts**, **Users** i **Sub-Organizations**) asystent oferuje **Watch video explanation**. Film odtwarza się w panelu, ma napisy i transkrypcję (**Show transcript**) oraz używa Twojego języka, gdy istnieje taka wersja.

## Limity i komunikaty

Pytanie może mieć do 4000 znaków, rozmowa zachowuje w przeglądarce ostatnie 50 tur, a przez asystenta można utworzyć najwyżej 10 reguł na godzinę.

| Komunikat | Znaczenie |
|---|---|
| Too many requests. Please wait a moment. | Wysłano wiele pytań w krótkim czasie. **Retry** staje się aktywne po krótkim oczekiwaniu. |
| Available to administrators only. | Twoje konto nie jest administratorem organizacji. |
| The assistant is temporarily unavailable. | Spróbuj ponownie za kilka minut. |
| The assistant is taking too long to respond. | Odpowiedź nie rozpoczęła się na czas. Kliknij **Retry**. |
| Something went wrong. Please try again. | Błąd ogólny. **Error ID** można skopiować dla pomocy technicznej. |
| The assistant is being set up | Funkcja nie jest jeszcze dostępna w Twoim środowisku. |
| You've switched organizations — this response no longer applies here. | Zmieniono organizację, gdy była otwarta odpowiedź lub zmiana. |

## Wskazówki

* Pytaj o **jedną rzecz naraz**. „Gdzie jest import e-mail i czy jest włączony?" działa lepiej jako dwa pytania.
* Powiedz, **co chcesz osiągnąć**, a nie podawaj nazwy ustawienia. „Chcę, aby faktury były eksportowane bez przeglądania przez kogokolwiek" znajdzie właściwe ustawienia.
* Nie masz pewności? Użyj **Open setting** i spójrz na stronę.

## Powiązane strony

* [Settings Assistant](README.md)
* [Panel Analityczny](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**Jak sprawdzić proponowaną zmianę?** · [Obsługa i przekazanie](../../../practice/50-cases.md#set-9) · [Administrator organizacji · zmiana odczytu kodów QR](../../../practice/50-cases.md#chat-5)
