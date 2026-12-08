# Testowanie modelu

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-pl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-pl-light-20261029.png" alt="Diagram testowania: prześlij niezależny dokument testowy i odczytaj wynik"></picture><figcaption><p>Oceń na podstawie niezależnych dokumentów testowych</p></figcaption></figure>

**Test klasyfikacji** sprawdza, jaki typ dokumentu i jakie pochodzenie DocBits przypisuje dokumentowi. Używaj go po każdym treningu, aby zobaczyć, czy model poprawnie rozpoznaje Twoje dokumenty.

Testuj na dokumentach, które **nie** były użyte do treningu, w przeciwnym razie wynik niewiele mówi o nowych dokumentach.

## Uruchom test

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Szkolenie modelowe** na karcie typu dokumentu, który chcesz przetestować.
2. Kliknij **Test klasyfikacji**.
3. Przeciągnij jeden plik PDF do okna lub wybierz go za pomocą pola przesyłania.
4. Poczekaj na wynik.

<figure><img src="../../../../../.gitbook/assets/model-training-test-success-20261207-pl.png" alt="Okno Test klasyfikacji z przesłanym plikiem invoice-demo.pdf i wynikiem Status Success, Doc Type INVOICE z wynikiem 84 procent, Doc Locale de_DE z wynikiem 100 procent"><figcaption><p>Udany test pokazuje status, typ dokumentu i pochodzenie wraz z ocenami.</p></figcaption></figure>

## Odczytaj wynik

| Wynik | Znaczenie |
| --- | --- |
| **Status** | **Success**, jeśli znaleziony typ dokumentu jest równy testowanemu typowi dokumentu, w przeciwnym razie **Failed**. |
| **Doc Type** i **Doc Type Score** | Typ dokumentu znaleziony przez DocBits i pewność tego wyniku w procentach. Wyświetlane tylko dla **Success**. |
| **Doc Locale** i **Doc Locale Score** | Pochodzenie (kraj lub język) znalezione przez DocBits i pewność tego wyniku w procentach. Wyświetlane tylko dla **Success**. |

Dla **Failed** DocBits pokazuje tylko plakietkę. Nie pokazuje, jaki typ dokumentu został znaleziony, ani żadnych ocen. Test używa bieżącej klasyfikacji Twojej organizacji, w tym jej reguł klasyfikacji, a nie tylko wytrenowanego modelu.

<figure><img src="../../../../../.gitbook/assets/model-training-test-failed-20261207-pl.png" alt="Okno Test klasyfikacji z przesłanym plikiem recipe-demo.pdf i tylko czerwoną plakietką Failed przy Status, bez typu dokumentu i ocen"><figcaption><p>Nieudany test pokazuje tylko plakietkę <strong>Failed</strong>.</p></figcaption></figure>

Pojedynczy udany test nie gwarantuje takiego samego wyniku dla każdego przyszłego dokumentu. Przetestuj kilka dokumentów, w tym od różnych dostawców i o różnych układach, i zanotuj, które nie przechodzą.

## Jeśli testy się nie powodzą

Zaimportuj więcej i bardziej zróżnicowanych próbek niezdanego typu dokumentu, wytrenuj ponownie i powtórz test na tych samych dokumentach. Zob. [Najlepsze praktyki](best-practices.md).
