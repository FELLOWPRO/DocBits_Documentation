# Zmień status na

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>Wersja 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>Wersja 3</p></figcaption></figure>

## Cel

Karta **Change Status to** ustawia dokument na nowy status, na przykład aby wysłać go do zatwierdzenia lub oznaczyć jako odrzucony. Znajdziesz ją w workflow designer pod **Then → Status**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pl.mp4" %}

**Wideo:** karta zmiany statusu i zapobieganie pętli · 0:44 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/en.vtt)

<details>

<summary>Transkrypcja</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/en.mp4#t=0.25)

Karta Change status ustawia dokument na nowy status, na przykład Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/en.mp4#t=10.116)

Trigger workflows decyduje, co dzieje się dalej. Gdy jest włączone, a nowy status należy do tych, które uruchamiają Workflows, na przykład Ready for validation, Workflows uruchamiają się ponownie dla tego dokumentu.

**Wyłączone: brak pętli** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/en.mp4#t=23.05)

Jeśli Workflow ustawia status, który ponownie uruchamia ten sam Workflow, może on wpaść w pętlę. Wyłącz Trigger workflows, gdy zmiana statusu nie powinna uruchamiać żadnych Workflows.

**Przykład: odrzucenie, brak nowego startu** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/en.mp4#t=35.416)

Na przykład: kontrola się nie udaje, ta karta ustawia status na Rejected z wyłączonym Trigger workflows, więc nic nie startuje ponownie.

</details>

## Ustawienia

### Status

Status, który otrzymuje dokument. Do wyboru:

| Status | Znaczenie |
| --- | --- |
| **Error** | Dokument jest oznaczony jako mający błąd. |
| **Rejected** | Dokument jest odrzucony. |
| **Ready for validation** | Dokument czeka, aż użytkownik sprawdzi go podczas walidacji. |
| **Pending Approval** | Dokument czeka na zatwierdzenie. |
| **Pending second approval** | Dokument czeka na drugie zatwierdzenie. |
| **Archived** | Dokument jest przenoszony do archiwum. Po przywróceniu odzyskuje poprzedni status. |
| **Finished** | Przetwarzanie dokumentu jest zakończone. |
| **Exported** | Dokument został wyeksportowany, ale pozostaje otwarty, na przykład po to, aby można było odesłać go jeszcze do zatwierdzenia. |

Ustawienie statusu nie wykonuje kroku, który się za nim kryje. Na przykład **Pending second approval** nie oznacza, że ktoś udzielił pierwszego zatwierdzenia.

### Trigger Workflows (tylko wersja 3)

Decyduje, czy zmiana statusu może uruchamiać Workflows.

* **false:** ta zmiana statusu nie uruchamia żadnego Workflow. Użyj tej opcji, chyba że inny Workflow ma kontynuować pracę z dokumentem w jego nowym statusie.
* **true:** DocBits uruchamia Workflows, których warunki pasują do dokumentu w jego nowym statusie. Startują one po zakończeniu bieżącego Workflow. Karta na nie nie czeka i nie pokazuje, czy się powiodły; zobacz Workflow log.

Zawsze wybierz wartość. Przy **true** upewnij się, że Workflow zawierający tę kartę sam nie pasuje do nowego statusu, bo w przeciwnym razie uruchomi się po raz drugi. Zobacz [Zmiana statusu bez ponownego uruchamiania Workflow](../../../workflow-learning-path/status-and-reentry.md).

## Wersje karty

| Wersja | Ustawienia | Uruchamia Workflows po zmianie |
| --- | --- | --- |
| **1** | Status | Tak, zawsze |
| **2** | Status | Tak, zawsze |
| **3** | Status, Trigger Workflows | Tylko z **Trigger Workflows** = **true** |

Wersje 1 i 2 działają tak samo. Wersja 3 dodaje **Trigger Workflows**, dzięki czemu możesz zdecydować, czy nowy status uruchamia inne Workflows. W nowych Workflows używaj wersji 3. Jeśli istniejącą kartę przełączysz z wersji 3 z powrotem na starszą wersję, **Trigger Workflows** przestaje obowiązywać i każda zmiana statusu może ponownie uruchamiać Workflows.

## Warto wiedzieć

* **Ten sam status, brak efektu.** Jeśli dokument ma już wybrany status, nic się nie zmienia i żaden Workflow nie startuje.
* **Archived nigdy nie uruchamia Workflows**, w żadnej wersji.
* **Webhooks nie są objęte zmianą.** Webhooks dla zmian statusu są wysyłane niezależnie od tego, co wybierzesz w **Trigger Workflows**.
* **Zmiana może zostać odrzucona.** Jeśli Twoja organizacja blokuje zakończone dokumenty, dokument w statusie **Finished** można przenieść tylko do **Archived** lub **Error**. Każda inna zmiana jest odrzucana, status pozostaje bez zmian, a Workflow log pokazuje błąd.
* **Testy tylko symulują.** W teście karty lub w Advanced Test w workflow designer kolejne karty widzą nowy status, ale status nie jest zapisywany i żaden Workflow nie startuje.

## Przykład

**Cel:** po kontrolach wysłać fakturę do zatwierdzenia.

1. Warunki: **Document type** to _Invoice_ i **Document status** **Is** **Ready for validation**.
2. **Change Status to** (wersja 3): **Status** = **Pending Approval**, **Trigger Workflows** = **false**.

**Wynik:** faktura przechodzi do **Pending Approval** i czeka na zatwierdzenie. Zmiana nie uruchamia żadnego innego Workflow, a ten Workflow nie uruchamia się ponownie, bo dokument nie ma już statusu **Ready for validation**.
