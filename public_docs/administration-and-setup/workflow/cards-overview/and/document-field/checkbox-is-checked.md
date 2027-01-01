# Pole wyboru jest zaznaczone

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_checkbox_is_v2.png" alt="Workflow card Document Field: Checkbox Field Name is checked: Boolean, version 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/pl.mp4" %}

**Wideo:** karta: Pole wyboru jest zaznaczone · 0:37 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/en.vtt)

<details>

<summary>Transkrypcja</summary>

**Pole wyboru jest zaznaczone** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/en.mp4#t=0.25)

Karta Pole wyboru sprawdza pole wyboru w dokumencie. Wybierz pole, na przykład Special handling, oraz to, czy powinno być zaznaczone, czy niezaznaczone.

**Puste oznacza niezaznaczone** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/en.mp4#t=16.583)

Puste pole wyboru liczy się jako niezaznaczone. Jeśli dokument nie ma takiego pola wyboru, karta idzie ścieżką błędu.

**Przykład: zaznaczenie dla Special handling** · [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/en.mp4#t=25.983)

Na przykład walidator zaznacza Special handling, a proces wysyła dokument do zespołu logistyki. Dokumenty bez zaznaczenia idą normalną ścieżką.

</details>

## Cel:

Ta karta procesu sprawdza, czy pole wyboru w dokumencie jest zaznaczone, czy niezaznaczone. Można jej użyć, aby proces kontynuował dopiero po ustawieniu znacznika w dokumencie, na przykład znacznika przeglądu.

## Części karty:

1. **Field Name**
   * **Opis:** techniczna nazwa pola wyboru w dokumencie.
   * **Szczegóły:** pole powinno być polem wyboru (Boolean) typu dokumentu.
2. **Boolean**
   * **Opis:** stan, jaki ma mieć pole wyboru.
   * **Opcje:**
     * **True:** pole wyboru powinno być zaznaczone.
     * **False:** pole wyboru powinno być niezaznaczone.

## Działanie:

* **Ocena warunku:** gdy proces dotrze do karty, odczytuje bieżącą wartość pola w dokumencie i porównuje ją z **Boolean**. Karta nie obserwuje pola w czasie i nie zmienia go.
  * Pusta wartość pola wyboru liczy się jako niezaznaczona.
  * Jeśli nie wybrano żadnej wartości **Boolean**, karta sprawdza, czy pole wyboru jest niezaznaczone.
  * Jeśli pole nie jest polem wyboru, karta odnotowuje to w Workflow log i nadal porównuje jego wartość.
* **Wykonanie akcji:**
  * **Warunek prawdziwy:**\
    Jeśli stan pola wyboru jest zgodny z **Boolean**, proces przechodzi do kolejnych kart.
  * **Warunek fałszywy:**\
    Jeśli nie jest zgodny, proces zatrzymuje się z niespełnionym warunkiem.
* **Brakujące dane:** jeśli pole nie istnieje w dokumencie, karta nie ocenia warunku. Zgłasza, że nie znaleziono pola w dokumencie, co jest innym wynikiem niż niezaznaczone pole wyboru.

## Konfiguracja:

* Kartę można dodać jako warunek And z kategorii **Document Field**. Następnie w **Field Name** wpisuje się techniczną nazwę pola wyboru i wybiera **True** lub **False**.
* **Test Card** w menu karty w Workflow Builder pozwala sprawdzić konfigurację na dokumencie z zaznaczonym polem wyboru, dokumencie z niezaznaczonym polem oraz dokumencie bez tego pola.

## Podsumowanie:

Karta procesu "Pole wyboru jest zaznaczone" zamienia pole wyboru w dokumencie w warunek procesu. Dzięki temu proces może poczekać na krok ręczny, na przykład zakończony przegląd, zanim wykonają się kolejne akcje.

**Powiązane przewodniki** · [Choose Field is, Docfield is lub Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [Zrozum i skonfiguruj karty procesu](../../../workflow-learning-path/card-reference-standard.md)
