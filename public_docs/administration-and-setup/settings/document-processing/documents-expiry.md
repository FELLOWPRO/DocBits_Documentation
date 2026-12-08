# Wygaśnięcie dokumentów

**Documents Expiry** określa, jak długo DocBits przechowuje Twoje dokumenty. Po wybranym okresie DocBits usuwa dokumenty automatycznie. Ustawienia dotyczą całej organizacji i tylko administratorzy mogą je zmieniać. Użyj ich, aby spełnić własne zasady retencji i wymagania ochrony danych oraz zachować kontrolę nad ilością przechowywanych danych.

{% hint style="warning" %}
Usuwanie odbywa się automatycznie i dotyczy każdego dokumentu starszego niż wybrany okres. Działa też **wstecznie**: po zapisaniu okresu dokumenty, które są już starsze niż ten okres, są usuwane przy następnym uruchomieniu czyszczenia, które następuje w ciągu kilku minut i nie wysyła wcześniejszego ostrzeżenia. W przypadku **Delete document after** dotyczy to również dokumentów, które są jeszcze w trakcie przetwarzania, na przykład w weryfikacji, zatwierdzaniu lub oczekujących na eksport.

Usunięte dokumenty są oznaczane jako usunięte (soft delete). Aplikacja nie oferuje możliwości ich przywrócenia. Uzgodnij okresy z działami, które potrzebują dokumentów, i upewnij się, że wyeksportowana kopia w Twoim ERP lub archiwum jest kompletna, zanim dokumenty wygasną.
{% endhint %}

## Gdzie to znaleźć

**Settings → Document Processing → Documents Expiry**. Strona nosi tytuł **General Document Settings** i zawiera jedną zwijaną kartę, **Documents Expiry**, domyślnie otwartą. Jest dostępna tylko dla administratorów.

Nie ma przycisku **Save**. Zmiana wartości na liście rozwijanej zapisuje ją natychmiast i wyświetla komunikat *Saved Successfully!*.

<figure><img src="../../../.gitbook/assets/documents-expiry-full-20261207-pl.png" alt="Strona Ogólne Ustawienia Dokumentu z kartą Wygaśnięcie dokumentów i jej dwoma ustawieniami: Usuń dokument po (48 godzin) i Usuń ukończony dokument po (4 tygodnie)"><figcaption><p>Dwa ustawienia przechowywania w Wygaśnięciu dokumentów.</p></figcaption></figure>

## Dwa ustawienia

| Ustawienie | Dotyczy |
| --- | --- |
| **Delete document after** | Dokumentów w ogóle, w dowolnym statusie. |
| **Delete finished document after** | Dokumentów zakończonych: tych ze statusem classified, error, export error, e-invoice validation failed lub finished. Dokumenty ze statusem **exported** **nie** są objęte tym ustawieniem. |

Oba okresy liczone są od **przesłania** dokumentu, a nie od ostatniej zmiany ani zakończenia. Oba ustawienia są od siebie niezależne: jeśli ustawiono oba, dokument zakończony jest usuwany, gdy tylko jest starszy niż krótszy z dwóch okresów.

Użyj drugiego ustawienia, jeśli dokumenty zakończone mają być usuwane wcześniej niż dokumenty, które są jeszcze w trakcie przetwarzania. Dla każdego ustawienia wybierz okres z listy rozwijanej:

<figure><img src="../../../.gitbook/assets/documents-expiry-dropdown-20261207-pl.png" alt="Otwarta lista Usuń ukończony dokument po z wpisami (pusty), Domyślny, 48 godzin, 1 tydzień, 2 tygodnie i 4 tygodnie; zaznaczone jest 4 tygodnie"><figcaption><p>Dostępne okresy przechowywania.</p></figcaption></figure>

| Opcja | Znaczenie |
| --- | --- |
| *(puste)* | To ustawienie nie usuwa dokumentów automatycznie. |
| **Default** | To ustawienie nie usuwa dokumentów automatycznie. |
| **48 Hours** | Dokumenty są usuwane po 48 godzinach. |
| **1 Week** | Dokumenty są usuwane po tygodniu. |
| **2 Weeks** | Dokumenty są usuwane po dwóch tygodniach. |
| **4 Weeks** | Dokumenty są usuwane po czterech tygodniach. |

## Na co zwrócić uwagę

* **Eksport to nie retencja.** Pomyślny eksport nie oznacza, że dokument został już usunięty w DocBits. Usunięcie dokumentu w DocBits nie usuwa kopii w Twoim ERP lub archiwum.
* **Kopie zapasowe mają własny harmonogram.** Usunięcie dokumentu w DocBits nie usuwa kopii zapasowych w tym samym momencie. Wygasają one, gdy kończy się okres przechowywania danej kopii zapasowej.
* **Inne dane podlegają innym regułom.** Tymczasowe pliki OCR, logi i kopie zapasowe nie są kontrolowane przez to ustawienie. Strona [Przechowywanie, retencja i usuwanie danych](../../../security/data-storage-and-retention.md) wyjaśnia różnice.
* **Najkrótszy okres to 48 godzin.** Lista rozwijana nie oferuje krótszego okresu.
* **Sprawdź wartości efektywne.** **Default** i opcja pusta same niczego nie usuwają. Wybierz jeden z okresów, jeśli dokumenty mają być usuwane.
* **Najpierw przetestuj.** Najpierw wybierz długi okres i skracaj go dopiero wtedy, gdy masz pewność, że nikt już nie potrzebuje tych dokumentów.
