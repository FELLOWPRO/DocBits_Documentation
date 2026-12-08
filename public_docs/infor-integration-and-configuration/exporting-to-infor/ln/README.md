# Integracja z Infor LN

DocBits może importować dostawców i zamówienia z LN oraz eksportować faktury do LN. Zapis dostawców z portalu jest osobną integracją.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-pl.png" alt="Schemat danych podstawowych do DocBits, faktur do LN lub CSD oraz osobnego interfejsu portalu dostawców."><figcaption><p>Schemat ogólny. Uzgodniony interfejs i wynik należy zweryfikować w docelowym środowisku.</p></figcaption></figure>

## Przepływy i wymagania

Importuj istniejące dane według [instrukcji importu LN](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md), wraz z przyjęciami, jeśli są potrzebne. Potwierdź środowisko, firmę finansową/logistyczną, organizację/podorganizację DocBits oraz identyfikatory dostawców. Sprawdź walutę, podatki, konta, wymiary i odwołania do zamówienia, pozycji i przyjęcia.

## Konfiguracja faktur

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Eksport** dla odpowiedniego typu dokumentu i podorganizacji.
2. Dla API LN wybierz **Infor IDM + LN**, dane uwierzytelniające ION oraz mapowania IDM i LN. Operacja to `ExternalInvoiceRegistration`; zobacz [przykład mapowania](example-export-ln/README.md).
3. Dla BOD wybierz **Infor ION** lub **Infor IDM + ION BOD**, zatwierdzone mapowanie BOD i przepływ odbiorczy LN. Zobacz [Konfiguracja LN](ln-configuration.md).
4. Sprawdź i zapisz. Przetestuj fakturę poza produkcją, następnie zweryfikuj DocBits, używane ION/IDM oraz LN.

Mapowanie API LN nie jest mapowaniem BOD. [Lista kontrolna](../integration-checklist.md) obejmuje pola, odbiór i diagnostykę. Dla HTTP 500 zobacz [instrukcję błędów LN](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Portal dostawców

Eksport faktury nie tworzy dostawcy. Szablon M3 wywołuje programy takie jak `CRS620MI`; zmiana URL nie tworzy interfejsu LN. Zobacz [Portal dostawców i Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

[Mapowania eksportu dla Infor LN i CSD](../export-mapping-for-ln-and-csd.md)
