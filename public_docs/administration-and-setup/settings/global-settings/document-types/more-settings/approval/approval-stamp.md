# Pieczęć zatwierdzenia

Pieczęć zatwierdzenia oznacza dokument jako zatwierdzony. Gdy opcja jest włączona i recenzent zatwierdzi dokument, DocBits umieszcza na stronie dokumentu pieczęć z imieniem i nazwiskiem zatwierdzającego oraz datą i godziną zatwierdzenia. Każdy, kto otworzy dokument lub plik PDF dokumentu tworzony przez Twój proces, widzi, kto go zwolnił i kiedy, bez otwierania historii zatwierdzeń.

Pieczęć jest dodawana raz na dokument: jeśli dokument ma już pieczęć zatwierdzenia, kolejne zatwierdzenie nie dodaje drugiej. To opcjonalny dodatek do [procesu zatwierdzania](README.md), niezależny od **Drugie zatwierdzenie** i [Historia zatwierdzeń](approval-history.md); włączenie jednego nie włącza pozostałych.

## Włącz pieczęć

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Na karcie typu dokumentu, na przykład **Faktura**, wybierz **ikonę zębatki**, aby otworzyć **Więcej ustawień**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-document-type-card-pl-20261031.png" alt="Karta typu dokumentu Faktura z ikoną zębatki otwierającą Więcej ustawień"><figcaption><p>Ikona zębatki na karcie typu dokumentu otwiera Więcej ustawień.</p></figcaption></figure>

3. Rozwiń **Zatwierdzenie i odrzucenie** i włącz **Pieczęć zatwierdzenia**. Przełącznik znajduje się obok **Zatwierdź przed eksportem**, **Drugie zatwierdzenie** i **Historia zatwierdzeń**. Ustawienie jest zapisywane od razu po zmianie przełącznika i dotyczy tylko tego typu dokumentu.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-approval-stamp-panel-pl-20261031.png" alt="Karta Zatwierdzenie i odrzucenie z przełącznikiem Pieczęć zatwierdzenia obok pozostałych opcji zatwierdzania"><figcaption><p>Karta Zatwierdzenie i odrzucenie. Pieczęć zatwierdzenia jest tu pokazana jako wyłączona.</p></figcaption></figure>

Pieczęć jest umieszczana przy zatwierdzeniu dokumentu, więc pojawia się tylko dla dokumentów, które przechodzą przez krok zatwierdzania.

## Co sprawdzić

* Zatwierdź dokument testowy tego typu uprawnionym kontem, otwórz go ponownie i sprawdź, czy pieczęć pokazuje oczekiwane imię i nazwisko oraz datę.
* Jeśli Twój proces pobiera lub eksportuje dokument jako PDF, sprawdź też ten plik, ponieważ od używanego przez proces pliku PDF zależy, czy pieczęć jest tam widoczna.
* Jeśli pieczęci brakuje, sprawdź typ dokumentu, status zatwierdzenia dokumentu i przełącznik.

{% hint style="info" %}
Pieczęć zawiera imię i nazwisko zatwierdzającego użytkownika. Weź to pod uwagę, zanim udostępnisz zatwierdzone dokumenty osobom z zewnątrz.
{% endhint %}
