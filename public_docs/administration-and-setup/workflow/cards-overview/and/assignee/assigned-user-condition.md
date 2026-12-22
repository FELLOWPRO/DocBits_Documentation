# Przypisany warunek użytkownika

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_user_is_isnot_in_list_v2-pl-pl.png" alt="Karta workflow Assignee: Assigned user, operator z listy Users, wersja 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

**Cel**

Ta karta workflow zarządza wykonywaniem operacji w zależności od tego, czy zadanie lub dokument jest przypisane do określonego użytkownika lub zestawu użytkowników. Wykorzystuje logikę warunkową, aby wyzwalać lub blokować określone akcje, co czyni ją idealną dla workflow wymagających obsługi specyficznej dla użytkownika.

**Komponenty karty**

1. **Operator**
   * **Opis**: Definiuje warunek logiczny stosowany do przypisania użytkownika.
   * **Opcje**:
     * **IS**: Wyzwala operację, jeśli przypisany użytkownik dokumentu lub zadania odpowiada dowolnemu użytkownikowi z określonej listy.
     * **IS NOT**: Wyzwala operację, jeśli przypisany użytkownik dokumentu lub zadania nie odpowiada żadnemu użytkownikowi z określonej listy.
2. **User List**
   * **Opis**: Lista lub wybór użytkowników do porównania z przypisanym użytkownikiem.
   * **Szczegóły**: Lista ta może zawierać jednego lub wielu użytkowników, umożliwiając karcie skuteczną obsługę zarówno pojedynczych, jak i wielu warunków użytkownika. Wybór można dokonać za pomocą pól wyboru, rozwijanej listy wielokrotnego wyboru lub podobnych elementów interfejsu.

**Funkcjonalność**

* **Identyfikacja przypisania użytkownika**: Automatycznie identyfikuje użytkownika lub użytkowników przypisanych do określonego zadania lub dokumentu w systemie ERP.
* **Ocena warunku**:
  * Przy operatorze **IS** karta sprawdza, czy przypisany użytkownik znajduje się na liście User List.
  * Przy operatorze **IS NOT** karta zapewnia, że przypisany użytkownik nie znajduje się na liście.
* **Wykonanie akcji**:
  * **Warunek prawdziwy**: Jeśli przypisanie użytkownika spełnia warunek (IS lub IS NOT), wyzwalane są odpowiednie akcje, takie jak powiadomienia, inicjowanie zadań, zatwierdzenia lub inne kroki workflow.
  * **Warunek fałszywy**: Jeśli warunek nie jest spełniony, workflow nie będzie kontynuowany.

**Interakcje użytkownika**

* **Konfiguracja**: Użytkownicy konfigurują kartę, wybierając operator i wskazując odpowiednich użytkowników z listy User List. Konfiguracja powinna być przyjazna i intuicyjna, aby uwzględnić wybory z potencjalnie dużych baz użytkowników.
* **Monitorowanie i raportowanie**: System ERP powinien zapewniać funkcjonalność monitorowania i raportowania operacji wyzwalanych przez tę kartę, dostarczając informacji o dokładności przypisań i efektywności procesu.
* **Obsługa błędów i powiadomienia**: Użytkownicy powinni mieć możliwość otrzymywania alertów lub powiadomień w przypadku problemów z przypisaniami, takich jak nieprzypisane zadania lub błędy w wyborze użytkownika.

#### Podsumowanie

Karta workflow "Assigned User Condition" jest kluczowym narzędziem do zarządzania workflow dokumentów i zadań zależnymi od przypisań użytkowników. Pozwalając na warunki oparte na tym, czy zadanie lub dokument jest przypisane do określonych użytkowników, zapewnia, że workflow są wyzwalane tylko przez odpowiednie interakcje użytkowników, zwiększając zarówno odpowiedzialność, jak i dopasowanie zadań w zespołach. Jasne udokumentowanie tej karty pomoże użytkownikom zrozumieć jej znaczenie i skutecznie zintegrować ją z workflow, zapewniając płynne i wydajne działanie dostosowane do ról i obowiązków użytkowników.

<!-- workflow-card-practical-example-20261021 -->

## Praktyczny przykład

**Kiedy używać:** Kontynuuj tylko wtedy, gdy dokument jest przypisany zatwierdzonemu recenzentowi.

**Konfiguracja:** Wybierz operator **IS** i skonfigurowanych użytkowników demonstracyjnych `Demo Reviewer A` i `Demo Reviewer B`.

**Oczekiwany wynik i kontrprzykład:** Dokument przypisany do `Demo Reviewer B` przechodzi; przypisany do innego użytkownika kończy się niepowodzeniem.

To jest ilustracyjna konfiguracja i oczekiwany wynik. Korzystaj z pól, użytkowników i grup skonfigurowanych w Twojej organizacji testowej; nie jest to twierdzenie, że ten przykład został wykonany.

**Powiązane instrukcje** · [P1: przypisanie, zadania i zatwierdzanie sekwencyjne](../../../workflow-learning-path/assignment-task-sequential.md) · [Logi workflow](../../../workflow-logs.md)
