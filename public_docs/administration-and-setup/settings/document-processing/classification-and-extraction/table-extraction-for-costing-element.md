# Wyodrębnianie tabel dla elementu kosztowego

Elementy kosztowe to opłaty lub inne kwoty, które pojawiają się jako osobne pozycje w tabeli faktury, na przykład fracht lub opłata za opakowanie, i które chcesz księgować inaczej niż zwykłe artykuły. Jeśli ta funkcja jest włączona i dokument ma wyodrębnione pozycje, DocBits może klasyfikować te pozycje względem elementów kosztowych skonfigurowanych dla organizacji. Osoba weryfikująca może poprawić klasyfikację pozycji w tabeli dokumentu.

## Włącz ustawienie

1. Jako administrator otwórz **Klasyfikacja I Ekstrakcja** w ustawieniach. Jeśli w menu nie ma tej pozycji, otwórz `/settings/classify-extract` w swoim środowisku DocBits.
2. Na karcie **Ogólny** rozwiń sekcję **Ekstrakcja**.
3. Pod listą wymaganych pól włącz opcję **Ekstrakcja tabeli dla elementu kosztowego**.

<figure><img src="../../../../.gitbook/assets/doc-type-charge-0101-pl.png" alt="Przełącznik „Ekstrakcja tabeli dla elementu kosztowego” nad opcją „Automatyczne wyodrębnianie kodu podatkowego”" width="800"><figcaption><p>Górny przełącznik włącza rozpoznawanie elementów kosztowych. W tym przykładzie jest wyłączony.</p></figcaption></figure>

{% hint style="info" %}
Sam przełącznik nie tworzy elementów kosztowych ani wierszy faktury. Najpierw skonfiguruj elementy i zaimportuj wymagane dane. Połączony [przewodnik konfiguracji elementów kosztowych](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) opisuje przykład M3. Pozostałe elementy sterowania ekstrakcją opisuje strona [Klasyfikacja I Ekstrakcja](README.md).
{% endhint %}

## Sprawdź lub popraw pozycję

Otwórz dokument, którego tabela faktury zawiera wyodrębnione pozycje, i sprawdź ikonę elementu kosztowego obok odpowiedniej pozycji. Wybierz ikonę, aby otworzyć dostępne klasyfikacje. Wybierz właściwy skonfigurowany element kosztowy albo wybierz **Uncategorize**, jeśli pozycja jest zwykłym artykułem. Następnie przed zapisaniem dokumentu sprawdź wynikową pozycję i sumy.

Jeśli brakuje ikony lub klasyfikacji, najpierw potwierdź, że dokument ma wyodrębnione pozycje, funkcja jest włączona, a dla organizacji skonfigurowano element kosztowy.
