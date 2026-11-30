# Wyodrębnianie tabel dla elementu kosztowego

Elementy kosztowe to opłaty lub inne kwoty przedstawione jako pozycje tabeli faktury. Jeśli ta funkcja jest włączona i dokument ma wyodrębnione pozycje, DocBits może klasyfikować te pozycje względem elementów kosztowych skonfigurowanych dla organizacji. Osoba weryfikująca może poprawić klasyfikację pozycji w tabeli dokumentu.

## Włącz ustawienie

1. Otwórz **Settings → Document Types** i wybierz **Classification and Extraction** pod pozycją **Document Types**.
2. Pozostań na **General** i rozwiń **Extraction**.
3. Znajdź **Table extraction for costing element** poniżej pól wymaganych do wyodrębniania tabel. Administrator może włączyć ten przełącznik dla organizacji.

<figure><img src="../../../../.gitbook/assets/costing-table-extraction-setting-en.png" alt="The Extraction section of the Classification and Extraction settings with the switches Table Extraction, AI Table extraction, Use Table Extraction Vision, Use Structured Extraction, Table extraction for costing element, Auto extract tax code, Save extraction rules, Extract hidden fields and the AI model selector"><figcaption><p>Przełącznik <strong>Table extraction for costing element</strong> znajduje się między <strong>Use Structured Extraction (AI)</strong> a <strong>Auto extract tax code</strong>. W organizacji używanej na potrzeby tego przewodnika jest wyłączony.</p></figcaption></figure>

{% hint style="info" %}
Sam przełącznik nie tworzy elementów kosztowych ani wierszy faktury. Najpierw skonfiguruj elementy i zaimportuj wymagane dane. Połączony [przewodnik konfiguracji elementów kosztowych](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) opisuje przykład M3. Pozostałe elementy sterowania ekstrakcją opisuje strona [Classification and Extraction](README.md).
{% endhint %}

## Sprawdź lub popraw pozycję

Otwórz dokument, którego tabela faktury zawiera wyodrębnione pozycje, i sprawdź ikonę elementu kosztowego obok odpowiedniej pozycji. Wybierz ikonę, aby otworzyć dostępne klasyfikacje. Wybierz właściwy skonfigurowany element kosztowy albo wybierz **Uncategorize**, jeśli pozycja jest zwykłym artykułem. Następnie przed zapisaniem dokumentu sprawdź wynikową pozycję i sumy.

Jeśli brakuje ikony lub klasyfikacji, najpierw potwierdź, że dokument ma wyodrębnione pozycje, funkcja jest włączona, a dla organizacji skonfigurowano element kosztowy.
