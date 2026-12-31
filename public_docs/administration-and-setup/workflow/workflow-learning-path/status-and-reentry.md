---
description: >-
  Użyj karty Change Status to, aby zmiana statusu nie uruchamiała ponownie
  tego samego workflow.
---

# Zmiana statusu bez ponownego uruchamiania Workflow

Gdy dokument otrzymuje nowy status, DocBits uruchamia workflow przeznaczone dla tego statusu. Może to obejmować workflow, który właśnie zmienił status. Jeśli jego warunki nadal pasują, uruchamia się ponownie i tworzy drugie zadanie lub eksport.

Ta strona pokazuje, jak skonfigurować workflow, aby każdy dokument przechodził przez niego tylko raz.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pl.mp4" %}

**Film:** karta Change status i zapobieganie pętli · 0:44 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pl.mp4#t=0.25)

Karta Change status ustawia dokument na nowy status, na przykład Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pl.mp4#t=10.116)

Trigger workflows decyduje, co dzieje się dalej. Gdy jest włączone, a nowy status należy do tych, które uruchamiają workflow — na przykład Ready for validation — workflow uruchamiają się ponownie dla tego dokumentu.

**Wyłączone: brak pętli** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pl.mp4#t=23.05)

Jeśli workflow ustawia status, który ponownie uruchamia ten sam workflow, może działać w pętli. Wyłącz trigger workflows, gdy zmiana statusu nie powinna uruchamiać żadnego workflow.

**Przykład: odrzucenie, brak nowego uruchomienia** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pl.mp4#t=35.416)

Na przykład: kontrola nie przechodzi, ta karta ustawia status Rejected z wyłączonym trigger workflows, więc nic nie uruchamia się ponownie.

</details>

## Ustawienie, które ma znaczenie

Karta [Change Status to](../cards-overview/then/status/change-status-to.md) ustawia nowy status. Jej ustawienie **Trigger Workflows** decyduje o tym, czy ta zmiana statusu może uruchamiać workflow:

* **false:** żaden workflow nie jest uruchamiany. Używaj tej wartości, chyba że inny workflow ma dalej przetwarzać dokument.
* **true:** DocBits uruchamia workflow, których warunki pasują do dokumentu w jego nowym statusie. Może to obejmować workflow, który wykonał zmianę.

Strona karty opisuje wszystkie statusy i wersje karty.

## Które workflow uruchamiają się po zmianie statusu

Gdy **Trigger Workflows** ma wartość **true**, DocBits sprawdza każdy włączony workflow i weryfikuje jego warunki dotyczące typu dokumentu i statusu, na przykład karta **Document status**. Workflow uruchamia się, jeśli dokument w nowym statusie pasuje.

Workflow, który nie sprawdza statusu, pasuje do **każdego** statusu. Gdy więc sam zmienia status, nowy status uruchamia go ponownie.

Zmiana dokumentu na status, który już ma, nic nie robi: status pozostaje, a żaden workflow się nie uruchamia.

## Przykład: jedno uruchomienie a dwa

Zasada: gdy workflow wykonał już swoją pracę, jego własne warunki nie mogą dłużej pasować.

<figure><img src="../../../.gitbook/assets/status-change-runs-once-vs-twice-pl.png" alt="Two workflows, both with Trigger Workflows set to true. Left: the condition checks Type is Invoice and status is Ready for validation. After the change to Pending Approval the condition no longer matches, the workflow is not started again, result 1 task. Right: the condition only checks Type is Invoice. The new status starts the workflow a second time, it creates a second task and sets Pending Approval again, which changes nothing. Result 2 tasks." width="800"><figcaption><p>Ten sam workflow z warunkiem statusu i bez niego</p></figcaption></figure>

Po prawej stronie workflow uruchamia się drugi raz i tworzy duplikat zadania. Zatrzymuje się tylko dlatego, że druga zmiana statusu ustawia status, który dokument już ma.

**Dwa workflow mogą uruchamiać się nawzajem.** Jeśli jeden workflow ustawia **Pending Approval**, a drugi przywraca dokument do **Ready for validation**, oba z wartością **true**, to uruchamiają się nawzajem stale. Nadaj każdemu workflow warunek na status, od którego zaczyna, i używaj **true** tylko tam, gdzie jest to potrzebne.

## Konfiguracja krok po kroku

1. **Użyj wersji 3 karty Change Status to.** Starsze wersje nie mają ustawienia **Trigger Workflows** (zobacz [Card versions](../cards-overview/then/status/change-status-to.md#wersje-karty)).
2. **Sprawdź status początkowy.** Dodaj kartę **And** **Document status** (w **And → Status**) i ustaw ją na **Is** **Ready for validation**. Zobacz [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md). Jeśli sam status nie mówi, czy krok jest zakończony, sprawdź też pole, które workflow wypełnia po zakończeniu.
3. **Dodaj działanie**, na przykład utworzenie zadania lub eksport dokumentu.
4. **Dodaj Change Status to** i wybierz następny status, na przykład **Pending Approval**.
5. **Wybierz Trigger Workflows.** Zacznij od **false**. Wybierz **true** tylko wtedy, gdy inny workflow ma kontynuować z nowym statusem.
6. **Wypróbuj na prawdziwym dokumencie.** Sprawdź, że utworzono dokładnie jedno zadanie lub jeden eksport i że dokument ma nowy status.

{% hint style="info" %}
Testy w projektancie workflow tylko symulują zmianę statusu. Status nie jest zapisywany i żaden inny workflow nie jest uruchamiany. Aby zobaczyć prawdziwe zachowanie, użyj prawdziwego dokumentu.
{% endhint %}

## Wbudowane zabezpieczenie

DocBits ogranicza szkody, gdy workflow uruchamiają się nawzajem bez końca:

* **Jedno wykonanie workflow naraz na dokument.** Wykonania dla tego samego dokumentu czekają na siebie, a każde z nich widzi dokument w stanie, w jakim zostawiło go poprzednie.
* **Limit wykonań.** Domyślnie ten sam workflow wykonuje się maksymalnie 50 razy na jednym dokumencie. Potem DocBits przestaje go uruchamiać dla tego dokumentu.

Te limity zatrzymują powtarzanie dopiero po pewnym czasie, ale do tej chwili może już istnieć wiele zadań lub eksportów. Warunek na status jest tym, co temu zapobiega. Jeśli duplikat byłby prawdziwym problemem, sprawdzaj go też przed wykonaniem działania, na przykład czy dla dokumentu nie istnieje już otwarte zadanie.

## Powiązane

* [Change Status to](../cards-overview/then/status/change-status-to.md): karta, jej statusy i wersje
* [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md): sprawdzanie statusu dokumentu w warunku
* [Kiedy uruchamia się mój workflow?](workflow-execution-model.md)
* [Przegląd ścieżki nauki](./)
