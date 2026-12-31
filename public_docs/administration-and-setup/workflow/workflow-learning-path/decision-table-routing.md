---
description: 'P1: od tabeli decyzyjnej do przypisania dokumentu'
---

# P1: od tabeli decyzyjnej do przypisania dokumentu

Tabela decyzyjna decyduje, **kto obsługuje dokument** w workflow. Porównuje pola dokumentu z Twoimi regułami i zwraca użytkowników, grupy lub jednych i drugich. Karty workflow używają potem tych wyników, aby przypisać dokument lub utworzyć zadania.

Działa w **dwóch krokach**:

1. **Karta And** uruchamia tabelę decyzyjną i zapisuje jej wyniki.
2. **Karty Then** odczytują zapisane wyniki i przypisują dokument lub tworzą zadania.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4" %}

**Film:** Tabele decyzyjne w kartach przypisania · 1:59 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Tabele decyzyjne w dwóch krokach** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=0.25)

Tabele decyzyjne decydują, kto obsługuje dokument. W workflow działają w dwóch krokach. Karta And uruchamia tabelę decyzyjną i zachowuje to, co zwraca. Karty Then używają tych wyników, aby przypisać dokument lub utworzyć zadania.

**Success, failed condition lub error** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=16.15)

Karta And kończy się statusem Success, gdy tabela zwróci co najmniej jedno dopasowanie dla dokumentu. Bez dopasowania kończy się statusem Failed condition i podąża pomarańczową ścieżką Failed condition. Bez wybranej tabeli lub gdy tabela nie może zostać uruchomiona, kończy się statusem Error.

**Uruchom tabelę i zapisz jej wyniki** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=31.25)

Dodaj kartę And Decision table has returns i wybierz tabelę decyzyjną. Następnie ustaw ją tak, aby zapisywała zwracane dane. Bez tego karty po niej nie mają na czym pracować.

**Pierwszy użytkownik dostaje dokument, wszyscy zadanie** · [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=46.283)

Na ścieżce Success karta Then Assign the document based on the first user return przekazuje dokument pierwszemu użytkownikowi zwróconemu przez tabelę. Każdy zwrócony użytkownik, w tym pierwszy, otrzymuje zadanie lub powiadomienie. Nadaj zadaniu tytuł, opis i priorytet oraz zdecyduj, czy wysłać także e-mail. Grupy w wynikach są ignorowane.

**Bez pól: wszystko z tabeli** · [1:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=76.483)

Zamiast tego karta Assign the document sequentially to User or Group based on decision table nie ma żadnych pól. Bierze użytkowników i grupy z tabeli, każdego z priorytetem zwróconym przez tabelę lub domyślnym. Na końcu przebiegu dokument otrzymuje pozycja z najniższym numerem priorytetu, chyba że inna karta przypisała go już bezpośrednio.

