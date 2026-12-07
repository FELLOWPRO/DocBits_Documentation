---
description: "Ustal skonfigurowaną rodzinę eDocs, składnię, wersję i profil przed testowaniem przetwarzania dokumentów."
---

# Formaty eDocs, wersje i przewodniki krajowe

Faktury elektroniczne przychodzą w wielu formatach. Ta strona i przewodniki krajowe pomagają ustalić, czy DocBits ma konfigurację dla formatu, który otrzymujesz, jakie wersje są dostępne i gdzie znaleźć je w ustawieniach. Zacznij od dokumentu źródłowego i odpowiedniego przewodnika krajowego. Sama nazwa kraju nie określa formatu pliku.

{% hint style="info" %}
Przewodniki opisują dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Twoja organizacja może nadpisać ustawienia domyślne.
{% endhint %}

## Jak prawidłowo odczytywać macierz obsługi

Format ma cztery niezależne właściwości. Przykłady:

* **Rodzina:** format dokumentu elektronicznego, na przykład XRechnung, Factur-X, KSeF lub CFDI.
* **Składnia:** rzeczywista zawartość danych, na przykład CII XML, UBL XML lub PDF z osadzonym XML. Skan PDF, eksport JSON czy obraz kodu QR nie są równoważną zawartością XML.
* **Wersja:** zadeklarowane wydanie publikacji lub schematu, na przykład 3.0.2 dla XRechnung. Ogólne oznaczenie rodziny nie potwierdza obsługi każdego wydania.
* **Profil:** podzbiór reguł biznesowych lub danych, na przykład BASIC, EN16931, EXTENDED lub samofakturowanie. Profil nie jest wersją publikacji.

Każdy format w przewodnikach krajowych jest pokazany wraz ze swoimi **komponentami**. Każdy komponent to osobny krok konfiguracji:

| Komponent | Co robi |
| --- | --- |
| Rozpoznawanie | DocBits identyfikuje plik jako ten format i dokument biznesowy. |
| Transformacja | Konwertuje źródłowy XML na ustrukturyzowane drzewo XML. |
| Podgląd | Określa czytelny widok dokumentu. |
| Ścieżki ekstrakcji | Wypełniają pola DocBits i kolumny tabel na podstawie przekształconego XML. |

Skonfigurowany profil nie musi mieć własnej reguły rozpoznawania. Typ dokumentu pokazany w przewodniku krajowym to typ, pod którym wyszukiwana jest konfiguracja; Transformacja może nadal sklasyfikować notę kredytową przez mapowanie Faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ. Wyświetlenie lub wyodrębnienie pliku samo w sobie nie weryfikuje też wszystkich reguł prawnych, podpisów, zatwierdzenia podatkowego ani dostarczenia przez sieć.

## Ważne uwagi

