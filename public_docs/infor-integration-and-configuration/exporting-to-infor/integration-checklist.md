# Lista kontrolna integracji LN i CSD

Stosuj ją z instrukcjami [LN](ln/README.md) i [CSD](csd/README.md), aby uzgodnić mapowanie i sprawdzić wynik ERP.

## Zapisanie zakresu

Udokumentuj środowisko, organizację/podorganizację, firmę docelową, interfejs, wersje mapowań i odpowiedzialność. W przykładach używaj `<DOCBITS_ORG_ID>`, `<TARGET_COMPANY>`, `<SUPPLIER_ID>`, `<INVOICE_NUMBER>` i `<CORRELATION_ID>`. To symbole zastępcze, nie importowalny payload. Dane rzeczywiste i uwierzytelniające przechowuj w chronionych rejestrach, bez kopiowania do dokumentacji ogólnej.

## Kontrola mapowania

| Obszar | Kontrola |
| --- | --- |
| Dostawca i firma | Istniejący identyfikator i ta sama strona w obu systemach; właściwe firmy finansowa/logistyczna LN. |
| Routing | Właściwa organizacja/podorganizacja i eksport. Dla grup vendorów CSD uzgodnij mapowanie i obsługę wartości bez dopasowania. |
| Tożsamość i daty | Numer, typ, duplikaty i korekty uzgodnione. Porównaj źródło, interpretację daty i format wyjściowy; `03/04` jest niejednoznaczne bez ustalonej konwencji. |
| Kwoty | Waluta, netto, podatek, suma, zaokrąglenia i ewentualny kurs. |
| Podatki | Kod, kraj, podstawa i kwota w rzeczywiście wysłanych nagłówkach/wierszach, nie tylko widoczne w DocBits. |
| Zamówienia i koszty | Pełne referencje zamówienia, pozycji i przyjęcia z uzgodnionymi sufiksami. Dla kosztów: konta, wymiary i proces bez zamówienia. |
| IDM i wynik | Właściwy dokument, metadane i link; rekord/status ERP potwierdzający przyjęcie oraz korelacja odpowiedzi. |

## Odbiór

Sprawdź poza produkcją: fakturę z prawidłowym zamówieniem; bez zamówienia, jeśli wymagana; wiele wierszy podatku, jeśli dotyczy; nieprawidłowego dostawcę; odrzucenie w ERP; poprawione ponowienie bez duplikatów; dokument IDM, jeśli używany. Zweryfikuj rekordy ERP i zachowaj wyniki.

Tworzenie i aktualizacja z portalu wymagają osobnych testów utworzenia, zmian, duplikatów i odrzucenia. Odbiór faktur nie weryfikuje tej funkcji.

## Diagnostyka i śledzenie

Sprawdź środowisko, endpoint, dane uwierzytelniające i prawa. Przy braku podatku prześledź payload i transformacje do walidacji ERP. Dla dat porównaj źródło, interpretację i eksport. Dla zamówień sprawdź referencje i import; dla kosztów proces bez zamówienia w [CSD](csd/README.md#faktury-bez-zamówienia).

Śledź tę samą fakturę przez DocBits, używane ION/IDM i rekord lub odrzucenie ERP. Zapisz czas ze strefą, wersję mapowania, korelację i status każdego systemu. HTTP ION lub dokument IDM nie potwierdzają przyjęcia ERP. Przed ponowieniem poszukaj istniejącego rekordu i potwierdź skonfigurowany powrót, bez zakładania automatycznego callbacku.

**Którego połączenia brakuje?** · [Infor i eksport](../../practice/50-cases.md#set-7)
