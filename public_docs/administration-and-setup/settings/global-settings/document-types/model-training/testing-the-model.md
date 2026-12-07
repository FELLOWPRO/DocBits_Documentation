# Testowanie modelu

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-pl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-pl-light-20261029.png" alt="Diagram testowania: prześlij niezależny dokument testowy i odczytaj wynik"></picture><figcaption><p>Oceń na podstawie niezależnych dokumentów testowych</p></figcaption></figure>

**Test klasyfikacji** sprawdza, jaki typ dokumentu i jakie pochodzenie DocBits przypisuje dokumentowi. Używaj go po każdym treningu, aby zobaczyć, czy model poprawnie rozpoznaje Twoje dokumenty.

Testuj na dokumentach, które **nie** były użyte do treningu, w przeciwnym razie wynik niewiele mówi o nowych dokumentach.

## Uruchom test

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Szkolenie modelowe** na karcie typu dokumentu, który chcesz przetestować.
2. Kliknij **Test klasyfikacji**.
3. Przeciągnij jeden plik PDF do okna lub wybierz go za pomocą pola przesyłania.
4. Poczekaj na wynik.

<figure><img src="../../../../../.gitbook/assets/site-extra-model-training-overview-pl.png" alt="Strona Train Model z przyciskami Import, Trenuj model i Test klasyfikacji nad listą dokumentów treningowych"><figcaption><p>Przycisk Test klasyfikacji znajduje się obok Trenuj model.</p></figcaption></figure>

## Odczytaj wynik

| Wynik | Znaczenie |
| --- | --- |
| **Status** | **Success**, jeśli znaleziony typ dokumentu jest równy testowanemu typowi dokumentu, w przeciwnym razie **Failed**. |
| **Doc Type** i **Doc Type Score** | Typ dokumentu znaleziony przez DocBits i pewność tego wyniku w procentach. Wyświetlane tylko dla **Success**. |
| **Doc Locale** i **Doc Locale Score** | Pochodzenie (kraj lub język) znalezione przez DocBits i pewność tego wyniku w procentach. Wyświetlane tylko dla **Success**. |

Dla **Failed** DocBits pokazuje tylko plakietkę. Nie pokazuje, jaki typ dokumentu został znaleziony, ani żadnych ocen. Test używa bieżącej klasyfikacji Twojej organizacji, w tym jej reguł klasyfikacji, a nie tylko wytrenowanego modelu.

Pojedynczy udany test nie gwarantuje takiego samego wyniku dla każdego przyszłego dokumentu. Przetestuj kilka dokumentów, w tym od różnych dostawców i o różnych układach, i zanotuj, które nie przechodzą.

## Jeśli testy się nie powodzą

Zaimportuj więcej i bardziej zróżnicowanych próbek niezdanego typu dokumentu, wytrenuj ponownie i powtórz test na tych samych dokumentach. Zob. [Najlepsze praktyki](best-practices.md).
