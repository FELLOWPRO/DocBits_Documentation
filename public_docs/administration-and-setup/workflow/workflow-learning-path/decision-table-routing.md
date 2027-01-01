---
description: 'P1: od tabeli decyzyjnej do przypisania dokumentu'
---

# P1: od tabeli decyzyjnej do przypisania dokumentu

Kto ma sprawdzić fakturę na 1 000,01, jeśli do kwoty 1 000,00 odpowiada za nią inna osoba? Tabela decyzyjna porównuje pola dokumentu z regułami i zwraca użytkowników lub grupy. Karta w przepływie pracy określa, komu przypisać dokument i kto otrzyma zadanie.

W polskim interfejsie **And** to **I**, a **Then** to **NASTĘPNIE**. Skonfiguruj dwie karty.

1. Karta **I** uruchamia tabelę decyzyjną i zapisuje wyniki.
2. Karta **NASTĘPNIE** odczytuje wyniki, aby przypisać dokument lub utworzyć zadania.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4" %}

**Film:** Tabele decyzyjne w kartach przypisania · 2:30 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Tabele decyzyjne w dwóch krokach** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=0.25)

Tabele decyzyjne decydują, kto zajmuje się dokumentem. W workflow działają w dwóch krokach. Karta „I” uruchamia tabelę decyzyjną i zachowuje to, co zwraca. Karty „Następnie” używają tych wyników, aby przypisać dokument lub utworzyć zadania.

**Sukces, Niespełniony warunek lub Błąd** · [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=25.483)

Karta „I” kończy się sukcesem, gdy tabela zwraca co najmniej jedno dopasowanie dla dokumentu. Bez dopasowania kończy się jako niespełniony warunek i idzie pomarańczową ścieżką. Bez wybranej tabeli albo gdy tabela nie może działać, kończy się błędem.

**Uruchom tabelę i zapisz wyniki** · [0:48](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=48.583)

Dodaj kartę „I” „Tabela decyzyjna zwraca wyniki” i wybierz tabelę decyzyjną. Potem ustaw w niej zapisywanie zwróconych danych. Bez tego karty poniżej nie mają z czym pracować.

**Pierwszy użytkownik dostaje dokument, każdy zadanie** · [1:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=65.416)

Na ścieżce sukcesu karta „Następnie”, która przypisuje według pierwszego zwróconego użytkownika, daje dokument pierwszemu użytkownikowi z tabeli. Każdy zwrócony użytkownik, także pierwszy, dostaje zadanie lub powiadomienie. Nadaj zadaniu tytuł, opis i priorytet i wybierz, czy wysłać też e-mail. Grupy w wynikach są ignorowane.

**Bez pól: wszystko z tabeli** · [1:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=97.783)

Natomiast karta „Przypisz dokument sekwencyjnie do użytkownika lub grupy na podstawie tabeli decyzyjnej” nie ma żadnych pól. Bierze użytkowników i grupy z tabeli, każdego z priorytetem z tabeli lub domyślnym. Na końcu przebiegu dokument dostaje wpis z najniższym numerem priorytetu, chyba że inna karta już przypisała go bezpośrednio.

**Która karta do jakiego zadania** · [2:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=125.816)

Krótko, aby dać dokument jednej osobie i poinformować wszystkich, użyj karty pierwszego użytkownika. Aby tabela decydowała o wszystkim, także o priorytetach, użyj karty sekwencyjnej bez pól. Aby utworzyć tylko zadania, użyj karty zadań dla wyników tabeli decyzyjnej.

</details>

---

## Przykład użyty na tej stronie

W centrum kosztów 4711 o tym, kto sprawdzi fakturę, decyduje jej łączna kwota.

| Reguła | Centrum kosztów | Kwota łączna | Wyniki           |
| ---- | ----------- | ------------ | ----------------- |
| 1 | 4711 | do 1 000,00 włącznie | Recenzent A |
| 2 | 4711 | powyżej 1 000,00 | Recenzent B |

Upewnij się, że reguły **się nie nakładają**, tak aby każdy dokument pasował dokładnie do jednej reguły. Używaj użytkowników, którzy istnieją w Twojej organizacji.

---

## Krok 1: Uruchom tabelę decyzyjną (karta And)

Dodaj kartę **I**, która sprawdza, czy tabela decyzyjna zwraca wyniki dla dokumentu lub organizacji dostawcy. Wybierz tabelę i włącz zapisywanie wyników.

| Ustawienie        | Co wybrać                                           |
| -------------- | -------------------------------------------------------- |
| Tabela decyzyjna | W tym przykładzie wybierz *Approval by cost center*. |
| Przechowuj Dane | **Zapisz** |

> ⚠️ Jeśli wybierzesz **Nie przechowywać**, kolejne karty **NASTĘPNIE** nie będą mogły przypisać dokumentu na podstawie tych wyników.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-pl.png" alt="Karta I z opcjami Zapisz i Nie przechowywać w polu Przechowuj Dane." width="444"><figcaption><p>Wybierz Zapisz, aby kolejna karta mogła odczytać wyniki tabeli.</p></figcaption></figure>

### Trzy ścieżki wynikowe

| Ścieżka                          | Kiedy występuje                                      | Co podłączyć                           |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Sukces** | Dokument spełnia co najmniej jedną regułę. | Podłącz kartę przypisania lub tworzenia zadań z kroku 2. |
| **Niespełniony warunek** (pomarańczowa) | Dokument nie spełnia żadnej reguły. | Przypisz dokument np. do grupy domyślnej. |
| **Błąd** (czerwona) | Nie wybrano tabeli lub nie można jej uruchomić. | Podłącz ścieżkę zastępczą i powiadom administratora. |

