# Walidacja e-faktur

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/pl.mp4" %}

Jeśli raport zawiera błąd, a faktura przechodzi dalej, sprawdź ustawienie blokady dla danego typu dokumentu. Gdy blokada jest wyłączona, DocBits zapisuje błąd i kontynuuje przetwarzanie.

[Walidacja dla każdego typu dokumentu](validation-per-document-type.md) · [Kody w raporcie walidacyjnym](validation-findings.md)

## Sprawdzanie e-faktur według reguł KoSIT

W przypadku XRechnung DocBits sprawdza XML w formacie UBL lub CII według schematów i reguł [KoSIT](https://github.com/itplr-kosit/validator-configuration-xrechnung). Oprócz europejskiej normy EN 16931 obowiązują wymogi niemieckie, m.in. numer referencyjny nabywcy (`BR-DE-15`).

W przypadku ZUGFeRD i Factur-X DocBits sprawdza również format PDF i sposób osadzenia pliku XML. Skan PDF bez danych faktury w XML trafia do zwykłego przetwarzania PDF. Organizacja może też określić zasady kontroli numerów IBAN i zaokrągleń.

**Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne → Walidacja e-faktury**

Przed włączeniem blokady porównaj w środowisku testowym raporty dla poprawnej faktury i jej kopii z błędem. Na czas próby wyłącz powiadomienia dla dostawcy. Sprawdź wersję zastosowanych reguł.

[Dwanaście pytań w kreatorze walidacji](validation-questions.md) · [Routing powiadomień](../notification-routing.md)

Gdy pojawi się `BR-CO-26`, odszukaj identyfikator sprzedawcy w XML. Jeśli widnieje tylko na PDF, poproś dostawcę o dodanie go do XML i ponowne przesłanie faktury.

[Raport walidacyjny](validation-report.md)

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
