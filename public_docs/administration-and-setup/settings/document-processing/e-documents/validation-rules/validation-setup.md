# Konfiguracja walidacji i akceptowane wersje

Ta strona opisuje kreator konfiguracji, akceptowane wersje XRechnung oraz akceptowane profile ZUGFeRD / Factur-X na stronie [Walidacja e-faktur](./) (**Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne → Walidacja e-faktury**, zakładka **Zasady i polityka**). Te ustawienia mogą zmieniać tylko administratorzy organizacji.

[Dwanaście pytań w kreatorze walidacji](validation-questions.md)

## Konfiguracja walidacji

Karta **Konfiguracja walidacji** pokazuje Twój bieżący profil walidacji i jego status (na przykład **Zapisano** oraz _B2G — Odbiorca sektora publicznego_). Kliknij **Edytuj odpowiedzi**, aby uruchomić kreator konfiguracji. Kreator ma dwa kroki: **Setup** i **Review**.

W kroku **Setup** wybierasz jeden z pięciu szybkich profili:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-pl.png" alt="Krok 1 kreatora walidacji z pięcioma szybkimi profilami"><figcaption><p>Krok 1 kreatora: pięć szybkich profili.</p></figcaption></figure>

| Szybki profil | Sytuacja biznesowa | Co ustawia |
| ------------- | ------------------ | ---------- |
| **B2G — Odbiorca sektora publicznego** | Otrzymujesz faktury XRechnung jako niemiecki podmiot sektora publicznego. | XRechnung 2.2, 2.3, 3.0 · XRECHNUNG. Blokada i powiadomienia włączone. |
| **B2B Krajowe — Standardowe niemieckie B2B** (domyślny) | Zwykłe faktury między przedsiębiorstwami w Niemczech. | XRechnung 2.0–2.3, 3.0 · BASIC, EN 16931, EXTENDED, XRECHNUNG. Blokada wyłączona. |
| **B2B UE Transgraniczne** | Faktury od dostawców z innych krajów UE. | Surowsze kontrole identyfikacji i podatków, złagodzone kontrole bankowe (niemieckie IBAN-y nie są wymagane), nie blokuje. |
| **Migracja / Testowanie** | Zaczynasz od e-faktur i chcesz, aby dostawcy mogli się dostosować bez utraty faktur. | Możesz sprawdzić raport podczas dalszego przetwarzania. |
| **Niestandardowe — odpowiedz na szczegółowe pytania** | Żaden z powyższych nie pasuje. | Zaczyna od bazy B2B Krajowe i prowadzi przez szczegółowe pytania (format dokumentu, dane bankowe, podatki, identyfikacja, zachowanie). |

W kroku **Review** widzisz, co walidator będzie egzekwował po zapisaniu: kategorie reguł, akceptowane wersje i profile oraz zachowanie dotyczące blokowania i powiadomień. Wybierz **Save & apply**, aby to aktywować.

{% hint style="warning" %}
Kreator zachowuje ręcznie ustawione poziomy ważności. Przed zapisaniem sprawdź wersje, profile, blokadę i powiadomienia. Wcześniejsze raporty pozostają bez zmian. [Poziomy ważności reguł](validation-rule-severities.md)
{% endhint %}

Jeśli nie masz pewności, zacznij od **B2B Krajowe** (niczego nie blokuje), a **Bloking** włącz później dla poszczególnych typów dokumentów, zobacz [Walidacja dla każdego typu dokumentu](validation-per-document-type.md).

## Akceptowane wersje XRechnung

Karta **Zaakceptowane wersje XRechnung** wymienia wersje XRechnung. Każda wersja ma odznakę **aktualny**, **przestarzały** lub **EOL** (koniec wsparcia), datę wydania i uwagę. Zaznacz akceptowane wersje i wybierz **Zapisz**.

* **Cel:** wykluczenie wersji, których Twój proces lub ERP nie potrafi obsłużyć albo które są przestarzałe.
* `VAL-VERSION-NOT-ALLOWED`. Wybierz wersje używane przez dostawców. Wykluczona wersja zatrzymuje walidację przed sprawdzeniem schematu.
* Wybór `3.0.2` obejmuje rodzinę `3.0`.
* **Akceptuj wszystko:** akceptuje każdą wersję, także dodane później. Jest zapisywane od razu, bez **Zapisz**. Jest to ustawienie domyślne, jeśli nigdy nie skonfigurowano polityki.
* **Co najmniej jeden wpis:** nie można zapisać pustego wyboru. Jeśli chcesz zaakceptować wszystko, użyj **Akceptuj wszystko**.
* Używaj 4.0 Preview tylko do testów. `VAL-VERSION-NO-BUNDLE` oznacza, że DocBits nie sprawdził schematu ani reguł biznesowych. [Kody w raporcie walidacyjnym](validation-findings.md)

## Akceptowane profile ZUGFeRD / Factur-X

Karta **Akceptowane profile ZUGFiRD / Factur-X** działa jak karta wersji. Profile opisują, ile danych zawiera faktura, od minimalnego do rozszerzonego:

| Profil | Znaczenie |
| ------ | --------- |
| **MINIMUM** | Tylko podstawowe dane nagłówka. Odznaka **nie EN 16931**. |
| **BASIC WL** | Dane nagłówka bez pozycji faktury. Odznaka **nie EN 16931**. |
| **BASIC** | Dane nagłówka i pozycje faktury. |
| **EN 16931 / COMFORT** | Pełny standard europejski. |
| **EXTENDED** | Standard wraz z rozszerzeniami. |
| **XRECHNUNG (CIUS)** | Niemiecki wariant dla sektora publicznego. |

Wykluczony profil powoduje `VAL-PROFILE-NOT-ALLOWED`. Ten wybór nie dotyczy XRechnung UBL.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-pl.png" alt="Karta Konfiguracja walidacji i karta Zaakceptowane wersje XRechnung z polami wyboru wersji"><figcaption><p>Akceptowane wersje XRechnung.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-pl.png" alt="Karta Akceptowane profile ZUGFiRD / Factur-X z polami wyboru profili"><figcaption><p>Akceptowane profile ZUGFeRD i Factur-X.</p></figcaption></figure>

## Poziomy ważności

Każda reguła walidacji ma **poziom ważności**, który decyduje, co się dzieje po jej uruchomieniu. Te same nazwy są pokazane na karcie **Co oznaczają te stopnie powagi?** na stronie:

| Poziom ważności | Skutek |
| --------------- | ------ |
| **Błąd krytyczny** | Natychmiast zatrzymuje walidację. Żadna dalsza kontrola nie jest wykonywana. To, czy dokument zostanie zablokowany, zależy także od ustawienia **Bloking** typu dokumentu. |
| **Błąd** | Jeśli raport zawiera błąd, a faktura przechodzi dalej, sprawdź ustawienie blokady dla danego typu dokumentu. Gdy blokada jest wyłączona, DocBits zapisuje błąd i kontynuuje przetwarzanie. |
| **Ostrzeżenie** | Pojawia się w raporcie walidacyjnym, ale dokument przechodzi dalej w potoku normalnie. |
| **Informacje** | Zapisywane wyłącznie informacyjnie. Nie odrzuca ani nie blokuje dokumentu. |

Dalej: [Poziomy ważności reguł](validation-rule-severities.md) i [Walidacja dla każdego typu dokumentu](validation-per-document-type.md).
