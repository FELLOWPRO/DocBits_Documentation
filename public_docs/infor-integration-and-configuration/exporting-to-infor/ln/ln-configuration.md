# LN-configuratie

Kies eerst de afgesproken interface voor de LN-omgeving. API- en BOD-mappings verschillen.

| Route | DocBits-keuze | Bestanden |
| --- | --- | --- |
| LN-factuur-API | **Infor IDM + LN** | ION-inloggegevens, IDM-mapping en LN-mapping voor `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION** of **Infor IDM + ION BOD** | ION-inloggegevens en BOD-mapping; IDM-mapping indien inbegrepen. |

De LN-API-route vereist de onderstaande BOD-transformatieketen niet.

## Voorbereiden

Bevestig omgeving, financieel/logistiek bedrijf, organisatie/suborganisatie, bestaande leverancier en verplichte velden. Verkrijg het [endpoint](../creating-an-ion-api-endpoint.md), de [ION-inloggegevens](../creating-an-ion-api-file.md) en goedgekeurde mappings. Zet het `.ionapi`-bestand niet in Git, gedeelde voorbeelden of schermafbeeldingen.

## ION/BOD-stroom

1. Importeer en keur het pakket goed onder **ION Desk → Connect → Mappings**.
2. Maak of kies het DocBits-connection point **IMS via API Gateway**. Gebruik de Logical ID van de omgeving en voor **ION API Client Id** de waarde `ci` uit het geautoriseerde bestand.
3. Stel uitgaande documenten in onder **Documents**. De `Sync.CaptureDocument`-stroom vereist dat document aan de bron.
4. Maak een **Document Flow** met DocBits, transformaties en het LN-connection point van het juiste bedrijf.
5. Controleer invoer, uitvoer en subscriptions. Een gedocumenteerd ontwerp volgt `Sync.CaptureDocument → Load.SupplierInvoice → Process.SupplierInvoice`; de precieze namen en stappen volgen het goedgekeurde pakket.
6. Als `Acknowledge.SupplierInvoice` terugkomt, configureer en test dan de DocBits-ontvanger en correlatie. Veronderstel geen retourkanaal.
7. Controleer de doelen met de Infor-beheerder en activeer de teststroom.

## DocBits en API-mapping

Maak of bewerk onder **Instellingen → Documentverwerking → Export** de configuratie, kies document/suborganisatie en **Infor** met het afgesproken type. Upload de bestanden uit de tabel en controleer omgeving en bedrijf voordat u opslaat.

Het [LN-voorbeeld](example-export-ln/README.md) beschrijft kop-, belasting-, ontvangst- en kostenvelden. Dit fragment is onvolledig en geen uploadbare configuratie:

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

Controleer belastingen in de werkelijk verzonden gegevens; zie [LN-belastingcodes](export-tax-codes-to-ln.md). Voltooi de [checklist](../integration-checklist.md) voor productie. Deze factuurconfiguratie maakt geen leveranciers aan vanuit het portaal.

**Hoe controleer ik de LN-configuratie?** · [Infor en export](../../../practice/50-cases.md#set-7)
