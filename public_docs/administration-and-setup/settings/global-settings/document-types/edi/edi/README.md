# Ustawienia EDI

Electronic Data Interchange (EDI) to zautomatyzowana wymiana dokumentów handlowych, takich jak zamówienia, potwierdzenia zamówień, awizo wysyłki i faktury, między firmami. W DocBits ustawienia EDI określają, jak przychodząca wiadomość EDI (na przykład faktura X12 810 lub zamówienie zakupu 850) jest odczytywana, zamieniana na XML i mapowana na pola DocBits, tak aby była przetwarzana jak każdy inny dokument.

## Gdzie to znaleźć

**Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, następnie otwórz **E-dokument** dla typu dokumentu, który chcesz skonfigurować (na przykład Faktura lub Zamówienie zakupu) i rozwiń format **EDI**. Te pliki zwykle utrzymują administratorzy. Zmieniaj je tylko wtedy, gdy utrzymujesz formaty dokumentów elektronicznych dla swojej organizacji.

## Cztery pliki konfiguracyjne

Szablon EDI składa się z maksymalnie czterech plików dla każdego typu dokumentu. DocBits stosuje je w tej kolejności:

| Krok | Plik | Typ | Co robi | Przewodnik |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Structure Descriptor | JSON | Grupuje powtarzające się segmenty EDI (na przykład `N1` do `N4`), aby powiązane segmenty były odczytywane jako jedna jednostka. | [Przewodnik po Structure Descriptor](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformacja | XSLT | Konwertuje przeanalizowaną wiadomość EDI na ustrukturyzowany XML używany przez DocBits. | [Przewodnik po transformacji](edi-transformation-file-guide.md) |
| 3 | Ścieżki ekstrakcji | JSON | Mapuje wyrażenia XPath w tym XML na pola DocBits i kolumny tabel. | [Przewodnik po ścieżkach ekstrakcji](edi-extraction-paths-file-guide.md) |
| 4 | Podgląd | XSLT | Określa czytelny sposób wyświetlania ustrukturyzowanego dokumentu. | [Przewodnik po podglądzie](edi-preview-file-guide.md) |

Tabele referencyjne na poziomie pól dla każdego typu wiadomości znajdziesz w [mapowaniach EDI](edi-mappings/README.md). Krótkie omówienia są na stronie [Filmy o EDI](edi-videos.md). Pamiętaj, że [nota kredytowa może zostać rozpoznana jako faktura](../credit-note-recognized-as-invoice.md), jeśli kod typu nie jest poprawnie zmapowany.

## Jak działają wersje

Każdy plik ma na stronie szczegółów rozwijaną listę wersji w nagłówku, ze statusem każdej wersji (**Active**, **Approved** lub **Draft**). Aktywnej wersji nie można edytować bezpośrednio: wybierz **Edit**, aby utworzyć wersję roboczą, zmień i przetestuj ją, a następnie aktywuj znacznikiem wyboru na liście. Aktywacja wersji zastępuje poprzednio aktywną dla nowych dokumentów, dlatego przetestuj przed aktywacją.

## Zalecenia

* Przed aktywacją przetestuj każdą wersję roboczą przyciskiem **Uruchom wszystkie kroki** i reprezentatywnym dokumentem EDI wybranym w **Dokument przykładowy**.
* Jeśli to możliwe, wprowadzaj jedną zmianę na wersję roboczą, aby wiedzieć, która zmiana spowodowała różnicę.
* Poprzednie wersje pozostają na liście wersji w celach referencyjnych. Plik zresetowany do ustawień domyślnych lub usunięty traci wszystkie wersje niestandardowe.
* Zapisuj, dlaczego wprowadzono zmianę, na przykład we własnym dzienniku zmian.

Jeśli coś nie działa zgodnie z oczekiwaniami, zobacz [Rozwiązywanie problemów](troubleshooting-5.md).
