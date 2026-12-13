# Zatwierdzenie i odrzucenie

Użyj zatwierdzania, gdy dokument musi zostać sprawdzony i zwolniony przez odpowiedzialną osobę przed eksportem, na przykład faktura wymagająca akceptacji właściciela budżetu. Przy włączonym zatwierdzaniu zwalidowany dokument czeka na decyzję zamiast trafiać prosto do eksportu. Recenzent może go zatwierdzić, odrzucić z uzasadnieniem albo, przy drugim etapie zatwierdzania, przekazać drugiemu, niezależnemu recenzentowi.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/pl.mp4" %}
Konfiguracja i test zatwierdzania faktur
{% endembed %}

[Obejrzyj z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/pl.html)

## Zanim zaczniesz

* Zdecyduj, który typ dokumentu wymaga zatwierdzania. Wszystkie ustawienia zatwierdzania dotyczą jednego typu dokumentu naraz.
* Zdecyduj, kto zatwierdza. Sam przełącznik nie przypisuje osoby: recenzenci muszą należeć do grupy z uprawnieniem do zatwierdzania na etapie, na którym pracują, a dokument musi być do nich przypisany. Zob. [Grupy, użytkownicy i uprawnienia](../../../groups-users-and-permissions/README.md).
* Zdecyduj, czy potrzebujesz drugiej, niezależnej recenzji.

## Włącz zatwierdzanie

Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz ikonę zębatki na karcie typu dokumentu, aby otworzyć **Więcej ustawień**, i rozwiń **Zatwierdzenie i odrzucenie**. Zmiany są zapisywane po zmianie przełącznika; odśwież stronę, aby sprawdzić, co zostało zapisane.

| Ustawienie | Co robi |
| --- | --- |
| **Zatwierdź przed eksportem** | Wymaga decyzji o zatwierdzeniu, zanim dokument przejdzie do eksportu. |
| **Zatwierdź przed eksportem V2** | Używa nowszego ekranu zatwierdzania. Przy włączonym V2 ekran **Ready for approval** pokazuje przebudowany formularz zatwierdzania, który może ograniczać pola dla zatwierdzającego. Pozostaw V2 wyłączone, aby zachować poprzedni ekran zatwierdzania. Zob. [Status dokumentu](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md), gdzie dokument czeka na zatwierdzenie. |
| **Drugie zatwierdzenie** | Dodaje drugi etap zatwierdzania do skonfigurowanego procesu. |
| [**Historia zatwierdzeń**](approval-history.md) | Pokazuje, kto zatwierdził lub odrzucił dokument, kiedy i z jaką notatką, na ekranie zatwierdzania i w walidacji pól. |
| [**Pieczęć zatwierdzenia**](approval-stamp.md) | Umieszcza na dokumencie pieczęć z imieniem i nazwiskiem zatwierdzającego oraz datą, gdy dokument zostanie zatwierdzony. |

