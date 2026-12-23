# Potwierdzona data dostawy

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>Wersja 3</p></figcaption></figure>

## **Cel**

Ta karta porównuje potwierdzone daty dostawy na fakturach lub dokumentach wysyłkowych z zaakceptowanymi datami dostawy w tabeli wyszukiwania danych podstawowych.

## **Elementy karty**

1. **Operator**
   * **Description:** Określa warunek porównania potwierdzonej daty dostawy z zaakceptowaną datą dostawy.
   * **Options:**
     * **Is:** Potwierdza, że data dostawy jest zgodna z zaakceptowaną datą dostawy w danych podstawowych.
     * **Is Not:** Zapewnia, że data dostawy nie jest zgodna z zaakceptowaną datą dostawy w danych podstawowych.
2. **Master Data Table Lookup**
   * **Description:** Wskazuje tabelę referencyjną zawierającą zaakceptowane daty dostawy do porównania.
   * **Detail:** Tabela jest określona przez parametr **Master Data Table** i może zawierać dodatkowe metadane, takie jak numery zamówień lub regiony dostawy.

## **Działanie**

* **Date Comparison:** System porównuje potwierdzoną datę dostawy z faktury lub dokumentu wysyłkowego z zaakceptowaną datą dostawy w podanej tabeli wyszukiwania danych podstawowych.
* **Action Execution:** Na podstawie wyniku porównania karta może wyzwalać dalsze działania, takie jak powiadomienia.

## **Konfiguracja**

* Aby skonfigurować tę kartę, użytkownicy wybierają pole reprezentujące potwierdzoną datę dostawy w dokumencie i wskazują tabelę wyszukiwania danych podstawowych zawierającą zaakceptowane daty dostawy. Następnie wybiera się operator określający sposób porównania obu dat (na przykład **Is** lub **Is Not**).

## **Przykładowy scenariusz**

* Faktura podaje potwierdzoną datę dostawy 10 czerwca, a tabela wyszukiwania danych podstawowych wskazuje zaakceptowaną datę dostawy 15 czerwca. Za pomocą operatora **Is Not** karta oznacza rozbieżność do przeglądu, co pozwala zespołowi logistycznemu ustalić przyczynę i odpowiednio dostosować harmonogram.

**Powiązane instrukcje** · [Jasne określenie tolerancji i kierunku odniesienia PO](../../../workflow-learning-path/tolerances-and-po.md) · [Karty PO Matching — kompletny przewodnik](../../po-matching-complete-guide.md)
