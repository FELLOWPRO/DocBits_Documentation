# Integracja z Infor CSD

Infor CSD oznacza **Infor CloudSuite Distribution**, w dokumentacji również **Distribution SX.e**. Ta instrukcja dotyczy integracji faktur przez ION/BOD.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-pl.png" alt="Schemat danych podstawowych do DocBits, faktur do LN lub CSD oraz osobnego interfejsu portalu dostawców."><figcaption><p>Schemat ogólny. Uzgodniony interfejs i wynik należy zweryfikować w docelowym środowisku.</p></figcaption></figure>

## Zakres i wymagania

CSD przekazuje uzgodnionych vendorów, zamówienia i przyjęcia do DocBits. DocBits wysyła zweryfikowane faktury przez zatwierdzoną transformację ION. [Import dostawców BOD](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md) opisuje odbiornik DocBits; potwierdź dokument publikowany przez CSD i jego mapowanie.

W opisanych typach eksportu nie ma osobnego wyboru CSD. Nie wybieraj M3 ani LN tylko dlatego, że CSD jest innym ERP firmy Infor. Potwierdź firmę, organizację/podorganizację, istniejących vendorów, mapowania, odbiorcę, IDM i obsługę błędów.

## Konfiguracja i weryfikacja

1. Przygotuj [endpoint ION](../creating-an-ion-api-endpoint.md), [dane uwierzytelniające](../creating-an-ion-api-file.md) i [mapowanie BOD](../creating-a-bod-mapping-file.md).
2. Skonfiguruj przepływ DocBits przez uzgodnioną transformację do CSD. `CaptureDocument` nie staje się automatycznie fakturą CSD.
3. W **Ustawienia → Przetwarzanie dokumentów → Eksport** wybierz **Infor ION** lub **Infor IDM + ION BOD**, jeśli używasz IDM. Dodaj odpowiednie dane i mapowania.
4. Sprawdź cel przed zapisem i aktywacją. Przetestuj fakturę poza produkcją i sprawdź rekord **Vendor Invoice Center Entry**, DocBits, ION oraz używane IDM.

## Faktury bez zamówienia

CSD udostępnia **Allow Invoices Without Purchase Orders** w **Vendor Setup → eCommerce → Process Invoice Settings**. Gdy opcja jest wyłączona, faktura bez zamówienia może zostać odrzucona bez utworzenia rekordu Vendor Invoice Center Entry. Ustawienie rekordu ship-from ma pierwszeństwo, jeśli taki rekord istnieje. Uzgodnij proces z administratorem CSD; zobacz [opisy pól Infor](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

Sprawdź też typ faktury, konta i wymiary. Użyj [listy kontrolnej](../integration-checklist.md) i sprawdź wynik ERP przed ponowieniem.

## Portal dostawców

Integracja faktur nie zapewnia sama w sobie tworzenia ani aktualizacji vendorów z portalu. Zobacz [Portal dostawców i Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

[Mapowania eksportu dla Infor LN i CSD](../export-mapping-for-ln-and-csd.md)