Formularze, które widzą recenzenci, projektuje się na tej samej karcie; zob. [Projektowanie formularzy zatwierdzania](#projektowanie-formularzy-zatwierdzania) poniżej.

{% hint style="warning" %}
Włączenie zatwierdzania zmienia drogę każdego nowego dokumentu tego typu. Dokumenty czekają na decyzję, dopóki uprawniony recenzent nie podejmie działania, więc najpierw potwierdź recenzentów i uprawnienia. Sama historia zatwierdzeń nie dowodzi, że dokument dotarł do ERP.
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/dbdc224-approval-options-pl-20261009.png" alt="Zapisane ustawienia zatwierdzania na karcie Zatwierdzenie i odrzucenie typu dokumentu"><figcaption><p>Ustawienia zatwierdzania typu dokumentu.</p></figcaption></figure>

## Sprawdź proces na dokumentach testowych

Zanim użyjesz procesu na żywych dokumentach, przepuść dokument testowy przez każdy etap:

1. Przypisz pierwszemu i drugiemu recenzentowi osobne grupy z uprawnieniem do ich etapu i przypisz im dokument.
2. Jako pierwszy recenzent sprawdź dokument, dodaj notatkę i zatwierdź. Dokument powinien nadal czekać na drugie zatwierdzenie, a to konto nie może mieć możliwości wykonania drugiego etapu.
3. Przypisz czekający dokument drugiemu recenzentowi, sprawdź go i zatwierdź z osobną notatką.
4. Otwórz historię zatwierdzeń i zweryfikuj obu recenzentów, czasy i notatki.
5. Odrzuć osobny dokument testowy z uzasadnieniem i zweryfikuj tę decyzję po odświeżeniu. Pierwsze zatwierdzenie, oczekujące drugie zatwierdzenie i odrzucenie to różne wyniki, a wartości faktury muszą pozostać niezmienione po każdej decyzji.

## Projektowanie formularzy zatwierdzania

Każdy etap zatwierdzania pokazuje recenzentowi własny formularz. Zaprojektuj formularz, zanim włączysz etap, aby recenzent widział właściwe pola we właściwej kolejności.

Przy włączonym **Zatwierdź przed eksportem** panel pokazuje link obok każdego etapu zatwierdzania. Wybierz link, aby otworzyć kreator formularza:

| Link w panelu | Obok | Formularz widoczny dla recenzenta |
| --- | --- | --- |
| **DESIGN APPROVAL FORM** | **Zatwierdź przed eksportem** | Standardowy formularz zatwierdzania dla dokumentu oczekującego na zatwierdzenie. |
| **DESIGN APPROVAL FORM V2** | **Zatwierdź przed eksportem V2** | Formularz zatwierdzania dla nowszego ekranu zatwierdzania. |
| **DESIGN SECOND APPROVAL FORM** | **Drugie zatwierdzenie** | Formularz drugiego etapu zatwierdzania. |
| **DESIGN IN REVIEW FORM** | własny wiersz, widoczny, gdy włączone jest **Zatwierdź przed eksportem** | Formularz, z którego recenzent korzysta podczas sprawdzania dokumentu w przeglądzie. |
| **DESIGN REJECT FORM** | własny wiersz | Formularz, z którego recenzent korzysta, aby odrzucić dokument i zapisać uzasadnienie. |

Link pojawia się tylko wtedy, gdy odpowiedni etap jest włączony. Wiersz **Design In Review Form** jest wyświetlany, dopóki włączone jest **Zatwierdź przed eksportem**; wiersz **Design Reject Form** jest zawsze dostępny w panelu.

Wybranie linku otwiera **kreator formularza**. To ten sam kreator, którego używa się do układów dokumentów: górny pasek zaczyna się selektorem pochodzenia językowego (tutaj **DEFAULT**), po którym następuje kolorowa plakietka z nazwą edytowanego formularza — **Approval**, **Review** lub **Reject**. Lewy panel ma trzy karty:

- **Settings** (ikona zębatki) — steruje zachowaniem formularza: **Show Tab Index** i **Auto generate tab index** dla kolejności tabulacji, **Disable Extraction** oraz **Validation time spent counter**.
- **Elements** — rozwiń **GROUPS**, **FIELDS** i **FORM ELEMENTS** i przeciągnij potrzebne elementy na obszar roboczy. **Fields** zawiera pola dokumentu; **Form Elements** zawiera elementy sterujące umieszczane w formularzu, takie jak **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** i **Button**, a także elementy zatwierdzającego **Document Approver** i **Second Approver**.
- **Properties** — zaznacz coś na obszarze roboczym, aby zmienić etykietę, rozmiar, kolor i inne ustawienia.

Górny pasek oferuje też **Use default template**, aby odrzucić zmiany, **Edit JSON**, aby pracować bezpośrednio na definicji formularza, oraz **Save**. Zapis przechowuje formularz tylko dla danego etapu i typu dokumentu, więc formularz zatwierdzania, formularz przeglądu i formularz odrzucenia są rozdzielone i żaden z nich nie zmienia układu dokumentu.

Przegląd paneli znajdziesz w [Nawigacja w Menedżerze Układów](../../layout-manager/navigating-the-layout-manager.md), a co robi zapis, w [Zapisywanie i stosowanie zmian](../../layout-manager/save-and-apply-changes.md).

## Powiązane strony

- [Grupy, użytkownicy i uprawnienia](../../../groups-users-and-permissions/README.md)
- [Historia zatwierdzeń](approval-history.md)
- [Pieczęć zatwierdzenia](approval-stamp.md)

**Kto zatwierdza w drugim etapie?** · [Zatwierdzanie i przepływ pracy](../../../../../../practice/50-cases.md#set-5)
