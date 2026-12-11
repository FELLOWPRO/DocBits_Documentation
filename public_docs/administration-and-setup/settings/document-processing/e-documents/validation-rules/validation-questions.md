# Dwanaście pytań w kreatorze walidacji

W sekcji **Konfiguracja walidacji** wybierz **Edytuj odpowiedzi**, a następnie **Niestandardowe**. Kreator zaczyna od krajowego profilu B2B. Poniższe pytania opisują dostępne opcje.

[Konfiguracja walidacji i akceptowane wersje](validation-setup.md)

## Akceptowane formaty

| Pytanie | Skutek wyboru |
| --- | --- |
| 1. Które wersje XRechnung akceptujesz? | Wybierz wersje używane przez dostawców. Wykluczona wersja zatrzymuje walidację przed sprawdzeniem schematu. |
| 2. Które profile dopuszczasz? | MINIMUM i BASIC WL nie zawierają pozycji faktury. Sprawdź, czy system ERP ich wymaga. |
| 3. Czy dopuszczasz PDF/A-1 i PDF/A-2? | DocBits oczekuje PDF/A-3. Po dopuszczeniu starszych wersji `PDFA-NOT-A3` staje się ostrzeżeniem, a DocBits sprawdza osadzony XML. |

## Dane bankowe

| Pytanie | Skutek wyboru |
| --- | --- |
| 4. Czy przyjmujesz faktury bez IBAN? | Brak niektórych danych płatności (`BR-50`) powoduje ostrzeżenie. Jeśli podano IBAN, DocBits nadal sprawdza jego sumę kontrolną. |
| 5. Czy akceptujesz tylko niemieckie numery IBAN? | Po wprowadzeniu tego ograniczenia prefiks inny niż DE powoduje błąd. |
| 6. Czy przelew wymaga BIC? | Jeśli tak, brak kodu lub błędny BIC powoduje błąd. W przeciwnym razie nieprawidłowy format wywołuje ostrzeżenie. |

## VAT i zaokrąglenia

| Pytanie | Skutek wyboru |
| --- | --- |
| 7. Czy akceptujesz odwrotne obciążenie? | Jeśli nie, kategoria VAT `AE` powoduje błąd. |
| 8. Czy akceptujesz dostawy wewnątrzwspólnotowe? | Jeśli nie, kategoria `K` powoduje błąd. DocBits przypisuje kod ERP podczas eksportu. |
| 9. Jaką różnicę po zaokrągleniu dopuszczasz? | Przy 0,00 € obowiązują standardowe reguły. Przy 0,01 € lub 0,05 € DocBits stosuje tolerancję do kwot VAT, brutto i do zapłaty, które może obliczyć. |

Dla obliczonej sumy 119,00 € i tolerancji 0,01 € kwota 119,01 € mieści się w limicie. Przy 119,02 € pojawi się `VAL-AMOUNT-SUM-MISMATCH`. Reguły `BR-CO-14`, `BR-CO-15` i `BR-CO-16` stają się ostrzeżeniami tylko dla kwot, które DocBits mógł obliczyć.

[Mapowanie kategorii VAT e-faktur na kody podatkowe ERP](../tax-code-mapping.md)

## Referencja nabywcy i obsługa błędów

| Pytanie | Skutek wyboru |
| --- | --- |
| 10. Kiedy wymagasz numeru referencyjnego nabywcy (BT-10)? | Gdy jest opcjonalny, `BR-DE-15` staje się ostrzeżeniem. Domyślnie jest wymagany dla XRechnung. Możesz wymagać go we wszystkich sprawdzanych formatach. Niemieckie urzędy często podają tu Leitweg-ID. |
| 11. Co dzieje się po wykryciu błędu? | Odrzucenie włącza blokadę. Przy kontynuacji raport zachowuje błędy. Tryb samego rejestrowania zamienia je na ostrzeżenia, chyba że kontrola została przerwana. W tym trybie DocBits nie blokuje faktury i nie powiadamia dostawcy. |
| 12. Czy powiadomić dostawcę? | Sprawdź tę opcję również przy wyłączonej blokadzie. W sekcji **Akcje** wybierz agenta dla danego zgłoszenia. |

Kreator zachowuje ręcznie ustawione poziomy ważności. Przed zapisaniem sprawdź wersje, profile, blokadę i powiadomienia. Wcześniejsze raporty pozostają bez zmian.

[Poziomy ważności reguł](validation-rule-severities.md) · [Routing powiadomień](../notification-routing.md)
