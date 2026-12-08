# Import przykładowych dokumentów do trenowania modelu

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-pl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-pl-light-20261029.png" alt="Diagram kroków importu: przygotuj dokumenty PDF, wybierz format, zaimportuj je na listę treningową"></picture><figcaption><p>Przygotuj, importuj i sprawdzaj przykładowe dokumenty</p></figcaption></figure>

Import dodaje dokumenty przykładowe do listy treningowej typu dokumentu. Zaimportowane próbki są używane przez **Trenuj model** razem z przykładami treningowymi, które DocBits zbiera automatycznie z Twoich przetworzonych dokumentów.

## Przygotuj dokumenty

* Używaj plików PDF. Inne typy plików są odrzucane z komunikatem, że można przesyłać tylko pliki PDF.
* Wybieraj dokumenty reprezentujące układy, języki i dostawców, których przetwarzasz. Kilka różnych przykładów jest lepszych niż wiele kopii tego samego układu.
* Usuń duplikaty. Dokument, który już jest na liście, jest odrzucany jako „already uploaded”.
* Trzymaj dokumenty do testów osobno od dokumentów treningowych. Zob. [Testowanie modelu](testing-the-model.md).

## Zaimportuj dokumenty

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Szkolenie modelowe** na karcie typu dokumentu.
2. Kliknij **Import**. Otworzy się okno **Program do przesyłania dokumentów**.
3. Wybierz w polu **Format kwoty i daty** wartość pasującą do plików. Jest on zapisywany jako pochodzenie próbki, czyli to, czego DocBits uczy się o pochodzeniu Twoich dokumentów. Na przykład `1.234,56` i `1,234.56` używają różnych separatorów, a `05/06/2026` jest odczytywane zgodnie z wybranym formatem.
4. Przeciągnij pliki PDF do okna lub wybierz je za pomocą pola **Prześlij**.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207-pl.png" alt="Okno Program do przesyłania dokumentów otwarte ze strony Trenuj Model z wybraną wartością Poland w polu Format kwoty i daty, obszarem Przeciągnij i upuść plik(i) tutaj oraz polem Prześlij; nie wybrano plików"><figcaption><p>Okno <strong>Program do przesyłania dokumentów</strong> z wybranym formatem: najpierw wybierz format kwoty i daty, a następnie pliki.</p></figcaption></figure>

Po przesłaniu dokumenty pojawiają się na liście treningowej. Jeśli przesłanie zostanie odrzucone, komunikat podaje powód (zły typ pliku lub już przesłany).

## Następny krok

Gdy lista zawiera wystarczająco dużo zróżnicowanych dokumentów, kliknij **Trenuj model** na stronie [Trenowanie modelu](README.md). Nie ma ustalonej minimalnej liczby dokumentów. Trening dotyczy całej Twojej organizacji, a nie tylko tego typu dokumentu.
