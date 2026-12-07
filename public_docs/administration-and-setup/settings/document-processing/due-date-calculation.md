# Obliczanie terminu płatności

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-pl.png" alt="Ustawienia obliczania terminu płatności"><figcaption><p>Ustawienia obliczania terminu płatności</p></figcaption></figure>

Strona **Obliczanie terminu płatności** (**Ustawienia → Przetwarzanie dokumentów → Obliczanie terminu płatności**) kontroluje, w jaki sposób DocBits oblicza terminy płatności faktur, terminy płatności rabatu (Skonto) oraz warunki płatności na podstawie kodów warunków płatności znalezionych na fakturach. Na przykład kod `N30` oznacza netto 30 dni; ustawienie weekendów opisane poniżej decyduje następnie, co się stanie, jeśli wynikowa data wypada w sobotę lub niedzielę. Termin płatności rabatu działa według tej samej logiki na podstawie warunków rabatu (rabat, czyli *Skonto*, to obniżka ceny za wcześniejszą płatność).

Karta **Invoice Due Date Calculation** zawiera ustawienia ogólne. Zmiany zapisz przyciskiem **Zapisz** w jej nagłówku. Niżej znajdują się tabele nadpisań warunków rabatu i płatności oraz opis obsługiwanych formatów.

## Pokaż obliczone pola

Włącz **Pokaż obliczone pola**, aby automatycznie obliczone pola faktury — termin płatności, termin płatności rabatu, warunki płatności i kod przypisania AP — pojawiały się w Ustawieniach pól oraz jako zmienne w Szybkim wyszukiwaniu i szablonach e-mail. Niestandardowe typy dokumentów nigdy nie są objęte.

## Obliczanie terminu płatności faktury

### Obsługa weekendów

Wybierz **Obsługę weekendów**, aby określić, jak dostosowywany jest termin płatności przypadający w sobotę lub niedzielę. Dotyczy to **zarówno** terminu płatności faktury, jak i terminu płatności rabatu (Skonto).

| Konwencja | Efekt |
|-----------|-------|
| **Brak** | Zachowaj datę kalendarzową (bez dostosowania). |
| **Następna** | Przenieś sob./niedz. na następny poniedziałek. |
| **Poprzednia** | Przenieś sob./niedz. na poprzedni piątek. |
| **Najbliższa** | Sobota → piątek, niedziela → poniedziałek. |
| **Zmodyfikowana następna** | Następny poniedziałek, chyba że wypada w następnym miesiącu; wtedy poprzedni piątek. |

### Kod przypisania AP

Wybierz **pole kodu przypisania AP**, aby wypełnić kod przypisania AP faktury na podstawie warunków płatności dostawcy. Kod może być następnie używany do automatycznego kierowania faktur, na przykład do różnych osób zatwierdzających lub grup rozrachunków z dostawcami, zależnie od warunków płatności.

## Nadpisania warunków rabatu

Użyj **Nadpisań warunków rabatu**, aby zdefiniować własne znaczenie kodu rabatu. **Prefiks** to początek kodu widoczny na fakturze. Mapowanie przypisuje temu prefiksowi procent rabatu i liczbę dni zamiast standardowego odczytu kodu (zobacz Obsługiwane formaty). Kliknij **Dodaj mapowanie**, aby dodać wiersz z polami **Prefiks**, **Procent** i **Dni**. Aby zmienić lub usunąć istniejące mapowanie, użyj menu (⋮) na końcu wiersza.

## Nadpisania warunków płatności

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-pl.png" alt="Nadpisania warunków płatności"><figcaption><p>Nadpisania warunków płatności</p></figcaption></figure>

Użyj **Nadpisań warunków płatności**, aby zdefiniować własne znaczenie kodu warunków płatności, na przykład kodu specyficznego dla jednego dostawcy. Wiersz przypisuje kodowi typ terminu, liczbę dni i opis. Kliknij **Dodaj mapowanie**, aby dodać wiersz, a do zmiany lub usunięcia użyj menu (⋮) na końcu wiersza.

## Obsługiwane formaty

<figure><img src="../../../.gitbook/assets/core6846-supported-formats-pl.png" alt="Obsługiwane formaty warunków płatności i rabatu"><figcaption><p>Obsługiwane formaty warunków płatności i rabatu</p></figcaption></figure>

DocBits rozpoznaje następujące kody warunków płatności i rabatu.

**Obsługiwane formaty warunków płatności**

| Format | Przykład | Znaczenie |
|--------|----------|-----------|
| Infor M3 | `N90`, `N30` | Netto 90 / 30 dni |
| Infor M3 | `NET` | Płatne przy odbiorze |
| Infor M3 | `M20` | 20. dnia następnego miesiąca |
| Infor M3 | `E15` | Koniec miesiąca + 15 dni |
| Infor LN | `030`, `30` | Netto 30 dni |
| Reversed | `14N`, `30N` | Netto 14 / 30 dni |
| Kody tekstowe | `REC`, `DUE`, `COD` | Płatne przy odbiorze |

**Format warunków rabatu** — warunki rabatu kodują rabaty za wcześniejszą płatność jako kody 3-cyfrowe: pierwsza cyfra to procent rabatu, dwie ostatnie to liczba dni, w ciągu których należy zapłacić.

| Kod | Znaczenie |
|-----|-----------|
| `210` | 2% rabatu przy płatności w ciągu 10 dni |
| `130` | 1% rabatu przy płatności w ciągu 30 dni |
| `545` | 5% rabatu przy płatności w ciągu 45 dni |
| `0` | Brak rabatu |
