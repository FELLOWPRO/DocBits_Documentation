# Stan statusu pojedynczego dokumentu

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_v2-pl-pl.png" alt="Stan statusu pojedynczego dokumentu, Wersja 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

**Cel**

Ta karta przepływu pracy jest dostosowana do zarządzania operacjami na dokumentach na podstawie pojedynczego, określonego statusu dokumentu. Upraszczając warunek do jednego statusu, karta skupia się na bardzo specyficznych wyzwalaczach przepływu pracy, co czyni ją idealną dla ukierunkowanych działań przetwarzania dokumentów w systemie ERP.

**Komponenty karty**

1. **Operatora**
   * **Opis**: Określa metodę oceny statusu dokumentu względem wybranego warunku.
   * **Opcje**:
     * **Jest**: Wyzwala operację, jeśli bieżący status dokumentu odpowiada wybranemu statusowi.
     * **Nie jest**: Wyzwala operację, jeśli bieżący status dokumentu nie odpowiada wybranemu statusowi.
2. **Stan**
   * **Opis**: Umożliwia wybór pojedynczego statusu dokumentu w celu ustawienia warunku.
   * **Statusy do wyboru**: Błąd, Błąd eksportu, Zakończony, Odrzucony, Gotowe do recenzji, Gotowy do walidacji, Oczekujące na zatwierdzenie, Oczekiwanie na drugą akceptację, Eksportowano i Podatek Vertex odrzucony.
   * **Szczegóły**: Użytkownicy wybierają jeden status z listy rozwijanej lub zestawu przycisków radiowych. Status ten służy następnie jako kryterium działania karty.

**Funkcjonalność**

* **Identyfikacja statusu dokumentu**: Identyfikuje bieżący status dokumentu w miarę jego przetwarzania przez system ERP.
* **Ocena warunku**:
  * Na podstawie wybranego operatora (**Jest** lub **Nie jest**) karta sprawdza, czy bieżący status dokumentu jest zgodny z wybranym kryterium statusu.
* **Wykonanie akcji**:
  * **Warunek prawdziwy**: Jeśli status jest zgodny (lub niezgodny, w zależności od operatora), inicjowana jest odpowiednia akcja. Może to być routing do dalszego przetwarzania, generowanie powiadomień lub inne predefiniowane przepływy pracy.
  * **Warunek fałszywy**: Jeśli warunek nie jest spełniony, nie jest podejmowana żadna akcja lub wyzwalana jest alternatywna ścieżka.
* **Integracja z innymi przepływami pracy**: Mimo że jest zaprojektowana do oceny pojedynczego statusu, karta ta może być skutecznie zintegrowana z szerszymi sekwencjami przepływu pracy w celu zapewnienia precyzyjnej obsługi dokumentów.

**Interakcje użytkownika**

* **Konfiguracja**: Użytkownicy konfigurują kartę, wybierając operator, a następnie wybierając jeden status z dostępnych opcji. Proces wyboru jest prosty i zaprojektowany tak, aby zapobiec nieporozumieniom.
* **Monitorowanie i raportowanie**: Umożliwia monitorowanie za pośrednictwem raportów lub pulpitów generowanych przez system, które śledzą przetwarzanie dokumentów na podstawie ich statusu, pomagając nadzorować skuteczność wdrożonych przepływów pracy.
* **Obsługa błędów i powiadomienia**: Konfigurowalna w celu ostrzegania użytkowników o wszelkich anomaliach przetwarzania lub oznaczania dokumentów, które nie spełniają ustawionych warunków, zapewniając szybką uwagę i rozwiązanie.

#### Podsumowanie

Karta przepływu pracy "Single Document Status Condition" upraszcza zarządzanie dokumentami, skupiając się na pojedynczych warunkach statusu. Ta specyfikacja pomaga w przypadkach, gdy konieczna jest precyzyjna kontrola nad przepływami dokumentów, szczególnie w środowiskach o rygorystycznych kryteriach przetwarzania. Jasne udokumentowanie tej wersji karty zapewni, że użytkownicy w pełni zrozumieją jej zastosowanie i będą mogli skutecznie zintegrować ją z codziennymi operacjami, zwiększając zarówno zgodność, jak i efektywność przetwarzania dokumentów.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot -->

### Przykład pojedynczego statusu

**Konfiguracja:** Wybierz operatora **Jest** i status **Oczekujące na zatwierdzenie**. Dodaj następującą akcję przeglądu odpowiednią dla tego statusu.

**Oczekiwany wynik i kontrprzykład:** Warunek jest prawdziwy dla dokumentu o statusie **Oczekujące na zatwierdzenie**; dla dokumentu o statusie **Gotowy do walidacji** ma wartość false. Użyj aktualnie wybranego statusu z Twojej wersji. Zmiana statusu sama w sobie nie powoduje eksportu dokumentu.

To jest ilustracyjna konfiguracja testu i oczekiwany wynik; nie zostało ono wykonane. Skorzystaj z danych i odbiorców skonfigurowanych w Twojej organizacji testowej.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pl.mp4" %}

**Film:** Karta: Status dokumentu jest / nie jest · 0:41 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Status dokumentu jest / nie jest** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pl.mp4#t=0.25)

Karta Status dokumentu sprawdza status dokumentu w chwili, gdy działa Workflow. Wybierz Jest albo Nie jest, a potem status, na przykład Gotowy do walidacji. Nie jest pasuje do każdego innego statusu.

**Przykład: przypisz tylko, gdy gotowy do walidacji** · [0:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pl.mp4#t=19.183)

Na przykład faktury są przypisywane tylko wtedy, gdy są gotowe do walidacji: karta Kiedy dla faktur, potem Status dokumentu jest Gotowy do walidacji, potem karta przypisania. W każdym innym statusie dokument nie dociera do przypisania.

</details>

**Powiązane instrukcje** · [Zmiana statusu bez ponownego uruchamiania Workflow](../../../workflow-learning-path/status-and-reentry.md) · [Kiedy uruchamia się mój workflow?](../../../workflow-learning-path/workflow-execution-model.md)
