# Konfiguracja walidacji i akceptowane wersje

Ta strona opisuje kreator konfiguracji, akceptowane wersje XRechnung oraz akceptowane profile ZUGFeRD / Factur-X na stronie [Walidacja e-faktur](./) (**Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne → Walidacja e-faktur**, zakładka **Zasady i polityka**). Te ustawienia mogą zmieniać tylko administratorzy organizacji.

Za pomocą tych kart decydujesz, **jakie e-faktury w ogóle akceptujesz** i **jak rygorystycznie DocBits je ocenia**. Zrobienie tego raz, na początku, pozwala uniknąć dwóch skrajności: odrzucania faktur od dostawców, z którymi chcesz zostać, albo przepuszczania faktur, których Twój proces nie potrafi obsłużyć.

## Konfiguracja walidacji

Karta **Konfiguracja walidacji** pokazuje Twój bieżący profil walidacji i jego status (na przykład **Saved** oraz _B2G — Public sector receiver_). Kliknij **Edytuj odpowiedzi**, aby uruchomić kreator konfiguracji. Kreator ma dwa kroki: **Setup** i **Review**.

W kroku **Setup** wybierasz jeden z pięciu szybkich profili:

| Szybki profil | Sytuacja biznesowa | Co ustawia |
| ------------- | ------------------ | ---------- |
| **B2G — Public sector receiver** | Otrzymujesz faktury XRechnung jako niemiecki podmiot sektora publicznego. | Najsurowsze kontrole, akceptuje wersje XRechnung 2.2 i nowsze oraz wyłącznie profil XRECHNUNG, blokuje nieprawidłowe faktury i powiadamia dostawcę. |
| **B2B Domestic** (domyślny) | Zwykłe faktury między przedsiębiorstwami w Niemczech. | Standardowe poziomy ważności (domyślne KoSIT), akceptuje XRechnung 2.x i nowsze oraz profile zgodne z EN 16931, nie blokuje. |
| **B2B EU Cross-border** | Faktury od dostawców z innych krajów UE. | Surowsze kontrole identyfikacji i podatków, złagodzone kontrole bankowe (niemieckie IBAN-y nie są wymagane), nie blokuje. |
| **Migration / Testing** | Zaczynasz od e-faktur i chcesz, aby dostawcy mogli się dostosować bez utraty faktur. | Każde naruszenie jest tylko ostrzeżeniem, nic nie jest blokowane. |
| **Custom** | Żaden z powyższych nie pasuje. | Zaczyna od bazy B2B Domestic i prowadzi przez szczegółowe pytania (format dokumentu, dane bankowe, podatki, identyfikacja, zachowanie). |

W kroku **Review** widzisz, co walidator będzie egzekwował po zapisaniu: kategorie reguł, akceptowane wersje i profile oraz zachowanie dotyczące blokowania i powiadomień. Wybierz **Save & apply**, aby to aktywować.

{% hint style="warning" %}
Kreator robi więcej niż ustawianie poziomów ważności. **Zastępuje również akceptowane wersje i profile, ustawienie blokowania oraz ustawienie powiadamiania dostawcy**, a także **zastępuje każdą ręczną zmianę poziomu ważności** wykonaną w [tabeli reguł](validation-rule-severities.md). DocBits wyświetla ostrzeżenie przed zapisem. Zanotuj wcześniej swoje ręczne zmiany, jeśli chcesz je później przywrócić. Zapisane już [raporty walidacyjne](validation-report.md) nie zmieniają się.
{% endhint %}

Jeśli nie masz pewności, zacznij od **B2B Domestic** (niczego nie blokuje), a **Blocking** włącz później dla poszczególnych typów dokumentów, zobacz [Walidacja dla każdego typu dokumentu](validation-per-document-type.md).

## Akceptowane wersje XRechnung

Karta **Accepted XRechnung versions** wymienia wersje XRechnung. Każda wersja ma odznakę **current**, **deprecated** lub **EOL** (koniec wsparcia), datę wydania i uwagę. Zaznacz akceptowane wersje i wybierz **Save**.