* Wpisy katalogu opisują dostępną konfigurację. Sprawdź obowiązujące reguły w swojej organizacji i przetestuj reprezentatywne pliki źródłowe, zanim zaczniesz polegać na formacie.
* Przetwarzanie plików, walidacja prawna i transmisja sieciowa wymagają osobnych kontroli.
* **Chorus Pro** to platforma transmisji. Przetwarzanie XML Factur-X lub Peppol nie ustanawia łączności z Chorus Pro ani zatwierdzenia podatkowego. Osobno potwierdź wymagany konektor, środowisko i proces transmisji.
* W przypadku dodatkowego wymagania zachowaj oryginalną próbkę i ustal jej format, składnię, wersję, profil i rodzaj dokumentu biznesowego. Porównaj ją z przewodnikiem krajowym, a następnie przetestuj wymaganą ekstrakcję i eksport w swojej organizacji.
* Odniesienia do wersji: [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Przewodniki krajowe

Tabela zawiera odnośniki do przewodnika każdego kraju lub regionu oraz jednego przewodnika międzynarodowego. Każdy przewodnik wymienia dokładne oznaczenia formatów tak, jak występują w DocBits, typy dokumentów i dostępne komponenty.

| Kraj / region | Rodziny i zakres wersji |
| --- | --- |
| [Austria](austria.md) | ebInterface 4.3, 5.0, 6.0 i 6.1 mają osobne wpisy. |
| [Dania](denmark.md) | OIOUBL 2.1 jest wymienionym duńskim wariantem. |
| [Finlandia](finland.md) | Finvoice 1.3, 2.0, 2.01 i 3.0 mają osobne wpisy. TEAPPSXML to inna rodzina. |
| [Francja](france.md) | Factur-X ma wpisy ogólne i przypisane do konkretnych wydań, w tym 1.0.05, 1.08 i 1.09. VRBL FR CIUS 1.0 jest odrębny. |
| [Niemcy](germany.md) | XRechnung ma trzynaście oznaczeń wersji od 1.0 do 3.0.2, każde w CII i UBL. ZUGFeRD obejmuje starsze profile oraz wpisy 2.5 dla CII i UBL. |
| [Włochy](italy.md) | FatturaPA jest skonfigurowaną włoską rodziną. |
| [Niderlandy](netherlands.md) | SI-UBL 2.0 ma dedykowany wpis. |
| [Norwegia](norway.md) | EHF Invoice 3.0 jest wymieniony obok EHF Order, Order Response i Despatch Advice. |
| [Polska](poland.md) | KSeF ma wpisy ogólne oraz FA2 i FA3. |
| [Słowenia](slovenia.md) | e-SLOG 1.6 i 2.0 mają osobne wpisy. |
| [Hiszpania](spain.md) | Facturae ma wpisy ogólne oraz 3.2, 3.2.1 i 3.2.2. |
| [Szwecja](sweden.md) | Svefaktura 1.0 jest wymienionym szwedzkim wariantem. |
| [Australia](australia.md) | PINT A-NZ ma wpisy reguł faktur i not kredytowych współdzielone z Nową Zelandią. |
| [Nowa Zelandia](new-zealand.md) | PINT A-NZ ma wpisy reguł faktur i not kredytowych współdzielone z Australią. |
| [Indie](india.md) | India GST E-Invoice i GST CreditNote mają osobne wpisy. |
| [Indonezja](indonesia.md) | Indonesia E-Faktur jest skonfigurowaną rodziną. |
| [Chiny](china.md) | Katalog obejmuje Fapiao, E-Fapiao, General VAT Invoice i Special VAT Invoice. |
| [Japonia](japan.md) | JP PINT i JP PINT Self-Billing to osobne wpisy. |
| [Korea Południowa](korea.md) | Korea E-Tax Invoice i Korea NTS to skonfigurowane rodziny. |
| [Malezja](malaysia.md) | MyInvois ma wpisy reguł faktur i not kredytowych. |
| [Filipiny](philippines.md) | Philippines EIS jest skonfigurowaną rodziną. |
| [Singapur](singapore.md) | InvoiceNow ma wpisy faktur i not kredytowych; InvoiceNow SG to kolejne skonfigurowane oznaczenie. |
| [Tajwan](taiwan.md) | Taiwan eGUI jest skonfigurowaną rodziną. |
| [Tajlandia](thailand.md) | Thailand E-Tax Invoice jest skonfigurowaną rodziną. |
| [Wietnam](vietnam.md) | Vietnam E-Invoice jest skonfigurowaną rodziną. |
| [Argentyna](argentina.md) | Argentina AFIP i Factura Electronica to skonfigurowane oznaczenia. |
| [Brazylia](brazil.md) | Brazylia ma wpisy NF-e, NFC-e, CT-e, NFS-e i SPED NFS-e. NFS-e obejmuje wersje 1.00 i od 2.00 do 2.04; SPED obejmuje 1.00.02 i 1.01. |
| [Chile](chile.md) | Chile DTE ma wpisy faktur, not kredytowych i dokumentów wysyłkowych. |
| [Kolumbia](colombia.md) | Colombia Factura Electronica i Documento Soporte mają osobne wpisy. |
| Kostaryka | Obecnie nie skonfigurowano wpisu formatu specyficznego dla Kostaryki. Aktualne wbudowane przetwarzanie nie jest potwierdzone: poproś pomoc techniczną o weryfikację wdrożonego mapowania i przetestuj reprezentatywny plik źródłowy przed wdrożeniem. |
| [Ekwador](ecuador.md) | Ecuador SRI ma wpisy ogólne oraz 1.0.0, 1.1.0, 2.0.0 i 2.1.0. Withholding (podatek u źródła) jest osobnym typem dokumentu. |
| [Meksyk](mexico.md) | Mexico CFDI 3.3 i 4.0 mają osobne wpisy. |
| [Paragwaj](paraguay.md) | Paraguay DTE, SIFEN i SIFEN 150 to skonfigurowane oznaczenia. |
| [Peru](peru.md) | Peru CPE ma wpisy ogólne oraz UBL 2.0 i UBL 2.1. Factura Electronica to kolejne oznaczenie. |
| [Urugwaj](uruguay.md) | Uruguay CFE ma wpisy ogólne oraz 24 i 25. Wymienione są też E-Factura i E-Nota Credito. |
| [Kazachstan](kazakhstan.md) | Kazakhstan ESF jest skonfigurowaną rodziną. |
| [Arabia Saudyjska](saudi-arabia.md) | ZATCA Fatoorah, Reporting, Simplified i Tax Invoice mają osobne wpisy. |
| [Turcja](turkey.md) | Turkey E-Fatura i E-Arsiv to osobne skonfigurowane rodziny. |
| [Zjednoczone Emiraty Arabskie](united-arab-emirates.md) | UAE VAT Invoice jest skonfigurowanym oznaczeniem. |
| [Międzynarodowe](international.md) | Wpisy międzynarodowe obejmują Peppol BIS 3.0, UBL 2.1, czysty CII, EDI, INVOIC02, cXML, OCI, BOD i SPS Commerce RSX 7.7.4. |

## Factur-X / ZUGFeRD: nie zakładaj wersji publikacji

Zharmonizowany CII Guideline ID może identyfikować rodzinę i profil, mimo że kilka wydań używa tego samego znacznika 1p0. Factur-X XMP Version 1.0 jest znacznikiem schematu, a nie publikacją taką jak 1.08 czy 1.09. ZUGFeRD XMP może deklarować swoją wersję. Gdy brakuje miarodajnych metadanych, zachowaj ogólny wynik rozpoznania rodziny i potwierdź oryginalny plik z nadawcą.

MINIMUM i BASIC WL mogą pomijać dane pozycji potrzebne w dalszym przetwarzaniu. BASIC, EN16931/COMFORT i EXTENDED zapewniają różny zakres danych. Szerszy profil może zawierać pola, których mapowanie ekstrakcji nie wykorzystuje. Sprawdź wymagane pola na rzeczywistych przykładach.

## Odczyt macierzy komponentów na stronach krajów

Każdy przewodnik krajowy wymienia dokładne oznaczenia formatów, typ dokumentu, którego dotyczą, oraz istniejące komponenty konfiguracji:

* **C** = klasyfikacja (rozpoznaje plik jako ten format), **T** = Transformacja, **P** = Podgląd, **E** = Ścieżki ekstrakcji.
* Myślnik oznacza, że kontrola nie wykazała dedykowanego komponentu dla tego dokładnego formatu i typu dokumentu. Nie wyklucza to współdzielonego lub zapasowego mapowania. Zweryfikuj obowiązujące mapowanie na reprezentatywnym pliku, zanim na nim zaczniesz polegać.
* Typ dokumentu jest kluczem wyszukiwania reguły (na przykład `INVOICE` lub `CREDIT_NOTE`). Nie gwarantuje końcowego zapisanego typu faktury: transformacja może sklasyfikować notę kredytową przez mapowanie `INVOICE`.

## Sprawdź format w swojej organizacji
1. Zachowaj oryginalny plik XML lub PDF z osadzonym XML. Odczytaj przestrzeń nazw, schemat lub identyfikator dostosowania oraz zadeklarowaną wersję lub profil.
2. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz odpowiedni dokument biznesowy (na przykład **Faktura**) i otwórz **E-dokument**. Wyszukaj dokładny format dokumentu elektronicznego podany w przewodniku.
3. Sprawdź faktycznie używane źródło Default lub Custom oraz aktywną wersję konfiguracji. Sprawdź Transformation, Preview i Extraction Paths. Zapisanie wersji roboczej nie powoduje jej aktywowania.
4. Przetestuj reprezentatywne pliki źródłowe dla każdej wymaganej składni, wersji i rodzaju dokumentu biznesowego. Sprawdź kluczowe pola, kwoty, podatek, klasyfikację faktury lub noty kredytowej i eksport do ERP.
5. Osobno potwierdź zasady walidacji i transport. Zachowaj mapowania niestandardowe oraz sprawdź zatwierdzenia i historię eksportu przed ponownym uruchomieniem istniejących dokumentów.

W sprawie not kredytowych wyświetlanych jako faktury oraz bezpiecznej aktywacji zmiany zobacz [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

Aby przeglądać lub zmieniać formaty z pomocą asystenta AI, zobacz [Konfigurowanie DocBits przez Claude lub Codex](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Obejmuje połączenie, prompty do skopiowania, podglądy, wersjonowane zmiany, kontrole i cofnięcie.
