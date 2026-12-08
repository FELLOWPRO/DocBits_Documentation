# Walidacja dla każdego typu dokumentu

Administratorzy decydują dla każdego typu dokumentu, czy DocBits waliduje przychodzące e-faktury i czy nieudana kontrola blokuje dokument. Każda zmiana jest potwierdzana i zapisywana w [dzienniku zmian](validation-change-log.md).

> Te ustawienia mogą zmieniać tylko **administratorzy organizacji**.

## Tabela

Przejdź do **Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne → Walidacja e-faktury**. Zakładka **Zasady i polityka** zaczyna się od tabeli **Walidacja dla każdego typu dokumentu**.

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-pl.png" alt="Tabela Walidacja dla każdego typu dokumentu z przełącznikami Włączony i Bloking oraz akceptowanymi wersjami i profilami w wierszu Invoice"><figcaption><p>Tabela z przełącznikami Włączony i Bloking.</p></figcaption></figure>

Tabela ma cztery kolumny: **Typ Dokumentu**, **Włączony**, **Bloking** i **Akceptowane Wersje I Profile**. Typy dokumentów są pokazane z nazwami wyświetlanymi, na przykład Faktura lub Nota kredytowa.

| Przełącznik | Co robi |
| ----------- | ------- |
| **Włączony** | DocBits waliduje każdą przychodzącą e-fakturę tego typu dokumentu i zapisuje [raport walidacyjny](validation-report.md). |
| **Bloking** | Wynik będący błędem zatrzymuje dokument. Dokument dostaje status **Błąd**. Gdy blokowanie jest wyłączone, DocBits zapisuje raport, a dokument przechodzi dalej. **Bloking** możesz włączyć tylko wtedy, gdy włączony jest **Włączony**. |

Oba przełączniki pokazują **Włączony** lub **Wyłączony**. Kolumna **Akceptowane Wersje I Profile** pokazuje akceptowane wersje XRechnung i profile ZUGFeRD / Factur-X obowiązujące dla typu dokumentu, ustawione na stronie [Konfiguracja walidacji i akceptowane wersje](validation-setup.md). Jeśli typ dokumentu ma ustawienia dla podtypów, tabela pokazuje obok niego uwagę „Ustawienia podtypu zastępują tę zasadę.".

Kiedy zmieniać: włącz **Włączony** dla typów dokumentów, które regularnie przychodzą jako e-faktury. Włącz **Bloking**, gdy ufasz regułom i chcesz zatrzymywać nieprawidłowe faktury, zanim trafią do Twojego procesu. Ryzyko **Bloking**: faktury z błędem nie są przetwarzane, dopóki nie zostaną poprawione lub odrzucone, więc jeśli nie masz pewności, zacznij z wyłączonym **Bloking** (zobacz **Migracja / Testowanie** w kreatorze konfiguracji).

## Zmiana ustawienia

1. Wybierz przełącznik, który chcesz zmienić.
2. DocBits pokazuje okno **Potwierdź zmianę walidacji** z typem dokumentu i zmianą, na przykład _Invoice: Bloking → Wyłączony_, oraz wiersz informujący, co się stanie, na przykład „Dokumenty z błędami nie są już blokowane. Raport nadal jest zapisywany.".

<figure><img src="../../../../../.gitbook/assets/einvoice-confirm-dialog-20261207-pl.png" alt="Okno Potwierdź zmianę walidacji dla Invoice: Bloking → Wyłączony, z przyciskami Anulować i Potwierdź zmianę"><figcaption><p>Każda zmiana wymaga potwierdzenia</p></figcaption></figure>

3. Przeczytaj informację: **Zapisane już raporty nie ulegają zmianie.**. Zmiana dotyczy tylko nowych sprawdzeń, również w przypadku ponownego uruchomienia przetwarzania dokumentu.
4. Wybierz **Potwierdź zmianę** albo **Anulować**, aby zachować dotychczasowe ustawienie.

Jeśli nie masz uprawnień, DocBits pokazuje komunikat, że wymagany jest administrator organizacji, i nic się nie zmienia.

## Powiązane strony

* [Walidacja e-faktur](./)
* [Dziennik zmian](validation-change-log.md)
* [Konfiguracja walidacji i akceptowane wersje](validation-setup.md)
* [Raport walidacyjny](validation-report.md)
* [Włączanie lub wyłączanie walidacji e-faktur](../#włączanie-lub-wyłączanie-walidacji-e-faktur)
