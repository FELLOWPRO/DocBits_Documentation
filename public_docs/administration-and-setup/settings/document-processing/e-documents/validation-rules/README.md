# Walidacja e-faktur

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/pl.mp4" %}

Strona **Walidacja e-faktury** steruje tym, jak DocBits waliduje przychodzące e-faktury, tak aby faktury łamiące standard nie trafiały niezauważone do procesu księgowania. Opiera się na oficjalnym zestawie reguł **KoSIT XRechnung + ZUGFeRD** oraz dodatkowych kontrolach DocBits i pozwala dostosować poziom ważności każdej reguły dla Twojej organizacji. Otwórz ją w **Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne → Walidacja e-faktury** (wcześniej _Validation Rules_). Grupa **Dokumenty elektroniczne** w menu bocznym zawiera także **Akcje** oraz **Mapowanie kodów podatkowych**.

Strona ma dwie zakładki: **Zasady i polityka** (wszystkie ustawienia) oraz **Dziennik zmian** (kto co zmienił). Te ustawienia mogą zmieniać tylko administratorzy organizacji.

> Ta strona dotyczy **e-faktur** (XRechnung, ZUGFeRD, Factur-X). To nie jest to samo co **Data Validation Rules**, które sprawdzają wyodrębnione pola dokumentów.

## Co znajduje się na tej stronie

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-pl.png" alt="Strona Walidacja e-faktury, zakładka Zasady i polityka, z tabelą Walidacja dla każdego typu dokumentu oraz przełącznikami Włączony i Bloking"><figcaption><p>Walidacja i blokowanie według typu dokumentu.</p></figcaption></figure>

Zakładka **Zasady i polityka** zawiera od góry do dołu: tabelę **Walidacja dla każdego typu dokumentu**, kartę **Konfiguracja walidacji**, karty **Zaakceptowane wersje XRechnung** i **Akceptowane profile ZUGFiRD / Factur-X**, objaśnienie **Co oznaczają te stopnie powagi?** oraz tabelę reguł ze wszystkimi regułami.

| Temat | Co robi | Dla kogo |
| ----- | ------- | -------- |
| [Konfiguracja walidacji i akceptowane wersje](validation-setup.md) | Kreator konfiguracji, akceptowane wersje XRechnung, akceptowane profile i znaczenie każdego poziomu ważności. | Administratorzy organizacji |
| [Poziomy ważności reguł](validation-rule-severities.md) | Tabela reguł: zmiana poziomu ważności każdej reguły dla Twojej organizacji. | Administratorzy organizacji |
| [Walidacja dla każdego typu dokumentu](validation-per-document-type.md) | Włączenie walidacji (**Włączony**) i decyzja, czy nieudana kontrola zatrzymuje dokument (**Bloking**). Każda zmiana wymaga potwierdzenia. | Administratorzy organizacji |
| [Dziennik zmian](validation-change-log.md) | Każda zmiana ustawień: kiedy, kto, która reguła, z → na. | Administratorzy organizacji |
| [Ekran błędu odrzuconej e-faktury](validation-error-screen.md) | Co widzisz po przesłaniu błędnego pliku XML: wyjaśnienie, błędna linia i następny krok. | Wszyscy, którzy przetwarzają faktury |
| [Raport walidacyjny](validation-report.md) | Co widzi użytkownik, gdy faktura nie przechodzi walidacji: wyniki prostym językiem. Otwiera się z dokumentu, a nie z tej strony. | Wszyscy, którzy przetwarzają faktury |
| [Następny krok i odrzucenie dokumentu](validation-next-step-and-reject.md) | Co zrobić po przeczytaniu raportu, pobieranie raportu i **Reject document**. | Wszyscy, którzy przetwarzają faktury |
