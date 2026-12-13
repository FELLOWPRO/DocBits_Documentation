# SAP · Konfiguracja i odbiór

Ustal jednostkę gospodarczą, dostawcę, kod podatku i referencję zewnętrzną. Poproś zespół SAP o potwierdzenie referencji w systemie testowym.

Potwierdź interfejs i wymagane pola z zespołem SAP. Test nie zakłada konkretnego łącznika.

1. **Zakres** — Ustal organizację testową, role i mierzalne kryteria. Sprawdź również odmowę dostępu na zwykłym koncie. [Konfiguracja i odbiór](implementation.md)
2. **Dane podstawowe** — Porównaj dostawcę i pozycję zamówienia z danymi podstawowymi. Przypisz numer, walutę i podatek do pól docelowych. [Zaplanuj integrację API DocBits](../advanced-functions-and-tools/api-integration/README.md)
3. **Mapowanie** — `inv-4711` → `PO-45001234` → 3 075,00 PLN · [Zaplanuj integrację API DocBits](../advanced-functions-and-tools/api-integration/README.md) · [Sprawdź fakturę w 5 minut](invoice-check.md)
4. **Test** — Sprawdź przypadek zgodny i rozbieżność. Zapisz wartości oczekiwane, rzeczywiste i zewnętrzne ID. W razie niepowodzenia zatrzymaj proces i przywróć ostatnią zweryfikowaną konfigurację. [Import i eksport danych przez API DocBits](../advanced-functions-and-tools/api-integration/import-and-export.md) · [Diagnostyka według objawów](diagnosis.md)

Przed ponowną wysyłką porównaj cel, czas i zewnętrzne ID. [Przepływ Dokumentów](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