> ℹ️ Podłącz obie ścieżki **Niespełniony warunek** i **Błąd**. W przeciwnym razie dokument może pozostać bez przypisania i nikt nie otrzyma powiadomienia.

---

## Krok 2: Wybierz, co ma się stać z wynikami (karta Then)

Do ścieżki **Sukces** podłącz kartę **NASTĘPNIE** odpowiednią do celu.

| Twój cel                                                   | Karta                                                                                                | Co robi                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Jedna osoba odpowiada za dokument, wszyscy otrzymują informację** | Przypisz dokument pierwszemu użytkownikowi i utwórz zadania dla wszystkich | Dokument otrzyma **pierwszy** użytkownik. Każdy użytkownik z wyników, także pierwszy, dostanie zadanie lub powiadomienie. Karta pomija grupy. |
| **Tabela określa także priorytet** | Przypisz dokument sekwencyjnie do użytkownika lub grupy | Karta nie ma pól. Używa priorytetu z tabeli lub wartości domyślnej. Na końcu przebiegu dokument otrzyma użytkownik lub grupa z **najniższym numerem priorytetu**, chyba że inna karta przypisała już dokument bezpośrednio. |
| **Tylko zadania** | Utwórz zadania na podstawie wyników tabeli | Każdy użytkownik lub grupa z wyników otrzyma zadanie lub powiadomienie. Przypisanie dokumentu pozostanie bez zmian. |
| **Jedna osoba lub grupa** | Przypisz dokument na podstawie tabeli decyzyjnej | Karta przypisze dokument ostatniemu użytkownikowi lub grupie z wyników. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-pl.png" alt="Niebieska linia łączy kartę I z kartą NASTĘPNIE w kategorii Osoba przypisana." width="670"><figcaption><p>Na ścieżce sukcesu przypisz dokument pierwszemu użytkownikowi i utwórz zadania dla wszystkich użytkowników z wyników.</p></figcaption></figure>

### Ustawienia zadania

| Ustawienie             | Znaczenie                                          |
| ------------------- | ------------------------------------------------ |
| Zadanie / Powiadomienie | Zadanie wymaga działania. Powiadomienie przekazuje informację. |
| Tytuł / Opis | Oba pola widać na liście zadań. |
| Priorytet | W przykładzie wybrano **Wysoki**. |
| Wyślij e-mail | Wybierz **PRAWDA**, aby wysłać także wiadomość e-mail. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-pl.png" alt="Zadanie Sprawdź fakturę z wysokim priorytetem i włączoną wysyłką wiadomości e-mail." width="326"><figcaption><p>W opisie wskaż, co trzeba zrobić. W tym przykładzie odbiorca ma sprawdzić fakturę i ją zatwierdzić.</p></figcaption></figure>

### Inne karty tabeli decyzyjnej

| Karta                                                                                                  | Zastosowanie                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Przypisanie sekwencyjne z określonym priorytetem | Priorytet ustawiasz na karcie. |
| Przypisanie i utworzenie zadania z określonym priorytetem przypisania | Jedna karta łączy przypisanie sekwencyjne z utworzeniem zadania. |
| Przypisanie pierwszego użytkownika do dostawcy | Pierwszy użytkownik z wyników odpowiada za dostawcę. |

---

## Gdy pasuje kilka reguł

To, która osoba otrzyma dokument, zależy od karty:

| Karta                           | Kto otrzymuje dokument                        |
| ------------------------------ | -------------------------------------------- |
| Pierwszy zwrócony użytkownik + zadania      | **Pierwszy** zwrócony użytkownik                  |
| Przypisanie na podstawie tabeli decyzyjnej | **Ostatni** zwrócony użytkownik lub grupa          |
| Sekwencyjnie (użytkownik i/lub grupa) | Pozycja z **najniższym numerem priorytetu** |

> ⚠️ Kilka dopasowań **nie** oznacza, że wszyscy ci użytkownicy muszą zatwierdzić dokument. Nie polegaj na kolejności wierszy w tabeli. Jeśli kolejność ma znaczenie, ustaw priorytety w tabeli i użyj karty sekwencyjnej.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-pl.png" alt="Porównanie przypisania pierwszemu użytkownikowi, przypisania sekwencyjnego i tworzenia zadań." width="800"><figcaption><p>Wybierz kartę w zależności od tego, kto ma otrzymać dokument i czy potrzebujesz zadań.</p></figcaption></figure>

---

## Przetestuj konfigurację

Używaj wyłącznie testowych kont i dokumentów. Karta **I** uruchamia tabelę decyzyjną również w trybie testowym.

| #   | Test                                   | Oczekiwany wynik                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1 | Centrum kosztów 4711, kwota 1 000,00 | Recenzent A |
| 2 | Centrum kosztów 4711, kwota 1 000,01 | Recenzent B |
| 3   | Centrum kosztów 9999 (żadna reguła nie pasuje)      | Pomarańczowa ścieżka → ścieżka zastępcza                              |
| 4   | Pasują obie reguły (nakładające się kwoty)  | Zależy od karty (zob. "Gdy pasuje kilka reguł") |
| 5 | W polu **Przechowuj Dane** wybierasz **Nie przechowywać**. | Kolejna karta nie może przypisać dokumentu na podstawie wyników. |
| 6 | Usunięto użytkownika z wyników tabeli. | Ścieżka **Błąd** uruchamia działanie zastępcze. |

Sprawdź na dokumencie, komu go przypisano i jakie zadania powstały. Następnie sprawdź w dzienniku przepływu pracy, którą ścieżkę wybrał system.

[Kontynuuj naukę](./) · [Pakiet szkoleniowy](workflow-training-kit.md)
