# Rozwiązywanie problemów

## Rozwiązywanie typowych problemów

### Pola nie pasują do zeskanowanych dokumentów:

* Porównaj układ z przykładowym dokumentem: otwórz układ w **Layout Builder** i użyj **Dokument** nad obszarem roboczym, aby pokazać zeskanowany dokument obok pól.
* Sprawdź, czy pole widoczne na obszarze roboczym jest tym, o które Ci chodzi. Zaznacz je i odczytaj szarą **Field Name** w panelu **Właściwości** — dwa pola mogą mieć podobne etykiety, a przechwytywana jest nazwa techniczna.
* Sprawdź, czy pole jest umieszczone tam, gdzie ludzie tego oczekują. **Struktura** pokazuje układ jako drzewo w kolejności, w jakiej występuje w dokumencie; zaznacz tam wiersz, aby zaznaczyć ten sam element na obszarze roboczym, a przeciągaj grupy i pola na obszarze roboczym, aby zmienić ich kolejność.
* Jeśli pola brakuje na ekranie, otwórz **Pola**, przełącz filtr na **Unused** i przeciągnij pole do grupy, do której należy.

### Pole nie może być wprowadzone lub nie jest widoczne w dokumencie:

* Zaznacz pole i sprawdź jego **Właściwości**: **Readonly** zachowuje pole widoczne, ale nieedytowalne, a **Hidden** wyklucza je z układu. Oba są ustawiane dla układu, więc to samo pole może zachowywać się inaczej na ekranach walidacji, zatwierdzania, odrzucania i przeglądu.
* **Element width** decyduje, ile wiersza zajmuje pole — 25, 33, 50, 66, 75 lub 100 procent szerokości.

### Dane nie są wyodrębniane poprawnie:

* Layout Builder decyduje tylko o tym, które pola są pokazywane i w jakiej kolejności. Ekstrakcję, OCR i dopasowanie konfiguruje się w samym polu: przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, znajdź typ dokumentu i wybierz **Pola**.
* Sprawdź jakość przechwytywania na przykładowym dokumencie w podglądzie **Dokument**, zanim zmienisz układ — pole przechwycone tam błędnie to problem ustawień pola lub modelu, a nie układu.

### Wadliwa walidacja danych:

* Reguły walidacji nie są częścią układu. Sprawdź je w ustawieniach **Validation Rules** typu dokumentu oraz w ustawieniach **Pola** danego pola.
* W układzie **Readonly**, **Hidden** i **Label** zmieniają tylko to, co widzi użytkownik; nie mogą sprawić, że wartość będzie prawidłowa lub nieprawidłowa.

### Układu nie można zapisać:

* Okno dialogowe wymienia, co jest nie tak: układ nie ma nazwy, pole jest użyte dwukrotnie, grupa jest pusta albo pole nie istnieje już w ustawieniach pól typu dokumentu. Wybierz wpis, aby przejść do elementu i go poprawić. Dla brakujących pól **Remove missing fields (and save)** usuwa dotknięte elementy i zapisuje; następnie umieść pole ponownie pod jego nową nazwą. Zob. [Zapisywanie i stosowanie zmian](save-and-apply-changes.md).
* **Save** jest wyszarzone, dopóki nic się nie zmieniło. Układ **System default** w ogóle nie ma przycisku **Save** — najpierw go sklonuj.

### Zmiana układu nie dociera do dokumentów:

* Wybierz **Zapisz** w nagłówku Layout Builder — układ jest przechowywany dopiero po zapisaniu.
* Każdy ekran ma własne układy i własne reguły: karty **Field Validation**, **Approval**, **Reject** i **Review** zawierają osobne układy, więc reguła na ekranie zatwierdzania nigdy nie zmienia ekranu walidacji.
* Sprawdź, czy dokument rzeczywiście otrzymuje ten układ. Otwórz **Selection rules** dla ekranu i spójrz na regułę pasującą do pochodzenia dokumentu — reguły są oceniane według priorytetu, a wygrywa pierwsze dopasowanie. Wiersz **FALLBACK** to układ używany, gdy żadna reguła nie pasuje.
* Układ **System default** można przeglądać, ale nie zmieniać. Wybierz **Clone** na jego karcie, edytuj kopię i skieruj na nią regułę wyboru.

### Układy dokumentów są mylące lub nieefektywne:

* Grupuj powiązane pola zamiast wymieniać wszystko w jednym bloku i umieszczaj pola, których ludzie potrzebują najpierw, na początku każdej grupy.
* Utrzymuj pola, które do siebie należą, obok siebie za pomocą **Element width** i użyj **Tab index**, aby ustawić kolejność, w jakiej klawiatura przechodzi po polach.
* Użyj widoku **Tabela** na obszarze roboczym dla pozycji — długą tabelę pozycji łatwiej czytać, gdy ważne kolumny są na początku.
