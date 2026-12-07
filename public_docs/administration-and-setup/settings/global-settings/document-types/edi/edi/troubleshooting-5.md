---
hidden: true
---

# Rozwiązywanie problemów

DocBits odbiera i odczytuje wiadomości EDI; nie wysyła ich. Problemy wynikają więc z jednego z czterech plików konfiguracyjnych [ustawień EDI](README.md) lub z samej wiadomości. Testuj za pomocą **Dokument przykładowy** i **Uruchom wszystkie kroki**, używając dokumentu, którego dotyczy problem.

| Objaw | Prawdopodobna przyczyna | Co sprawdzić |
| :--- | :--- | :--- |
| Powiązane segmenty (na przykład wiersze nazwy i adresu) nie są grupowane | [Structure Descriptor](edi-structure-descriptor-file-guide/README.md) nie wymienia segmentu lub pętli | Otwórz Structure Descriptor, wybierz dotknięty dokument jako **Dokument przykładowy** i kliknij **Uruchom wszystkie kroki**. |
| Przekształcony XML jest pusty lub brakuje w nim wartości | [Transformacja](edi-transformation-file-guide.md) nie wybiera segmentu zawierającego wartość | Porównaj wyrażenia `select` w XSLT z segmentami swojej wiadomości. |
| Pole lub tabela DocBits jest pusta, choć XML zawiera wartość | XPath w [ścieżkach ekstrakcji](edi-extraction-paths-file-guide.md) nie pasuje do struktury XML | Skopiuj ścieżkę z przekształconego XML własnego dokumentu. |
| Czytelny widok wygląda źle, ale wartości pól są poprawne | Arkusz stylów [Preview](edi-preview-file-guide.md) | Popraw plik PREVIEW. Poprawny podgląd nie dowodzi zapisanego typu dokumentu. |
| Zmiana nie ma efektu | Zmiana jest nadal wersją roboczą albo wersja Custom ma pierwszeństwo przed Default | Sprawdź, która wersja jest oznaczona **Active**, oraz jej Status (Default lub Custom). |
| Nota kredytowa jest wyświetlana jako faktura | Kod typu nie jest zmapowany na typ noty kredytowej | Zobacz [Elektroniczna nota kredytowa jest rozpoznawana jako faktura](../credit-note-recognized-as-invoice.md). |

Jeśli pole jest oznaczone w [mapowaniach EDI](edi-mappings/README.md) jako „not mapped yet”, tabela referencyjna nie zawiera dla niego elementu źródłowego; dodaj go w Transformacji i Ścieżkach ekstrakcji, jeśli Twój partner go przesyła.
