# Lista warunków statusu dokumentu

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2-pl-pl.png" alt="Lista warunków statusu dokumentu, Wersja 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

**Cel**

Ta karta służy do kontrolowania akcji przepływu pracy na podstawie bieżącego statusu dokumentu, używając logiki warunkowej do wyzwalania lub ograniczania określonych procesów. Zapewnia, że dokumenty przechodzą przez przepływy pracy tylko wtedy, gdy spełniają predefiniowane kryteria statusu.

**Komponenty karty**

1. **Operatora**
   * **Opis**: Określa, w jaki sposób status dokumentu będzie oceniany względem określonego warunku.
   * **Opcje**:
     * **Jest**: Wyzwala powiązane akcje, jeśli bieżący status dokumentu odpowiada jednemu z określonych statusów.
     * **Nie jest**: Wyzwala akcje, jeśli status dokumentu nie odpowiada żadnemu z określonych statusów.
2. **Stan (Lista)**
   * **Opis**: Wymienia konkretne statusy, względem których porównywany będzie bieżący status dokumentu.
   * **Statusy do wyboru**: Błąd, Błąd eksportu, Zakończony, Odrzucony, Gotowe do recenzji, Gotowy do walidacji, Oczekujące na zatwierdzenie, Oczekiwanie na drugą akceptację, Eksportowano i Podatek Vertex odrzucony. Możesz wybrać kilka.

**Funkcjonalność**

* **Identyfikacja statusu**: Automatycznie identyfikuje bieżący status dokumentu w miarę jego przemieszczania się przez przepływ pracy systemu ERP.
* **Ocena warunku**: Stosuje wybrany operator (**Jest** lub **Nie jest**) do statusu dokumentu w porównaniu z wymienionymi statusami:
  * Jeśli **Jest**, sprawdza, czy status dokumentu odpowiada dowolnemu statusowi z listy.
  * Jeśli **Nie jest**, sprawdza, czy status dokumentu nie pojawia się na liście.
* **Wykonanie akcji**: W zależności od wyniku oceny warunku:
  * **True**: Wykonuje predefiniowane akcje lub przepływy pracy, jeśli warunek jest spełniony.
  * **False**: Pomija lub wyzwala alternatywne przepływy pracy, jeśli warunek nie jest spełniony.
* **Integracja z przepływem pracy**: Bezproblemowo integruje się z innymi komponentami przepływu pracy, zapewniając skoordynowaną obsługę dokumentów w całym systemie.

**Interakcje użytkownika**

* **Konfiguracja**: Użytkownicy konfigurują kartę, wybierając operator i określając odpowiednie statusy. Konfiguracja ta może obejmować proste menu rozwijane lub pola wyboru do wybierania statusów i operatorów.
* **Monitorowanie i zarządzanie**: Użytkownicy mogą śledzić aktywność karty za pośrednictwem pulpitu, który dostarcza informacji o monitorowanych warunkach statusu oraz akcjach podejmowanych na podstawie tych warunków.
* **Obsługa błędów i alerty**: Obsługuje konfigurowanie alertów dla niepowodzeń procesów lub niezgodności w oczekiwanych statusach dokumentów, umożliwiając szybką reakcję na problemy operacyjne.

#### Podsumowanie

Karta przepływu pracy "Document Status Condition" jest kluczowa dla zapewnienia, że dokumenty są prawidłowo przetwarzane zgodnie z ich bieżącym statusem, zwiększając kontrolę i efektywność w systemie ERP. Jasne udokumentowanie tej karty w instrukcji systemu pomoże użytkownikom skutecznie ją wdrożyć i zarządzać nią, wykorzystując jej funkcjonalność do utrzymania płynnych i zgodnych przepływów pracy dokumentów. Karta ta jest szczególnie przydatna w zarządzaniu cyklami życia dokumentów i zapewnianiu, że tylko dokumenty spełniające określone kryteria przechodzą do kolejnych etapów procesów biznesowych.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

### Przykład listy statusów

**Konfiguracja:** Wybierz operatora, który wymaga, aby bieżący stan znajdował się na liście. Wybierz **Oczekujące na zatwierdzenie** i **Oczekiwanie na drugą akceptację** na liście statusów.

**Oczekiwany wynik i kontrprzykład:** Warunek jest prawdziwy dla dokumentu o dowolnym wybranym statusie. Dla dokumentu o statusie **Gotowy do walidacji** jest to fałsz. W przypadku operatora, który wymaga, aby status znajdował się poza listą, wyniki tych warunków są odwrotne. Sprawdź rzeczywistą listę, zamiast porównywać wartość w postaci wolnego tekstu oddzieloną przecinkami.

To jest ilustracyjna konfiguracja testu i oczekiwany wynik; nie zostało ono wykonane. Skorzystaj z danych i odbiorców skonfigurowanych w Twojej organizacji testowej.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pl.mp4" %}

**Film:** Karta: Status dokumentu: jeden z listy · 0:43 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Status dokumentu: jeden z listy** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pl.mp4#t=0.25)

Karta Status dokumentu na liście porównuje status dokumentu z kilkoma statusami naraz. Wybierz Jest albo Nie jest, a potem statusy. Jest pasuje, gdy dokument ma jeden z nich.

**Przykład: dwa statusy, jedno przypomnienie** · [0:20](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pl.mp4#t=20.683)

Na przykład przypomnienie wychodzi, gdy faktura ma status Gotowy do walidacji lub Oczekujące na zatwierdzenie: karta Kiedy dla faktur, potem Status dokumentu na tej liście, potem przypomnienie. W każdym innym statusie dokument nie dociera do przypomnienia.

</details>

**Powiązane instrukcje** · [Zmiana statusu bez ponownego uruchamiania Workflow](../../../workflow-learning-path/status-and-reentry.md) · [Kiedy uruchamia się mój workflow?](../../../workflow-learning-path/workflow-execution-model.md)
