# Steuercodes

## **DocBits-Verbindungspunkt(e) erstellen**

Öffnen Sie ION Desk → Connect → Connection Points

![ION Desk Startseite mit geöffnetem Menü Connect und den Einträgen Connection Points, Data Flows, API Flows, Mappings und File Templates](https://lh7-us.googleusercontent.com/QLQB17W\_hywZWBqme8Wio-orbdOdFHXLv5zTd89B3EkeS0WCuuo5Pv1CndLRQ2rFUefvQYM95U2Unhrl3YU3WAR23Ij\_tDw\_TOEVenWjyCh-9H8CPFSezF2gmED7u5QTR7q9WV4CSXRvDqkmKJYPqAI)

Sie benötigen für diesen Datenfluss 4 Verbindungspunkte: 3 API-Verbindungspunkte für die verschiedenen Steuercode-Kategorien (voll, ermäßigt und frei) und einen Application-Verbindungspunkt, der Ihr LN-Unternehmen repräsentiert.

&#x20;Um neue Verbindungspunkte zu erstellen, wählen Sie die Schaltfläche „+ADD"

![Seite Connection Points in ION Desk mit der Liste der vorhandenen Verbindungspunkte und der Schaltfläche +ADD](https://lh7-us.googleusercontent.com/cECLuIswRSK3WWhUMi1n3tm2AIcrksZdpz7ZCO6-H\_MzaKe9CDT0w1b7GKJ8GtT\_d6nvvDe4ukLJfWcMocbHZ5dSSCw25Ky7-JUdrYb893GYYyaHL9tTjG1ZniORJPLSu1zJxL3c-1VQRw4IC0LpYuA)

Wählen Sie „API" am unteren Ende der Optionsliste

![Auswahlliste der Verbindungspunkt-Typen mit Infor LN und IMS via API Gateway unter Infor Technology sowie API am Ende der Liste](https://lh7-us.googleusercontent.com/bpeLxdmi8b10LLMGy02vMRXuLoic9kFLywnpd6SSYV0fNv82dQahyvaA85mC1PEVScNW4m63fOw89vkhQr0-ou8VWOSjkwGWG5GnP7GQl77THtjXWP3YNo8LUzAstpCs0Q5fOjxaoT\_\_ZKM4jciHA5I)

Sie werden zur folgenden Seite weitergeleitet

![Leeres Formular für einen API-Verbindungspunkt in ION Desk mit Datum der letzten Änderung und dem Abschnitt Connection Documents](https://lh7-us.googleusercontent.com/4pcN0B7aibjn\_Qn8nMgkzRc\_NiXev-c1wJudDKo2V5r0ORuajVzfzAWnWu0Wt68hKMKSLYkieUhOYChkcZuCZDWkg-F22Rq2WvVqgPweSg3by2TGrrJHweKWTlf\_DK1X2pCkoNU4yoGo3DyHsoqcGjg)

Hier geben Sie alle Details des TaxCode-Verbindungspunkts ein. Führen Sie für jeden der drei Verbindungspunkte, die Sie erstellen, die folgenden Schritte aus

* Geben Sie einen Namen ein: TaxCodeFull, TaxCodeReduced, TaxCodeFree
* Beschreibung: Diese kann mit dem Namen identisch oder ähnlich sein
* Importieren Sie ein von Ihnen erstelltes Service-Konto.

Wechseln Sie zum Reiter „Documents" und wählen Sie das PLUS-Symbol, um das benötigte BOD hinzuzufügen, wie unten dargestellt

![Szenarioleiste des API-Verbindungspunkts mit den Symbolen Get from API, Send to API und Trigger](https://lh7-us.googleusercontent.com/byhA18LzkcY9ZyfnzyDlru5qBx88E8U1yggMNNkoHGsYVCbNkflNFXGVvJwMvE\_104VCjoYOM0SQIJVniyBBdn5UKasVR0uat6UvmCmpzz9ZYsY2Wv14B4ElOwqcg2qklxYAQVU84UOG70l3fMLRrwo)

Suchen Sie nach dem BOD

![Registerkarte Document des Verbindungspunkts mit den Unterregisterkarten Input Document, ION API Request Parameters, Request Body und Settings](https://lh7-us.googleusercontent.com/DAKzvEsjCmk1jy7L6GwrVY2DWg3\_InluNftWnR7hGlnyeBxSDW6XTDPBMLqtJuUc9Lq3Nga6-EKS4tZpOjE09h5FUJaTm\_E70UdA4l17jWGQ6BSr121lC3LzhffUXi6Bsk5EZEz4XHyjekk1Njb3H4I)

Suchen Sie nach dem BOD mit dem Namen „Sync.LnTaxCode", klicken Sie darauf und drücken Sie „OK", um das BOD hinzuzufügen.

![Dialog Select Document Type mit dem Filtertext sync.lntax und dem Eintrag Sync.LnTaxCode in der Trefferliste](https://lh7-us.googleusercontent.com/7BLwrq8kr9OTHleI2anmAr2-4ChksQ0pptddwm1quFHquGfnMBEW32RFx31ETGbrxf0KGVr-VzlZC9h9heD3ymTq9L5NZEV1b9E67IIR0is18UGBCoJ5j7KIMmF533EDMvZzgi4LXqAkV9zgCyl0\_Lk)

Wechseln Sie zum Abschnitt ION API. Unter API Call Name können Sie den Namen des BOD verwenden: Sync.LnTaxCode

Drücken Sie die Schaltfläche „SELECT"

![Registerkarte ION API Request Parameters mit API Call Name Sync.LnTaxCode und Product LN](https://lh7-us.googleusercontent.com/7MukO6oUAzVBFMPhFepwMvugqnhDDMhX9j7wZRU7BU0OusW3CKpMgqQNC7uNlehPp6eFniVxrX3DxjgsGZ\_Tmt\_cQOWGGiBfXAQfCC85amOGp1VY8RGo3nPABCiwzaIkYmnQF6t3FPVZ1fPV6fLazNc)

Wählen Sie die API, die Sie für die Umgebung konfiguriert haben, mit der Sie arbeiten, und suchen Sie nach der folgenden API. Sobald Sie sie ausgewählt haben, drücken Sie „OK".

![Dialog Search ION API Operation mit Product DocBits-Demo, dem Filter import_xml und den passenden import_xml-Operationen](https://lh7-us.googleusercontent.com/IpUUqJaXF0MmIeR6gtE9GDCccLfNsQLZ-RSHhQGVwJEj8WJwI-twgiHpFomBKhbnTUUKrhxJ0EUZ7F\_21MCSBjNS2VQq3azprekoxctRJZ-NJUHhb4J9rHUSRDoR\_OCzDHTG5q5KTwWMHOR5qNoNd38)

Wechseln Sie als Nächstes zum Reiter Request Body.

Hier gibt es für jeden Verbindungspunkt eine leichte Änderung; diese ist in den Feldzuordnungen zu erkennen, die Sie jedem Steuercode zuweisen, da sich diese leicht unterscheiden.

![Registerkarte Request Body mit Format multipart/form-data und den Datentyp-Zeilen für data_type, field_mappings und file](https://lh7-us.googleusercontent.com/f4c-1M9mgCci2jjxkhaCDFX9bRWzMDaRwVv4XiaUH7BpHchPklvMnWoP\_ILSm6VB7GoFJNJzHsEPzk3eCFyLm1Kc3QI8OufjQ1mr7PqowjzViFDWc2opiNE1ODICtI9yEyUOi\_d\_hzN8CGo8gu6Ec84)

In der Zeile field\_mappings unter value tragen Sie die spezifischen Feldzuordnungen für den jeweiligen Steuercode-Verbindungspunkt ein, den Sie erstellen (voll, ermäßigt oder frei). Diese Zuordnungen sind unter https://docbits.com/doc/field-mappings/ verfügbar.

Das Endergebnis sollte mit dem Bild oben identisch oder ähnlich aussehen. Sobald dies erledigt ist, klicken Sie auf die Option SAVE, die sich hier befindet.

![API-Verbindungspunkt DocBits-Stage-Import-LnTaxCodeFull mit dem Szenario Send to API, API Call Name Sync.LnTaxCode und Dokument zum Senden Sync.LnTaxCode](https://lh7-us.googleusercontent.com/LSYrbElw6BgQbbIdSstbakfwLENZ\_09WQcQhjO7kbb2U3jSK\_\_wFnr43tIj2hTHYegQ9lrSZBuJ9N7MNewr2W3yjPCrrVLeP9UAZjvrKKBzeY9h-q6FrVd5gPtlH0iP0GpMcvhGxjAnHN7BlY8CmT3c)

## **Konfiguration des Datenflusses**

Navigieren Sie zu ION Desk → Connect → Data Flows

![Menü von ION Desk mit aufgeklappter Gruppe API Flows und ausgewähltem Eintrag Connection Points](https://lh7-us.googleusercontent.com/cpWAepQyLP8V0b-Oj7djzl21eZLU2JdnJPEMPs53Uq-adZbaCegl35RjguLx8rsP2E87ZmwbNgISFIpAy6kOeahaBCSygDVSJzmv1GQGn1w1MgR8N08mnnfhb02XjsLnt\_rVJKr4Y0UtiTf14NqTHLQ)

Klicken Sie auf „+ADD" und wählen Sie document flow

![Seite Data Flows in ION Desk mit dem Dokumentfluss Ln-Docbits und dem Eintrag Data Lake Flow samt Benutzer der letzten Änderung](https://lh7-us.googleusercontent.com/HYqc\_P2DQjBoc-mpsyZ\_nlPFNiU17ZCLHfiOa282-Sa5JSA3Hv1XlwFjmlPhVGnAaEAqqalJ5ka43AJOzEO3uljwVAogAHkTVer7Q9JgI0WaOVX2Uo5Z8KGEqoa3BH\_zZwup7Bh4lKe4O5kr6hmAZm4)

Erstellen Sie den folgenden Datenfluss, indem Sie die Komponenten aus dem oberen Menü per Drag-and-Drop hinzufügen

![Leere Arbeitsfläche eines Datenflusses in ION Desk mit der Komponentenleiste für Application, Database, Network und Message Queue](https://lh7-us.googleusercontent.com/V\_aJHPhFJssPUQ4mAHU20SVPSfhqhjU8BOQ2Ws1MtaauKp6OVAENLXod2uQe6Zbuc5JKZx6Bp3WyJtkQtkbnDluZZS5GLMGcaC9EuCrV8cn2aJk2y-Cih3PP2dg-umW0iDhak5UXNUuPxwkgqVg-mvk)

### **Application (LN)**

![Knoten Application im Datenfluss mit den Zweigen Get from und Send to, die auf End führen](https://lh7-us.googleusercontent.com/2CCNlz0S-Z8p\_l9kPPUMqPkreoO3aLy8MkqY6UFMIABJRNFXGTFMXbaw78E42g8fEO4ZxFL\_oJMf2QnWn2xZLtS4zjN8AzCS\_B2i2x-tjWmmjyVLa1jSLQAnSB8-EhNfNISzf2uuX9kcqN-QixUUXvw)

Hier wählen Sie Ihr LN-Unternehmen aus. Das Endergebnis sollte ungefähr wie folgt aussehen

![Dialog Application Activity Properties mit Name LN_companyno und Application in01_1100](https://lh7-us.googleusercontent.com/b5pb4YfbZMCSi2X-xT4mj-Yw\_Uu77zNyJGl3rntVdqf907PwgX6Z9uQJIoHA2FS5M\_mVbdQgkh0HWgsOgtkoySmtrT7W8CrqsqlCnPEt6hv\_yODGulfp1qdxXvrB1HL-en3W9bY285fC3kARLZfSfck)

### **Document**

![Datenfluss mit dem Anwendungsknoten LN_companyno, der über die Zweige Yes und No mit den API-Knoten bis End verbunden ist](https://lh7-us.googleusercontent.com/U8cqu3jABU3RQLGEGsS5qCnDkc-boTpAdZEVIUA9AlmD9Oz33JvnzD43SBTmLY55i8Bsr4lbi6udeIimCcRG1NgWbynv6OllCLaJPC50kJ0gPq7rsR5Rvj50yKngMiNvnYoLLT\_Hzn5cyhp18jq\_IyI)

Hier fügen Sie das zuvor erstellte BOD Sync.LnTaxCode hinzu. Das Ergebnis sieht wie folgt aus

![Registerkarte Documents des Anwendungsknotens mit dem Dokument Sync.LnTaxCode in der Liste](https://lh7-us.googleusercontent.com/bgC1y3NtmX09XBjng\_pKmP5VQ5w0E\_VuFOfMF1rYs3iGGL5OaMHkKoyQJNtcVtbS6bEvF4KdtFNaX0VxT9MF0P-zTDnOnt5mhA0Gxcs4eMcRLtbXl5a\_8y84XyLyvh61-LdoQ7f15j-wE1nl\_TSYSDg)

### **Filter**

![Datenfluss mit dem Entscheidungsknoten LN_companyno, der auf die Filter- und API-Knoten sowie drei End-Knoten verzweigt](https://lh7-us.googleusercontent.com/1Cv1XxqdpiNfonz6jdFgz9zGibQTRLd\_0ONFHf3FvzPB9-sQuX4lTUyuDWzm-RffuPf5jDmZAZwUqbXX-1kers1sEb9ykRMHeYYP6zGgF8yZ247Dx0nG04kSYUTTKSwt3NLS-3TwXA5tbvy5z8HA2bw)

#### **Filter 1 (oben) – Voll**

Name und Beschreibung hängen von der von Ihnen verwendeten Umgebung und Ihren Präferenzen ab.

![Dialog Filter Properties mit Name TaxRateFull und Description TaxRateFull](https://lh7-us.googleusercontent.com/WVKWUme9uUjRRn7dZ5c\_RyPk\_GCTFEfiNxU\_H5aA979k5hOv2coDYEJHu4K1EaTLUf8\_Pd9ffOk757DaflF0Se0gZ1ZYvRk4QHlpKP0IeirfNr-L6JU3Z\_xFZJ2eeFI-Rhcctwk9QOHRORGNt1oIEpE)

![Registerkarte Attributes im Dialog Filter Properties mit dem Attribut RateNumeric und dem Dokumentpfad LnTaxCode/SingularRatesGroup/SingularRate/RateNumeric](https://lh7-us.googleusercontent.com/1gCPbUtC7KknzEHVZqIMKyjQGmNyNnR4c1mJ5x0LCJnAjd8D3SdW3W6nPMTsLokL-W2-XjoSM9MU1mJ77K12g887r\_jHoHBwquN1Ore2AmyjCaf\_YVT78KiKtY\_itlr-vyMvJrU7YV6ErgVSYbw5SEU)

![Registerkarte Conditions im Dialog Filter Properties mit der Bedingung TaxFull OR Tax16 OR Tax20 auf dem Pfad RateNumeric](https://lh7-us.googleusercontent.com/ijzGaLt9Uhzw6Wf66ah3auWo5TbkCnM-xGDYezsXXjPEkdCe5RO1wWfhhhG0qRuKbojijLKUm-WUV21eRdq36moWu9Ft0ujexe\_1lTUUEQbfXPvtrzP7iudkSaG\_oiX\_LV7AqZRGlNAp0OXnN8BXRIM)

#### **Filter 2 (Mitte) – Ermäßigt**

Name und Beschreibung hängen von der von Ihnen verwendeten Umgebung und Ihren Präferenzen ab.

![Dialog Filter Properties mit Name TaxRateReduced und Description TaxRateReduced](https://lh7-us.googleusercontent.com/pKLo6q5zCQOZQhiRppyd8M-nlIrX5leGUiCct4Xn-4teIZTip5GAJVP0EFc2PrJ6EeDmU2KVOHRKVCaaML4sK8jCnsgTmxbTYjc-9CNd6bOfU-WD9tySeKL7gSRltjzoTEI5Ozrd\_s-7qj2KVNOWN7s)

![Registerkarte Attributes im Dialog Filter Properties mit dem Attribut RateNumeric des Filters für den reduzierten Steuersatz](https://lh7-us.googleusercontent.com/87PoQQ5q\_35buL\_VNcvz3v-um1upk1U579LDASCJptnnC8ip5mwXxz89d1YmtIK59dOUhl9dfz6BrXBLSNUy6EnWU5uPmUEzbLQv-MwzR0dDkuM1BJ477yre-X4QeJzkkzprF9y5wCWY4zvaooMwIZ0)

![Registerkarte Conditions im Dialog Filter Properties mit der Bedingung TaxReduced AND TaxReduced2 auf dem Pfad RateNumeric](https://lh7-us.googleusercontent.com/Pa19AN6Mhxbn6bHSc5qKEGM0xRsEV6v77ooyeg5-91i8qGhaThb4328nr\_g6a\_z-7BOCJmWpo8Gbd2twl9FQkOf1Q8QZqOkJmxsIxaTP0R6dASgZdIV6z7p8PFYPYUJ1eKp8btYOBapliANstQSUgAQ)

#### **Filter 3 (unten) – Frei**

Name und Beschreibung hängen von der von Ihnen verwendeten Umgebung und Ihren Präferenzen ab.

![Dialog Filter Properties mit leeren Feldern Name und Description für den Filter des Freibetrags](https://lh7-us.googleusercontent.com/c\_SuWaZ3gF-FbOPWkxB\_eFgkT-TGJEYwV\_fQT05wGWHFNzI9SDZRQfauVMeBl0rn79QdU-W3kRgN-hWsYkfdMSevlYyiNPxxT\_3RxXcETo-lkjvI5TCygUag91PFJycrRdMA5hSQJCuzt8FekMwpu98)

![Registerkarte Attributes im Dialog Filter Properties mit dem Attribut RateNumeric des Freibetrag-Filters](https://lh7-us.googleusercontent.com/HGZ8fR6XgYtZ46i8Rov8xIr5J4z8DmGFfJkeovDGzT7S68VYI-OdG5jpMdoOiROIZckYMbVIlPQmS\_kWQazJVbco1t4ZH5Sr73b4xePlisnbm9ZLJrOPwtXn7-90F1FcFH99P6ZKI0hCWdI6z4d7qNA)

![Registerkarte Conditions im Dialog Filter Properties mit der Bedingung TaxFree auf dem Pfad RateNumeric](https://lh7-us.googleusercontent.com/\_APmMO6A2AG2km4H4em-ZMrn6\_XRpO3zxRhZwftiaKi5uoDhv3TTzCBfi8WVDCf6mOQNgtcEJ-z-BmP28J86noGJ5dgqVni2QIxePaO5-LU8fdwRqySUQt\_6wmFWiOFzTMmItcClQPRaSKUaosgWwNk)

### **APIs**

![Datenfluss mit den API-Knoten und dem Entscheidungsknoten LN_companyno, die mit ihren End-Knoten verbunden sind](https://lh7-us.googleusercontent.com/XDhVCKHYaxrRIFyYfq0guXwnZH6jK-WZIFj2i0Wkr4kxyNcdCH1TzKd0Pb3-H6qs-b7JZ3UUIGm0BVHiUL7Aya-D7YOSV8p8tnwQeAfBN30T4fW5-ANePN1TcvUr1gzLJPwj7rRO4Hw4ziuyYrqZBX8)

Hier wählen Sie die zuvor erstellten API-Verbindungspunkte aus. Dies erfolgt, indem Sie die API im Dropdown-Menü „Select ION API Connector" auswählen.

#### **API 1 (oben) – Voll**

Name und Beschreibung hängen von der von Ihnen verwendeten Umgebung und Ihren Präferenzen ab.

![Dialog ION API Activity Properties mit Name und Description DocBits-PRO-Full sowie ION API Connector DocBits-PRO-Import-LnTaxCodeFull](https://lh7-us.googleusercontent.com/90c2E47fMC9CKNVY8DtgyaNUAqAnQmfErZm\_R-njUlEdIX6mafMUOk3GcAooaWfCzD4-OmdPUq5VSuMXmTSNjVEc924ASIPqmTxAQXqsq6eKs5y82rvwHxqnsT4S-sEm2mQRNwleiubkwIO\_kS9Vwzg)

#### **API 2 (Mitte) – Ermäßigt**

Name und Beschreibung hängen von der von Ihnen verwendeten Umgebung und Ihren Präferenzen ab.

![Dialog ION API Activity Properties für den API-Aufruf des reduzierten Steuersatzes mit den Feldern ION API Connector und ION API Call Name](https://lh7-us.googleusercontent.com/vw1hM3W4eCt\_8OG7Ht203tckaWarPOLi463WvQzGgixTMnfk7iC27JzL3iNgd5LmvBzWTFnYa3QNy5y\_oNSHJ9R-Ck5CAgLoBmGurbCn1RZ32jiSJr-LUnL3b0nhHctBqcCx\_25L1Ce-\_va3ZgfKXY8)

#### **API 3 (unten) – Frei**

Name und Beschreibung hängen von der von Ihnen verwendeten Umgebung und Ihren Präferenzen ab.

![Dialog ION API Activity Properties mit Name und Description DocBits-PRO-Free](https://lh7-us.googleusercontent.com/C0wmqAkrlgyXlMjKsGMOqre4MPLuHawrZB1oYDzkGFocperUB5dKea7kx44hrA\_Kz6Ptx495cQbwq\_EHfEGNvvpr\_0dvCuUS2zz0-SARyuNbf2gKsK3vTdd4Sfg3jWtE1YAN3o0VpoK\_HRn7T-fFOR8)

Sobald alle oben genannten Schritte abgeschlossen sind, SPEICHERN und AKTIVIEREN Sie den Datenfluss, indem Sie die folgenden Schaltflächen drücken

![Schaltflächen zum Speichern und Aktivieren unterhalb der Arbeitsfläche des Datenflusses](https://lh7-us.googleusercontent.com/f8gkYY1Z\_W1if2h1es9vbjebtDX0zGiqY4p9OD68gKSAcNU6si-guvyIg8hzdjP7TulZ6Yq8NcbT2EyuHleVeNxpY\_6TDlbgIUaxDJ72ILcy8kVvFuSja7FT6gpYhMLFGw7wv-r0XyFN8xIrQ3OuUGI)

## **Auslösen der BODs (LN)**

Öffnen Sie LN in Infor

![Startseite von Infor LN mit dem Anwendungsmenü und der Firmenauswahl](https://lh7-us.googleusercontent.com/aAKRLInqsogQLv9nye2rHLtVFlW4yaCpnQ8A4cKG5A2145Tl6poOxthfo2InYimNk5dd8RabYrX9xP7sPO0aJ5ThF07ZVfKvUXBqVoxRJg53IhpeOeiA4B\_CGOpeLKWlPbCf4EaFXjgzmBOcezocF9k)

Navigieren Sie zu Common → BOD Messaging → Publish BODs → Publish Financial Master Data

![Sitzung Publish Financial Master Data in Infor LN mit der Registerkarte Options, Modus Insertion und der Auswahl der Firma](https://lh7-us.googleusercontent.com/pMAgPzyhBNrEsFkTm8-iniHBhEXIPswoJ8URt\_v0fv\_7dSayrS8UkN7F9WMAOZQB9Q6sCe9faRl4rRDDft3VdrzfNUT-IbWxE6GyWPPKZh4R67JRmXmJ2NsTVPdjLo6uJdCpki7QDpgiY\_azWtqaqKA)

Wählen Sie MORE und klicken Sie auf LnTaxCode

![Menü MORE in der Sitzung Publish Financial Master Data mit den BODs wie AccountingBookDefinition, AccountingEntity und LnTaxCode](https://lh7-us.googleusercontent.com/MtjE7Glgv7e\_F\_CJ4LXMuWk6SaInmNFlKzhGJu71iGgxRWtjI96lX5J0gqxRcj3y1u4E6Aq-xNEpuf83dsjHh6op0qeH89oBMvlVTTD\_VhGs10-gjuIb0eyc9b3dcCk75Wa5sASreXKW6SbQPYrs8sM)

Aktivieren Sie das Kontrollkästchen, um die LnTaxCode-BODs auszuwählen

![BOD-Liste mit der per Kontrollkästchen ausgewählten Zeile LnTaxCode sowie den Schaltflächen PROCESS, CLOSE, SELECT ALL und CLEAR ALL](https://lh7-us.googleusercontent.com/VTFntcBK0GVsUdr\_fZBUaN8rXYdufObLE7PnwwNg9QU69zYwKHvwFZ7En9WZ6p\_WGIkVdqEjBBYeIYSuHHJWBWYonwd6Edtr0ZZuGsX3qhNMDWQWefOaGfrYxrq\_yLm6\_gEw967PGp3HK0hzO-G2XiQ)

Navigieren Sie zurück zum Reiter OPTIONS; Ihre Konfiguration sollte wie folgt aussehen

![Registerkarte OPTIONS der Sitzung Publish Financial Master Data mit Modus, Auswahlbereich Firma 005108 und den Settings-Optionen](https://lh7-us.googleusercontent.com/2tr7VHNOLActJCiLGC6jyWsdyqwZV7Je6UsekeoBo57qNpOBDYtOQuoelKOdvLMRo6uQJWn1S4ir\_zRZHAx2C96NyKp4ZjIUyFCYt58T59TqO3ml0ZfiEtSLwdRPp9g8pkMemN0xDS5ao8DL5xgosWE)

Wenn Sie die BODs veröffentlichen möchten, wählen Sie PROCESS.

Das Endergebnis sollte Ihnen eine ähnliche Tabelle in Ihrer DocBits-Umgebung liefern.

![Dokumentenliste in DocBits mit den importierten Steuercode-Dokumenten und ihrem Verarbeitungsstatus](https://lh7-us.googleusercontent.com/4wK-mfKl0UNqvp5ngolE54miiwAKxAcOERO2mSDWzZ5t838VhFZrZGzCMeIyg7WDPpHvNzkeWRJV7ZZdsaxwXiFS9uxm29QZUYHhs9gU2v6QgSz07vfjpHXW3oTb5ZiiiTjI93gmV9MDTHbNWJmrvHY)

**Passende Anleitungen** · [LN](README.md) · [Feldzuordnungen](../field-mappings.md)