**Która karta do jakiego zadania** · [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pl.mp4#t=98.916)

W skrócie: aby przekazać dokument jednej osobie i poinformować pozostałych, użyj karty pierwszego użytkownika. Aby tabela decydowała o wszystkim, łącznie z priorytetami, użyj karty sekwencyjnej bez pól. Aby tylko tworzyć zadania, użyj karty Create a task for decision table returns.

</details>

---

## Przykład użyty na tej stronie

Faktury są kierowane według centrum kosztów i kwoty:

| Reguła | Centrum kosztów | Kwota łączna | Wyniki           |
| ---- | ----------- | ------------ | ----------------- |
| 1    | 4711        | up to 1,000.00 | Reviewer A (user) |
| 2    | 4711        | above 1,000.00 | Reviewer B (user) |

Upewnij się, że reguły **się nie nakładają**, tak aby każdy dokument pasował dokładnie do jednej reguły. Używaj użytkowników, którzy istnieją w Twojej organizacji.

---

## Krok 1: Uruchom tabelę decyzyjną (karta And)

Dodaj kartę And **"Decision table … has returns for the document or supplier organisation. Store returned data for use in subsequent cards."**

| Ustawienie        | Co wybrać                                           |
| -------------- | -------------------------------------------------------- |
| Decision table | Tabela, którą chcesz uruchomić, np. *Approval by cost center* |
| Returned data  | **Store**                                                |

> ⚠️ **Ważne:** jeśli wybierzesz *Do not store*, karty Then po niej nie mają na czym pracować i nikogo nie przypiszą.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-en.png" alt="Kreator workflow: warunek When dla Document type Invoice prowadzi do karty Logic Decision table z ustawieniem Returned data na Store." width="800"><figcaption><p>Karta And uruchamia tabelę i zapisuje jej wyniki</p></figcaption></figure>

### Trzy ścieżki wynikowe

| Ścieżka                          | Kiedy występuje                                      | Co podłączyć                           |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Success**                   | Tabela zwraca co najmniej jedno dopasowanie dla dokumentu | Twoja karta przypisania lub zadań (krok 2)     |
| **Failed condition** (pomarańczowa) | Żadna reguła nie pasuje do dokumentu                         | Ścieżka zastępcza, np. przypisanie do grupy domyślnej |
| **Error** (czerwona)               | Nie wybrano tabeli decyzyjnej lub tabela nie może zostać uruchomiona | Ścieżka zastępcza i powiadomienie do administratora  |

> ℹ️ Zawsze podłączaj ścieżki **Failed condition** i **Error**. W przeciwnym razie dokument pozostaje nieprzypisany i nikt nie jest powiadamiany.

---

## Krok 2: Wybierz, co ma się stać z wynikami (karta Then)

Podłącz jedną z tych kart do ścieżki **Success**:

| Twój cel                                                   | Karta                                                                                                | Co robi                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Jedna osoba posiada dokument, pozostali są informowani** | *Assign the document based on the first user return of the decision table and create a task for all* | Przypisuje dokument **pierwszemu** zwróconemu użytkownikowi. **Każdy** zwrócony użytkownik otrzymuje zadanie lub powiadomienie, w tym pierwszy. Grupy w wynikach są ignorowane.                                                                                        |
| **Tabela decyduje o wszystkim, łącznie z priorytetem**        | *Assign the document sequentially to User / Group based on decision table*                          | Nie ma żadnych pól. Bierze użytkowników i grupy z tabeli, każdego z priorytetem zwróconym przez tabelę lub domyślnym. Na końcu przebiegu dokument otrzymuje pozycja z **najniższym numerem priorytetu**, chyba że inna karta przypisała go już bezpośrednio. |
| **Tylko tworzenie zadań, bez przypisania**                        | *Assign task with title … to user/group return of decision table*                                   | Tworzy zadanie lub powiadomienie dla każdego zwróconego użytkownika lub grupy. Sam dokument nie zostaje przypisany.                                                                                                                                                        |
| **Przypisanie do jednego użytkownika lub grupy**                             | *Assign document to user/group based on decision table*                                             | Przypisuje dokument zwróconemu użytkownikowi lub grupie. Jeśli pasuje kilka reguł, wygrywa **ostatnie** dopasowanie.                                                                                                                                                        |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-en.png" alt="Kreator workflow z kartą Decision table połączoną na ścieżce Success z kartą Assignee Assign the document based on the first user return of the decision table and create a task for all." width="800"><figcaption><p>Karta pierwszego użytkownika na ścieżce Success</p></figcaption></figure>

### Ustawienia zadania

| Ustawienie             | Znaczenie                                          |
| ------------------- | ------------------------------------------------ |
| Task / Notification | Zadanie wymaga działania; powiadomienie tylko informuje |
| Title / Description | Wyświetlane użytkownikowi na jego liście zadań             |
| Priority            | Low / Medium / High                              |
| Notify via email    | Dodatkowo powiadamia użytkownika e-mailem                    |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-en.png" alt="Kreator workflow: karta pierwszego użytkownika wypełniona tytułem Check invoice, opisem Check the invoice and approve it, priorytetem High i włączonym powiadomieniem e-mail, oraz druga karta Assignee Assign the document sequentially to User / Group based on decision table bez pól." width="800"><figcaption><p>Karta pierwszego użytkownika wypełniona, plus karta sekwencyjna bez pól</p></figcaption></figure>

### Inne karty tabeli decyzyjnej

| Karta                                                                                                  | Zastosowanie                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| *Assign the document sequentially to user/group based on decision table, with priority of …*          | Jak karta sekwencyjna powyżej, ale priorytet ustawiasz na karcie samodzielnie |
| *Assign the document to and create a task … return of decision table. Set an assignment priority of …* | Przypisanie sekwencyjne oraz zadanie w jednej karcie                                |
| *Assign the first returned user of the decision table to the supplier*                                 | Workflow dostawców: ustawia odpowiedzialnego użytkownika dostawcy                      |

---

## Gdy pasuje kilka reguł

To, która osoba otrzyma dokument, zależy od karty:

| Karta                           | Kto otrzymuje dokument                        |
| ------------------------------ | -------------------------------------------- |
| Pierwszy zwrócony użytkownik + zadania      | **Pierwszy** zwrócony użytkownik                  |
| Przypisanie na podstawie tabeli decyzyjnej | **Ostatni** zwrócony użytkownik lub grupa          |
| Sekwencyjnie (użytkownik i/lub grupa) | Pozycja z **najniższym numerem priorytetu** |

> ⚠️ Kilka dopasowań **nie** oznacza, że wszyscy ci użytkownicy muszą zatwierdzić dokument. Nie polegaj na kolejności wierszy w tabeli. Jeśli kolejność ma znaczenie, ustaw priorytety w tabeli i użyj karty sekwencyjnej.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-en.png" alt="Porównanie trzech kart Then: przypisanie pierwszemu użytkownikowi i utworzenie zadań, przypisanie sekwencyjne bez pól oraz utworzenie zadań z wyników, każda z jednolinijkowym opisem." width="800"><figcaption><p>Która karta Then do jakiego zadania</p></figcaption></figure>

---

## Przetestuj konfigurację

Testuj wyłącznie z użytkownikami testowymi i dokumentami testowymi. Karta And naprawdę uruchamia tabelę decyzyjną, również w trybie testowym.

| #   | Test                                   | Oczekiwany wynik                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1   | Centrum kosztów 4711, kwota 1,000.00       | Reviewer A                                          |
| 2   | Centrum kosztów 4711, kwota 1,000.01       | Reviewer B                                          |
| 3   | Centrum kosztów 9999 (żadna reguła nie pasuje)      | Pomarańczowa ścieżka → ścieżka zastępcza                              |
| 4   | Pasują obie reguły (nakładające się kwoty)  | Zależy od karty (zob. "Gdy pasuje kilka reguł") |
| 5   | Returned data ustawione na *Do not store*     | Nic nie zostaje przypisane                                 |
| 6   | Zwrócony użytkownik został usunięty           | Error → ścieżka zastępcza                                    |

Sprawdź wynik na samym dokumencie (osoba przypisana i zadania) oraz w logu workflow.

[Kontynuuj naukę](./) · [Pakiet szkoleniowy](workflow-training-kit.md)