* **Cel:** wykluczenie wersji, których Twój proces lub ERP nie potrafi obsłużyć albo które są przestarzałe.
* **Skutek:** faktura, której wersja nie jest zaznaczona, jest odrzucana przed jakąkolwiek inną kontrolą, z kodem wyniku `VAL-VERSION-NOT-ALLOWED`. Ta kontrola dotyczy typu dokumentu Faktura.
* **Dopasowanie:** wersje są porównywane według numeru głównego i podrzędnego (na przykład 3.0). Faktura XRechnung nie podaje numeru poprawki, więc zaznaczenie `3.0.2` akceptuje także faktury z rodziny 3.0.
* **Accept all:** akceptuje każdą wersję, także dodane później. Jest zapisywane od razu, bez **Save**. Jest to ustawienie domyślne, jeśli nigdy nie skonfigurowano polityki.
* **Co najmniej jeden wpis:** nie można zapisać pustego wyboru. Jeśli chcesz zaakceptować wszystko, użyj **Accept all**.
* **Wersje podglądowe (Preview)**, takie jak 4.0 Preview, są wymienione, ale nie zaznaczone. Zaznaczaj je tylko do testów z dostawcami, którzy już wysyłają nową wersję.
* **Ryzyko:** jeśli usuniesz wersję, którą dostawca nadal wysyła, jego faktury będą odrzucane. Sprawdź swoją bazę dostawców, zanim odznaczysz wersję **current**.

## Akceptowane profile ZUGFeRD / Factur-X

Karta **Accepted ZUGFeRD / Factur-X profiles** działa jak karta wersji. Profile opisują, ile danych zawiera faktura, od minimalnego do rozszerzonego:

| Profil | Znaczenie |
| ------ | --------- |
| **MINIMUM** | Tylko podstawowe dane nagłówka. Odznaka **not EN 16931**. |
| **BASIC WL** | Dane nagłówka bez pozycji faktury. Odznaka **not EN 16931**. |
| **BASIC** | Dane nagłówka i pozycje faktury. |
| **EN 16931 / COMFORT** | Pełny standard europejski. |
| **EXTENDED** | Standard wraz z rozszerzeniami. |
| **XRECHNUNG (CIUS)** | Niemiecki wariant dla sektora publicznego. |

Dokument, który deklaruje profil spoza Twojego wyboru, jest odrzucany z kodem `VAL-PROFILE-NOT-ALLOWED`. Zwykłe pliki XRechnung UBL nie są tym objęte. Wybierz **Accept all** albo zaznacz profile i wybierz **Save**. Akceptuj profile, które Twoi dostawcy faktycznie wysyłają i które Twój proces potrafi obsłużyć. Profile oznaczone **not EN 16931** nie zawierają wszystkich danych standardu europejskiego, więc dokumenty w tych profilach mogą wymagać ręcznego uzupełnienia.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-pl-20261104.png" alt="Akceptowane wersje XRechnung"><figcaption><p>Akceptowane wersje XRechnung.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-pl-20261104.png" alt="Akceptowane profile ZUGFeRD i Factur-X"><figcaption><p>Akceptowane profile ZUGFeRD i Factur-X.</p></figcaption></figure>

## Poziomy ważności

Każda reguła walidacji ma **poziom ważności**, który decyduje, co się dzieje po jej uruchomieniu. Te same nazwy są pokazane na karcie **What do these severities mean?** na stronie:

| Poziom ważności | Skutek |
| --------------- | ------ |
| **Fatal error** | Natychmiast zatrzymuje walidację. Żadna dalsza kontrola nie jest wykonywana. To, czy dokument zostanie zablokowany, zależy także od ustawienia **Blocking** typu dokumentu. |
| **Error** | Dokument jest odrzucany. Pozostałe wyniki tego samego dokumentu są nadal pokazywane, a dostawca jest powiadamiany, jeśli ta opcja jest włączona. Przy wyłączonym **Blocking** dla typu dokumentu dokument nie jest zatrzymywany. |
| **Warning** | Pojawia się w raporcie walidacyjnym, ale dokument przechodzi dalej w potoku normalnie. |
| **Information** | Zapisywane wyłącznie informacyjnie. Nie odrzuca ani nie blokuje dokumentu. |

Dalej: [Poziomy ważności reguł](validation-rule-severities.md) i [Walidacja dla każdego typu dokumentu](validation-per-document-type.md).
