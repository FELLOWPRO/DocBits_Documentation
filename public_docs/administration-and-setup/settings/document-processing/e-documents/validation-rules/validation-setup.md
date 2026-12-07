# Konfiguracja walidacji i akceptowane wersje

Ta strona opisuje kreator konfiguracji, akceptowane wersje XRechnung oraz akceptowane profile na stronie [Walidacja e-faktury](./). Te ustawienia mogą zmieniać tylko administratorzy organizacji.

## Konfiguracja walidacji

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-pl-20261104.png" alt="Akceptowane wersje XRechnung"><figcaption><p>Akceptowane wersje XRechnung.</p></figcaption></figure>

Karta **Validation Setup** pokazuje Twój bieżący profil walidacji: wynik kreatora konfiguracji, na przykład *B2G — Public Sector Receiver* (faktury od dostawców do organów publicznych). Kliknij **Edit answers**, aby uruchomić kreator ponownie. Kreator pyta o Twoją sytuację, na przykład czy otrzymujesz faktury jako odbiorca z sektora publicznego, czy jako klient biznesowy, i na podstawie odpowiedzi ustawia standard, względem którego walidowane są Twoje faktury.

## Akceptowane wersje XRechnung

Lista **Accepted XRechnung versions** pokazuje każdą wersję XRechnung. Zaznacz wersje, które akceptujesz. Faktura, której wersja nie jest zaznaczona, jest odrzucana przed jakąkolwiek inną kontrolą, z kodem wyniku `VAL-VERSION-NOT-ALLOWED`. Jeśli żadna wersja nie jest zaznaczona, filtr jest wyłączony i każda wersja jest akceptowana. Każda wersja jest oznaczona jako **current**, **deprecated** lub **EOL** wraz z datą wydania.

## Akceptowane profile

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-pl-20261104.png" alt="Akceptowane profile ZUGFeRD i Factur-X"><figcaption><p>Akceptowane profile ZUGFeRD i Factur-X.</p></figcaption></figure>

Wybierz, które **profile** akceptujesz (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)), używając przycisków **Accept all** / **Clear**, a następnie **Save**.

Profile opisują, ile danych zawiera e-faktura, od minimalnego (BASIC WL) do rozszerzonego (EXTENDED). Akceptuj profile, które faktycznie wysyłają Twoi dostawcy i które Twój proces potrafi obsłużyć, a pozostałe odznacz.

## Poziomy ważności

Każda reguła walidacji ma **poziom ważności**, który decyduje, co się dzieje po jej uruchomieniu:

| Poziom ważności | Skutek |
|------|--------|
| **FATAL** | Błąd jest tak poważny, że dalsze kontrole nie są możliwe, więc DocBits zatrzymuje bieżący etap walidacji. Zablokowanie przetwarzania zależy również od ustawienia **Blocking** dla typu dokumentu. |
| **ERROR** | Błąd walidacji. Przy włączonym ustawieniu **Blocking** dokument otrzymuje status **Error**. Jest to odrębne od ręcznej czynności **Reject document**. |
| **WARNING** | Pojawia się w raporcie walidacji, ale przetwarzanie dokumentu przebiega normalnie. |
| **INFO** | Komunikat informacyjny w raporcie walidacyjnym. Nie blokuje dokumentu. |

### Co zmienia kreator

Karta **Validation Setup** otwiera ten sam kreator przyciskiem **Edit answers**. Kreator **zastępuje cały zestaw zmian poziomów ważności reguł** Twojej organizacji, łącznie z każdym nadpisaniem wykonanym w [tabeli reguł](validation-rule-severities.md). DocBits ostrzega Cię przed zapisem. Sprawdź dokładnie krok **Review and apply** i zanotuj swoje nadpisania wcześniej, jeśli chcesz je później przywrócić.

Dalej: [Poziomy ważności reguł](validation-rule-severities.md) i [Walidacja dla każdego typu dokumentu](validation-per-document-type.md).
