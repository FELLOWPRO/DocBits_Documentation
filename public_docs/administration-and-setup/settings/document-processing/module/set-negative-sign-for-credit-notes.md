# Ustaw znak ujemny dla not kredytowych

### Przegląd

Ustawienie **Ustaw znak ujemny dla not kredytowych** (Set Negative Sign for Credit Notes) zapewnia, że **noty kredytowe** są zapisywane z **kwotami ujemnymi**. Nota kredytowa cofa lub zwraca część faktury, więc w księgowości jej wartości powinny zmniejszać sumy — czyli być ujemne. Gdy to ustawienie jest włączone, DocBits automatycznie stosuje ten znak ujemny.

Jeśli ustawienie nigdy nie zostało zapisane dla Twojej organizacji, przetwarzanie DocBits traktuje je jako **włączone**. Przełącznik na stronie może jednak nadal być pokazany jako wyłączony, dopóki sam go nie ustawisz. Jeśli obsługa znaku ma znaczenie dla Twojej księgowości, ustaw przełącznik jawnie.

### Co robi to ustawienie?

Gdy typem faktury dokumentu jest **credit note**, DocBits automatycznie zamienia jego kwoty na wartości ujemne podczas przetwarzania. Dotyczy to pól pieniężnych, w tym kwot netto, kwot podatku i sum (np. kwota netto, kwota podatku, łączna kwota podatku, łączna kwota netto i kwota całkowita).

* **Włączone** — Gdy typem faktury dokumentu jest **credit note**, jego kwoty są zamieniane na ujemne (np. `150,00` staje się `-150,00`). Gdy typ faktury zostanie zmieniony z powrotem na **invoice**, DocBits przywraca kwoty dodatnie, więc błędnie sklasyfikowany dokument nie zachowuje nieaktualnych znaków minus.
* **Wyłączone** — Kwoty pozostają dokładnie takie, jakie odczytano z dokumentu, bez zmiany znaku.

{% hint style="info" %}
Reguła dotyczy dokumentów typu Invoice i zależy od wartości pola typu faktury (wartość **credit note** lub **invoice**). Dokumenty bez rozpoznanego typu faktury pozostają niezmienione.
{% endhint %}

### Korzyści

* **Poprawna księgowość**: Noty kredytowe zmniejszają salda, więc wartości ujemne są tym, czego oczekują systemy księgowe i ERP.
* **Brak ręcznej edycji**: Zespół nie musi ręcznie odwracać znaku przy każdej nocie kredytowej.
* **Spójność**: Każda nota kredytowa jest traktowana tak samo w całej organizacji.

### Jak używać

1. Przejdź do **Ustawienia**.
2. Wybierz **Przetwarzanie dokumentów**.
3. Wybierz **Moduł** i otwórz **Document Integration**.
4. Otwórz sekcję **Typ dokumentu**.
5. Znajdź **Ustaw znak ujemny dla not kredytowych** i przełącz suwak.

### Kiedy używać tej funkcji

* **Pozostaw włączone**, jeśli Twój system księgowy lub ERP oczekuje, że noty kredytowe będą przychodzić z kwotami ujemnymi. Ryzyko: ustawienie zmienia księgowane kwoty, więc przed zmianą sprawdź typ faktury swoich dokumentów.
* **Wyłącz** tylko wtedy, gdy system docelowy sam obsługuje znak lub oczekuje, że kwoty not kredytowych pozostaną dodatnie.

## Nieprawidłowy typ dokumentu?

To ustawienie zależy od prawidłowej klasyfikacji not kredytowych. Jeśli eDoc jest zapisywany jako Invoice, najpierw sprawdź transformację, Extraction Paths i późniejsze skrypty. Zanim zmienisz znaki kwot lub ponownie uruchomisz istniejące dokumenty, skorzystaj z [przewodnika rozwiązywania problemów z klasyfikacją](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md).
