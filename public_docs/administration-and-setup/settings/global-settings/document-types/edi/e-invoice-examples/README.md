# Przykłady e-faktur

[Sprawdzanie e-faktur według reguł KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

Ta strona pokazuje, jak wygląda e-faktura po przetworzeniu przez DocBits i wyeksportowaniu do systemów docelowych: systemu zarządzania dokumentami (IDM), Infor ERP / SAP oraz Infor M3. Każdy z poniższych formatów ma przykładowy plik wejściowy do pobrania i zrzuty ekranu wyniku. Zrzuty ekranu to historyczne przykłady z systemów zewnętrznych; język interfejsu i układ mogą różnić się od Twojej instalacji, a Twoje własne pola zależą od konfiguracji eksportu. Mapowanie pól dla formatów XRechnung CII opisuje [przegląd XRechnung](../xrechnung/README.md).

{% embed url="https://youtu.be/li8KjWO18eU" %}
Samouczek e-faktur DocBits: przetwarzanie XRechnung i ZUGFeRD/Factur-X, walidacja danych i automatyzacja przepływów pracy
{% endembed %}

| Format | Składnia | Przykładowy plik | Zrzuty ekranu eksportu |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | niedostępny | poniżej na tej stronie |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | poniżej na tej stronie |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | poniżej na tej stronie |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | poniżej na tej stronie |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | poniżej na tej stronie |
| FacturX | CII (PDF z osadzonym XML) | `extended.xml`, `Basic.xml` | poniżej na tej stronie |


## XRechnung 1.2 i 2.0

Przykładowy plik **XRechnung UBL 1.2**:

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[Jak plik jest eksportowany (1.2)](xrechnung-1.2.md)

Przykładowy plik **XRechnung UBL 2.0**:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[Jak plik jest eksportowany (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

Dla tej wersji nie jest dostępny przykładowy plik.

**Eksport do systemu zarządzania dokumentami (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Widok dokumentu w Infor IDM z kartą Attributes pokazującą pola faktury, dane dostawcy i podgląd PDF przykładowej faktury"><figcaption><p>Widok dokumentu w Infor IDM z kartą Attributes pokazującą pola faktury, dane dostawcy i podgląd PDF przykładowej faktury</p></figcaption></figure>

**Eksport do Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Formularz otrzymanej faktury zakupu w Infor dla przykładowej faktury z danymi ogólnymi, datami, kwotami i kartą linii podatkowych"><figcaption><p>Formularz otrzymanej faktury zakupu w Infor dla przykładowej faktury z danymi ogólnymi, datami, kwotami i kartą linii podatkowych</p></figcaption></figure>

**Eksport do Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="Lista faktur dostawców APS450 z wyeksportowaną przykładową fakturą na kwotę 1514,87 EUR"><figcaption><p>Lista faktur dostawców APS450 z wyeksportowaną przykładową fakturą na kwotę 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

Przykładowy plik:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Eksport do systemu zarządzania dokumentami (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Widok dokumentu IDM z wyeksportowaną fakturą, podglądem PDF i kartą Attributes z numerem faktury, datami i sumami"><figcaption><p>Widok dokumentu IDM z wyeksportowaną fakturą, podglądem PDF i kartą Attributes z numerem faktury, datami i sumami</p></figcaption></figure>

**Eksport do Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, kwotami i kartą Tax Lines by External Invoice"><figcaption><p>Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, kwotami i kartą Tax Lines by External Invoice</p></figcaption></figure>

**Eksport do Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Wiersz listy faktur dostawców w Infor M3 dla przykładowego dostawcy na kwotę 357,00 EUR"><figcaption><p>Wiersz listy faktur dostawców w Infor M3 dla przykładowego dostawcy na kwotę 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

Przykładowy plik:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Eksport do systemu zarządzania dokumentami (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="Dokument IDM z kartą atrybutów pokazującą numer faktury, daty, zamówienie zakupu, kwoty netto, podatku i brutto oraz przykładowego dostawcę obok podglądu faktury"><figcaption><p>Dokument IDM z kartą atrybutów pokazującą numer faktury, daty, zamówienie zakupu, kwoty netto, podatku i brutto oraz przykładowego dostawcę obok podglądu faktury</p></figcaption></figure>

**Eksport do Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, datami, kwotami 8.980,00 EUR i linią podatkową dla kodu podatkowego 004"><figcaption><p>Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, datami, kwotami 8.980,00 EUR i linią podatkową dla kodu podatkowego 004</p></figcaption></figure>

**Eksport do Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Wiersz listy faktur dostawców w Infor M3 dla przykładowej faktury od przykładowego dostawcy, kwota 10686,20 EUR, typ 20-Supplier invoice"><figcaption><p>Wiersz listy faktur dostawców w Infor M3 dla przykładowej faktury od przykładowego dostawcy, kwota 10686,20 EUR, typ 20-Supplier invoice</p></figcaption></figure>

## XRechnung 3.0

Przykładowy plik:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Eksport do systemu zarządzania dokumentami (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="Widok dokumentu IDM z wygenerowanym plikiem PDF faktury i kartą Attributes pokazującą numer faktury, daty, kwoty i walutę"><figcaption><p>Widok dokumentu IDM z wygenerowanym plikiem PDF faktury i kartą Attributes pokazującą numer faktury, daty, kwoty i walutę</p></figcaption></figure>

**Eksport do Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, kwotami i linią podatkową dla Niemiec"><figcaption><p>Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, kwotami i linią podatkową dla Niemiec</p></figcaption></figure>

**Eksport do Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Wiersz listy faktur dostawców w Infor M3 z numerem faktury dostawcy, odbiorcą płatności, nazwą dostawcy, kwotą w EUR i datami"><figcaption><p>Wiersz listy faktur dostawców w Infor M3 z numerem faktury dostawcy, odbiorcą płatności, nazwą dostawcy, kwotą w EUR i datami</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Przykładowy plik:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Eksport do systemu zarządzania dokumentami (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Atrybuty dokumentu Infor dla przykładowej faktury z wartościami wyodrębnionymi przez DocBits"><figcaption><p>Atrybuty dokumentu Infor dla przykładowej faktury z wartościami wyodrębnionymi przez DocBits</p></figcaption></figure>

**Eksport do Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, kwotami i linią podatkową"><figcaption><p>Otrzymana faktura zakupu w Infor ERP / SAP z danymi faktury, kwotami i linią podatkową</p></figcaption></figure>

**Eksport do Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Wiersz siatki Infor dla przykładowej faktury z kwotą, nazwą dostawcy i identyfikatorem korelacji"><figcaption><p>Wiersz siatki Infor dla przykładowej faktury z kwotą, nazwą dostawcy i identyfikatorem korelacji</p></figcaption></figure>

## FacturX

Przykładowe pliki: profil Extended i Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Eksport do systemu zarządzania dokumentami (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="Eksport FacturX Extended do IDM"><figcaption><p>Eksport FacturX Extended do IDM</p></figcaption></figure>

**Eksport do Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="Eksport FacturX Extended do Infor ERP / SAP"><figcaption><p>Eksport FacturX Extended do Infor ERP / SAP</p></figcaption></figure>

**Eksport do Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="Eksport FacturX Extended do Infor M3"><figcaption><p>Eksport FacturX Extended do Infor M3</p></figcaption></figure>

### Basic

**Eksport do systemu zarządzania dokumentami (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="Eksport FacturX Basic do IDM"><figcaption><p>Eksport FacturX Basic do IDM</p></figcaption></figure>

**Eksport do Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="Eksport FacturX Basic do Infor ERP / SAP"><figcaption><p>Eksport FacturX Basic do Infor ERP / SAP</p></figcaption></figure>

**Eksport do Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="Eksport FacturX Basic do Infor M3"><figcaption><p>Eksport FacturX Basic do Infor M3</p></figcaption></figure>
