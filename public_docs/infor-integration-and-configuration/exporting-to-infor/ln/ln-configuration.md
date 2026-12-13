# Konfiguracja LN

Najpierw wybierz uzgodniony interfejs dla środowiska LN. Mapowania API i BOD są różne.

| Ścieżka | Wybór DocBits | Pliki |
| --- | --- | --- |
| API faktur LN | **Infor IDM + LN** | Dane ION, mapowanie IDM oraz LN dla `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION** lub **Infor IDM + ION BOD** | Dane ION i mapowanie BOD; mapowanie IDM, jeśli jest używane. |

Ścieżka API LN nie wymaga poniższego łańcucha transformacji BOD.

## Przygotowanie

Potwierdź środowisko, firmę finansową/logistyczną, organizację/podorganizację, istniejącego dostawcę i wymagane pola. Uzyskaj [endpoint](../creating-an-ion-api-endpoint.md), [dane ION](../creating-an-ion-api-file.md) oraz zatwierdzone mapowania. Nie umieszczaj pliku `.ionapi` w Git, współdzielonych przykładach ani zrzutach ekranu.

## Przepływ ION/BOD

1. Zaimportuj i zatwierdź pakiet w **ION Desk → Connect → Mappings**.
2. Utwórz lub wybierz connection point DocBits **IMS via API Gateway**. Użyj Logical ID środowiska, a dla **ION API Client Id** wartości `ci` z autoryzowanego pliku.
3. Ustaw dokumenty wychodzące w **Documents**. Przepływ `Sync.CaptureDocument` wymaga tego dokumentu u źródła.
4. Utwórz **Document Flow** z DocBits, transformacjami i connection point LN właściwej firmy.
5. Sprawdź wejścia, wyjścia i subscription. Udokumentowany projekt używa `Sync.CaptureDocument → Load.SupplierInvoice → Process.SupplierInvoice`; dokładne nazwy i kroki zależą od zatwierdzonego pakietu.
6. Jeśli wraca `Acknowledge.SupplierInvoice`, skonfiguruj i przetestuj odbiornik DocBits oraz korelację. Nie zakładaj istnienia kanału zwrotnego.
7. Zweryfikuj cele z administratorem Infor i aktywuj przepływ testowy.

## DocBits i mapowanie API

W **Ustawienia → Przetwarzanie dokumentów → Eksport** utwórz lub edytuj konfigurację, wybierz dokument/podorganizację oraz **Infor** i uzgodniony typ. Wgraj pliki z tabeli, sprawdź środowisko i firmę przed zapisem.

[Przykład LN](example-export-ln/README.md) opisuje nagłówki, podatki, przyjęcia i koszty. To fragment, nie kompletna konfiguracja do wgrania:

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

Sprawdź podatki w faktycznie wysłanych danych; zobacz [kody podatkowe LN](export-tax-codes-to-ln.md). Przed produkcją wykonaj [listę kontrolną](../integration-checklist.md). Ta konfiguracja faktur nie tworzy dostawców z portalu.

**Jak sprawdzić konfigurację LN?** · [Infor i eksport](../../../practice/50-cases.md#set-7)
