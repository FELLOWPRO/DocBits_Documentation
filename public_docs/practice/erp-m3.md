# Infor M3 · Konfiguracja i odbiór

Dla ION sprawdź punkt połączenia i oddział docelowy. Dla API porównaj pierwszą odrzuconą pozycję z mapowaniem i odpowiedzią M3.

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **Zakres** — Ustal organizację testową, role i mierzalne kryteria. Sprawdź również odmowę dostępu na zwykłym koncie. [Konfiguracja i odbiór](implementation.md)
2. **Dane podstawowe** — Porównaj dostawcę i pozycję zamówienia z danymi podstawowymi. Przypisz numer, walutę i podatek do pól docelowych. [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **Mapowanie** — `inv-4711` → `PO-45001234` → 3 075,00 PLN · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [Sprawdź fakturę w 5 minut](invoice-check.md)
4. **Test** — Sprawdź przypadek zgodny i rozbieżność. Zapisz wartości oczekiwane, rzeczywiste i zewnętrzne ID. W razie niepowodzenia zatrzymaj proces i przywróć ostatnią zweryfikowaną konfigurację. [Automatyzacja Testów Faktur z DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Przewodnik Diagnostyczny Eksportu M3 API](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

Przed ponowną wysyłką porównaj cel, czas i zewnętrzne ID. [Przepływ Dokumentów](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
