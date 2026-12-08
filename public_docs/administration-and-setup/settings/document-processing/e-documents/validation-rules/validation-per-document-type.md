# Walidacja dla każdego typu dokumentu

Administratorzy decydują dla każdego typu dokumentu, czy DocBits waliduje przychodzące e-faktury i czy nieudana kontrola blokuje dokument. Każda zmiana jest potwierdzana i zapisywana w [dzienniku zmian](validation-change-log.md).

> Te ustawienia mogą zmieniać tylko **administratorzy organizacji**.

## Tabela

Przejdź do **Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne → Walidacja e-faktur**. Zakładka **Zasady i polityka** zaczyna się od tabeli **Walidacja dla każdego typu dokumentu**.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-pl-20261104.png" alt="Walidacja i blokowanie według typu dokumentu"><figcaption><p>Tabela z przełącznikami Włączony i Blocking.</p></figcaption></figure>

Tabela ma cztery kolumny: **Document Type**, **Włączony**, **Blocking** i **Accepted Versions And Profiles**. Typy dokumentów są pokazane z nazwami wyświetlanymi, na przykład Faktura lub Nota kredytowa.

| Przełącznik | Co robi |
| ----------- | ------- |
| **Włączony** | DocBits waliduje każdą przychodzącą e-fakturę tego typu dokumentu i zapisuje [raport walidacyjny](validation-report.md). |
| **Blocking** | Wynik będący błędem zatrzymuje dokument. Dokument dostaje status **Error**. Gdy blokowanie jest wyłączone, DocBits zapisuje raport, a dokument przechodzi dalej. **Blocking** możesz włączyć tylko wtedy, gdy włączony jest **Włączony**. |

Oba przełączniki pokazują **On** lub **Off**. Kolumna **Accepted Versions And Profiles** pokazuje akceptowane wersje XRechnung i profile ZUGFeRD / Factur-X obowiązujące dla typu dokumentu, ustawione na stronie [Konfiguracja walidacji i akceptowane wersje](validation-setup.md). Jeśli typ dokumentu ma ustawienia dla podtypów, tabela pokazuje obok niego uwagę „Subtype settings override this policy.".

Kiedy zmieniać: włącz **Włączony** dla typów dokumentów, które regularnie przychodzą jako e-faktury. Włącz **Blocking**, gdy ufasz regułom i chcesz zatrzymywać nieprawidłowe faktury, zanim trafią do Twojego procesu. Ryzyko **Blocking**: faktury z błędem nie są przetwarzane, dopóki nie zostaną poprawione lub odrzucone, więc jeśli nie masz pewności, zacznij z wyłączonym **Blocking** (zobacz **Migration / Testing** w kreatorze konfiguracji).

## Zmiana ustawienia

1. Wybierz przełącznik, który chcesz zmienić.
2. DocBits pokazuje okno **Confirm validation change** z typem dokumentu i zmianą, na przykład _Invoice: Blocking → On_, oraz wiersz informujący, co się stanie, na przykład „New documents of this type are checked.".

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-confirm-pl.png" alt="Okno Confirm validation change"><figcaption><p>Każda zmiana wymaga potwierdzenia</p></figcaption></figure>

3. Przeczytaj informację: **Already saved reports do not change.** (zapisane już raporty nie ulegają zmianie). Zmiana dotyczy tylko nowych sprawdzeń, również w przypadku ponownego uruchomienia przetwarzania dokumentu.
4. Wybierz **Confirm change** albo **Cancel**, aby zachować dotychczasowe ustawienie.

Jeśli nie masz uprawnień, DocBits pokazuje komunikat, że wymagany jest administrator organizacji, i nic się nie zmienia.

## Powiązane strony

* [Walidacja e-faktur](./)
* [Dziennik zmian](validation-change-log.md)
* [Konfiguracja walidacji i akceptowane wersje](validation-setup.md)
* [Raport walidacyjny](validation-report.md)
* [Włączanie lub wyłączanie walidacji e-faktur](../#włączanie-lub-wyłączanie-walidacji-e-faktur)
