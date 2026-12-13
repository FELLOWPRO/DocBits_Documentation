# Kody podatkowe

## **Tworzenie punktów połączenia DocBits**

Otwórz ION Desk → Połącz → Punkty połączenia

![Strona główna ION Desk z otwartym menu Connect i pozycjami Connection Points, Data Flows, API Flows, Mappings oraz File Templates](https://lh7-us.googleusercontent.com/QLQB17W\_hywZWBqme8Wio-orbdOdFHXLv5zTd89B3EkeS0WCuuo5Pv1CndLRQ2rFUefvQYM95U2Unhrl3YU3WAR23Ij\_tDw\_TOEVenWjyCh-9H8CPFSezF2gmED7u5QTR7q9WV4CSXRvDqkmKJYPqAI)

Będziesz potrzebować 4 punktów połączenia dla tego przepływu danych, 3 punktów połączenia API dla różnych kategorii kodów podatku (stawka podstawowa, stawka obniżona i zwolnienie z podatku) oraz punktu połączenia aplikacji reprezentującego Twoją firmę LN.

Aby utworzyć nowe przyłącza należy wybrać przycisk “+ADD””

![Strona Connection Points w ION Desk z listą istniejących punktów połączenia i przyciskiem +ADD](https://lh7-us.googleusercontent.com/cECLuIswRSK3WWhUMi1n3tm2AIcrksZdpz7ZCO6-H\_MzaKe9CDT0w1b7GKJ8GtT\_d6nvvDe4ukLJfWcMocbHZ5dSSCw25Ky7-JUdrYb893GYYyaHL9tTjG1ZniORJPLSu1zJxL3c-1VQRw4IC0LpYuA)

Wybierz “API” na dole listy opcji

![Lista typów punktów połączenia z Infor LN i IMS via API Gateway w grupie Infor Technology oraz pozycją API na końcu listy](https://lh7-us.googleusercontent.com/bpeLxdmi8b10LLMGy02vMRXuLoic9kFLywnpd6SSYV0fNv82dQahyvaA85mC1PEVScNW4m63fOw89vkhQr0-ou8VWOSjkwGWG5GnP7GQl77THtjXWP3YNo8LUzAstpCs0Q5fOjxaoT\_\_ZKM4jciHA5I)

Zostaniesz przeniesiony na następną stronę

![Puste okno punktu połączenia API w ION Desk z datą ostatniej zmiany i sekcją Connection Documents](https://lh7-us.googleusercontent.com/4pcN0B7aibjn\_Qn8nMgkzRc\_NiXev-c1wJudDKo2V5r0ORuajVzfzAWnWu0Wt68hKMKSLYkieUhOYChkcZuCZDWkg-F22Rq2WvVqgPweSg3by2TGrrJHweKWTlf\_DK1X2pCkoNU4yoGo3DyHsoqcGjg)

Tutaj wpiszesz wszystkie szczegóły punktu podłączenia TaxCode. Dla każdego z trzech tworzonych punktów połączenia wykonaj następujące czynności

* Wprowadź nazwę: TaxCodeFull, TaxCodeReduced, TaxCodeFree
* Opis: Może być taki sam jak nazwa lub podobny
* Zaimportuj utworzone konto usługi.

Przejdź do zakładki “Documents” i wybierz ikonę PLUS, aby dodać potrzebne BOD, jak poniżej

![Pasek scenariusza punktu połączenia API z ikonami Get from API, Send to API i Trigger](https://lh7-us.googleusercontent.com/byhA18LzkcY9ZyfnzyDlru5qBx88E8U1yggMNNkoHGsYVCbNkflNFXGVvJwMvE\_104VCjoYOM0SQIJVniyBBdn5UKasVR0uat6UvmCmpzz9ZYsY2Wv14B4ElOwqcg2qklxYAQVU84UOG70l3fMLRrwo)

Wyszukaj BOD

![Karta Document punktu połączenia z podkartami Input Document, ION API Request Parameters, Request Body i Settings](https://lh7-us.googleusercontent.com/DAKzvEsjCmk1jy7L6GwrVY2DWg3\_InluNftWnR7hGlnyeBxSDW6XTDPBMLqtJuUc9Lq3Nga6-EKS4tZpOjE09h5FUJaTm\_E70UdA4l17jWGQ6BSr121lC3LzhffUXi6Bsk5EZEz4XHyjekk1Njb3H4I)

Wyszukaj BOD o nazwie “Sync.LnTaxCode”, kliknij na niego i naciśnij “OK”, aby dodać BOD.

![Okno Select Document Type z tekstem filtra sync.lntax i pozycją Sync.LnTaxCode na liście wyników](https://lh7-us.googleusercontent.com/7BLwrq8kr9OTHleI2anmAr2-4ChksQ0pptddwm1quFHquGfnMBEW32RFx31ETGbrxf0KGVr-VzlZC9h9heD3ymTq9L5NZEV1b9E67IIR0is18UGBCoJ5j7KIMmF533EDMvZzgi4LXqAkV9zgCyl0\_Lk)

Przejdź do sekcji ION API. W obszarze API Call Name możesz użyć nazwy BOD, Sync.LnTaxCode

Naciśnij przycisk “SELECT”

![Karta ION API Request Parameters z API Call Name Sync.LnTaxCode i Product LN](https://lh7-us.googleusercontent.com/7MukO6oUAzVBFMPhFepwMvugqnhDDMhX9j7wZRU7BU0OusW3CKpMgqQNC7uNlehPp6eFniVxrX3DxjgsGZ\_Tmt\_cQOWGGiBfXAQfCC85amOGp1VY8RGo3nPABCiwzaIkYmnQF6t3FPVZ1fPV6fLazNc)

Wybierz API skonfigurowany dla środowiska, z którym pracujesz i wyszukaj następujące API. Po wybraniu naciśnij “OK”.

![Okno Search ION API Operation z Product DocBits-Demo, filtrem import_xml i pasującymi operacjami import_xml](https://lh7-us.googleusercontent.com/IpUUqJaXF0MmIeR6gtE9GDCccLfNsQLZ-RSHhQGVwJEj8WJwI-twgiHpFomBKhbnTUUKrhxJ0EUZ7F\_21MCSBjNS2VQq3azprekoxctRJZ-NJUHhb4J9rHUSRDoR\_OCzDHTG5q5KTwWMHOR5qNoNd38)

Następnie przejdź do zakładki Treść żądania.

W tym miejscu nastąpi niewielka zmiana dla każdego punktu połączenia. Jest to widoczne w mapowaniach pól, które przypiszesz do każdego kodu podatku, ponieważ różnią się one nieznacznie.

![Karta Request Body z formatem multipart/form-data i wierszami typu danych dla data_type, field_mappings i file](https://lh7-us.googleusercontent.com/f4c-1M9mgCci2jjxkhaCDFX9bRWzMDaRwVv4XiaUH7BpHchPklvMnWoP\_ILSm6VB7GoFJNJzHsEPzk3eCFyLm1Kc3QI8OufjQ1mr7PqowjzViFDWc2opiNE1ODICtI9yEyUOi\_d\_hzN8CGo8gu6Ec84)

W wierszu field\_mappings, pod wartością, umieścisz szczegółowe mapowania pól dla tworzonego punktu połączenia kodu podatku (stawka podstawowa, stawka obniżona lub zwolnienie z podatku). Te mapowania są dostępne pod adresem https://docbits.com/doc/field-mappings/.

Efekt końcowy powinien wyglądać tak samo lub podobnie jak na powyższym obrazku. Gdy już to zrobisz, kliknij opcję SAVE znajdującą się tutaj.

![Punkt połączenia API DocBits-Stage-Import-LnTaxCodeFull ze scenariuszem Send to API, API Call Name Sync.LnTaxCode i dokumentem do wysłania Sync.LnTaxCode](https://lh7-us.googleusercontent.com/LSYrbElw6BgQbbIdSstbakfwLENZ\_09WQcQhjO7kbb2U3jSK\_\_wFnr43tIj2hTHYegQ9lrSZBuJ9N7MNewr2W3yjPCrrVLeP9UAZjvrKKBzeY9h-q6FrVd5gPtlH0iP0GpMcvhGxjAnHN7BlY8CmT3c)

## **Konfiguracja przepływu danych**

Przejdź do ION Desk → Połącz → Przepływy danych

![Menu ION Desk z rozwiniętą grupą API Flows i wybraną pozycją Connection Points](https://lh7-us.googleusercontent.com/cpWAepQyLP8V0b-Oj7djzl21eZLU2JdnJPEMPs53Uq-adZbaCegl35RjguLx8rsP2E87ZmwbNgISFIpAy6kOeahaBCSygDVSJzmv1GQGn1w1MgR8N08mnnfhb02XjsLnt\_rVJKr4Y0UtiTf14NqTHLQ)

Kliknij “+ADD” i wybierz obieg dokumentów

![Strona Data Flows w ION Desk z przepływem dokumentów Ln-Docbits i pozycją Data Lake Flow oraz użytkownikiem ostatniej zmiany](https://lh7-us.googleusercontent.com/HYqc\_P2DQjBoc-mpsyZ\_nlPFNiU17ZCLHfiOa282-Sa5JSA3Hv1XlwFjmlPhVGnAaEAqqalJ5ka43AJOzEO3uljwVAogAHkTVer7Q9JgI0WaOVX2Uo5Z8KGEqoa3BH\_zZwup7Bh4lKe4O5kr6hmAZm4)

Utwórz następujący przepływ danych, przeciągając i upuszczając komponenty z menu do

![Puste pole robocze przepływu danych w ION Desk z paletą komponentów Application, Database, Network i Message Queue](https://lh7-us.googleusercontent.com/V\_aJHPhFJssPUQ4mAHU20SVPSfhqhjU8BOQ2Ws1MtaauKp6OVAENLXod2uQe6Zbuc5JKZx6Bp3WyJtkQtkbnDluZZS5GLMGcaC9EuCrV8cn2aJk2y-Cih3PP2dg-umW0iDhak5UXNUuPxwkgqVg-mvk)

### **Aplikacja (LN)**

![Węzeł Application w przepływie danych z gałęziami Get from i Send to prowadzącymi do End](https://lh7-us.googleusercontent.com/2CCNlz0S-Z8p\_l9kPPUMqPkreoO3aLy8MkqY6UFMIABJRNFXGTFMXbaw78E42g8fEO4ZxFL\_oJMf2QnWn2xZLtS4zjN8AzCS\_B2i2x-tjWmmjyVLa1jSLQAnSB8-EhNfNISzf2uuX9kcqN-QixUUXvw)

Tutaj wybierzesz swoją firmę LN, ostateczny wynik powinien wyglądać podobnie do poniższego

![Okno Application Activity Properties z Name LN_companyno i Application in01_1100](https://lh7-us.googleusercontent.com/b5pb4YfbZMCSi2X-xT4mj-Yw\_Uu77zNyJGl3rntVdqf907PwgX6Z9uQJIoHA2FS5M\_mVbdQgkh0HWgsOgtkoySmtrT7W8CrqsqlCnPEt6hv\_yODGulfp1qdxXvrB1HL-en3W9bY285fC3kARLZfSfck)

### **Dokument**

![Przepływ danych z węzłem aplikacji LN_companyno połączonym z węzłami API przez gałęzie Yes i No aż do End](https://lh7-us.googleusercontent.com/U8cqu3jABU3RQLGEGsS5qCnDkc-boTpAdZEVIUA9AlmD9Oz33JvnzD43SBTmLY55i8Bsr4lbi6udeIimCcRG1NgWbynv6OllCLaJPC50kJ0gPq7rsR5Rvj50yKngMiNvnYoLLT\_Hzn5cyhp18jq\_IyI)

W tym miejscu dodaj komunikat BOD Sync.LnTaxCode z poprzedniego kroku. Wynik powinien wyglądać następująco.

![Karta Documents węzła aplikacji z dokumentem Sync.LnTaxCode na liście](https://lh7-us.googleusercontent.com/bgC1y3NtmX09XBjng\_pKmP5VQ5w0E\_VuFOfMF1rYs3iGGL5OaMHkKoyQJNtcVtbS6bEvF4KdtFNaX0VxT9MF0P-zTDnOnt5mhA0Gxcs4eMcRLtbXl5a\_8y84XyLyvh61-LdoQ7f15j-wE1nl\_TSYSDg)

### **Filtry**

![Przepływ danych z węzłem decyzyjnym LN_companyno rozgałęziającym się do węzłów filtra i API oraz trzech węzłów End](https://lh7-us.googleusercontent.com/1Cv1XxqdpiNfonz6jdFgz9zGibQTRLd\_0ONFHf3FvzPB9-sQuX4lTUyuDWzm-RffuPf5jDmZAZwUqbXX-1kers1sEb9ykRMHeYYP6zGgF8yZ247Dx0nG04kSYUTTKSwt3NLS-3TwXA5tbvy5z8HA2bw)

#### **Filtr 1 (góra): stawka podstawowa**

Nazwa i opis będą zależeć od środowiska, z którego korzystasz i Twoich preferencji.

![Okno Filter Properties z Name TaxRateFull i Description TaxRateFull](https://lh7-us.googleusercontent.com/WVKWUme9uUjRRn7dZ5c\_RyPk\_GCTFEfiNxU\_H5aA979k5hOv2coDYEJHu4K1EaTLUf8\_Pd9ffOk757DaflF0Se0gZ1ZYvRk4QHlpKP0IeirfNr-L6JU3Z\_xFZJ2eeFI-Rhcctwk9QOHRORGNt1oIEpE)

![Karta Attributes okna Filter Properties z atrybutem RateNumeric i ścieżką dokumentu LnTaxCode/SingularRatesGroup/SingularRate/RateNumeric](https://lh7-us.googleusercontent.com/1gCPbUtC7KknzEHVZqIMKyjQGmNyNnR4c1mJ5x0LCJnAjd8D3SdW3W6nPMTsLokL-W2-XjoSM9MU1mJ77K12g887r\_jHoHBwquN1Ore2AmyjCaf\_YVT78KiKtY\_itlr-vyMvJrU7YV6ErgVSYbw5SEU)

![Karta Conditions okna Filter Properties z warunkiem TaxFull OR Tax16 OR Tax20 na ścieżce RateNumeric](https://lh7-us.googleusercontent.com/ijzGaLt9Uhzw6Wf66ah3auWo5TbkCnM-xGDYezsXXjPEkdCe5RO1wWfhhhG0qRuKbojijLKUm-WUV21eRdq36moWu9Ft0ujexe\_1lTUUEQbfXPvtrzP7iudkSaG\_oiX\_LV7AqZRGlNAp0OXnN8BXRIM)

#### **Filtr 2 (środek): stawka obniżona**

Nazwa i opis będą zależeć od środowiska, z którego korzystasz i Twoich preferencji.

![Okno Filter Properties z Name TaxRateReduced i Description TaxRateReduced](https://lh7-us.googleusercontent.com/pKLo6q5zCQOZQhiRppyd8M-nlIrX5leGUiCct4Xn-4teIZTip5GAJVP0EFc2PrJ6EeDmU2KVOHRKVCaaML4sK8jCnsgTmxbTYjc-9CNd6bOfU-WD9tySeKL7gSRltjzoTEI5Ozrd\_s-7qj2KVNOWN7s)

![Karta Attributes okna Filter Properties z atrybutem RateNumeric filtra stawki obniżonej](https://lh7-us.googleusercontent.com/87PoQQ5q\_35buL\_VNcvz3v-um1upk1U579LDASCJptnnC8ip5mwXxz89d1YmtIK59dOUhl9dfz6BrXBLSNUy6EnWU5uPmUEzbLQv-MwzR0dDkuM1BJ477yre-X4QeJzkkzprF9y5wCWY4zvaooMwIZ0)

![Karta Conditions okna Filter Properties z warunkiem TaxReduced AND TaxReduced2 na ścieżce RateNumeric](https://lh7-us.googleusercontent.com/Pa19AN6Mhxbn6bHSc5qKEGM0xRsEV6v77ooyeg5-91i8qGhaThb4328nr\_g6a\_z-7BOCJmWpo8Gbd2twl9FQkOf1Q8QZqOkJmxsIxaTP0R6dASgZdIV6z7p8PFYPYUJ1eKp8btYOBapliANstQSUgAQ)

#### **Filtr 3 (dół): zwolniony z podatku**

Nazwa i opis będą zależeć od środowiska, z którego korzystasz i Twoich preferencji.

![Okno Filter Properties z pustymi polami Name i Description dla filtra stawki zwolnionej](https://lh7-us.googleusercontent.com/c\_SuWaZ3gF-FbOPWkxB\_eFgkT-TGJEYwV\_fQT05wGWHFNzI9SDZRQfauVMeBl0rn79QdU-W3kRgN-hWsYkfdMSevlYyiNPxxT\_3RxXcETo-lkjvI5TCygUag91PFJycrRdMA5hSQJCuzt8FekMwpu98)

![Karta Attributes okna Filter Properties z atrybutem RateNumeric filtra stawki zwolnionej](https://lh7-us.googleusercontent.com/HGZ8fR6XgYtZ46i8Rov8xIr5J4z8DmGFfJkeovDGzT7S68VYI-OdG5jpMdoOiROIZckYMbVIlPQmS\_kWQazJVbco1t4ZH5Sr73b4xePlisnbm9ZLJrOPwtXn7-90F1FcFH99P6ZKI0hCWdI6z4d7qNA)

![Karta Conditions okna Filter Properties z warunkiem TaxFree na ścieżce RateNumeric](https://lh7-us.googleusercontent.com/\_APmMO6A2AG2km4H4em-ZMrn6\_XRpO3zxRhZwftiaKi5uoDhv3TTzCBfi8WVDCf6mOQNgtcEJ-z-BmP28J86noGJ5dgqVni2QIxePaO5-LU8fdwRqySUQt\_6wmFWiOFzTMmItcClQPRaSKUaosgWwNk)

### **APIs**

![Przepływ danych z węzłami API i węzłem decyzyjnym LN_companyno połączonymi z ich węzłami End](https://lh7-us.googleusercontent.com/XDhVCKHYaxrRIFyYfq0guXwnZH6jK-WZIFj2i0Wkr4kxyNcdCH1TzKd0Pb3-H6qs-b7JZ3UUIGm0BVHiUL7Aya-D7YOSV8p8tnwQeAfBN30T4fW5-ANePN1TcvUr1gzLJPwj7rRO4Hw4ziuyYrqZBX8)

W tym miejscu wybierasz utworzone wcześniej punkty połączenia API. Można tego dokonać poprzez wybranie API z rozwijanego menu “Select ION API Connector”.

#### **API 1 (góra): stawka podstawowa**

Nazwa i opis będą zależeć od środowiska, z którego korzystasz i Twoich preferencji.

![Okno ION API Activity Properties z Name i Description DocBits-PRO-Full oraz ION API Connector DocBits-PRO-Import-LnTaxCodeFull](https://lh7-us.googleusercontent.com/90c2E47fMC9CKNVY8DtgyaNUAqAnQmfErZm\_R-njUlEdIX6mafMUOk3GcAooaWfCzD4-OmdPUq5VSuMXmTSNjVEc924ASIPqmTxAQXqsq6eKs5y82rvwHxqnsT4S-sEm2mQRNwleiubkwIO\_kS9Vwzg)

#### **API 2 (środek): stawka obniżona**

Nazwa i opis będą zależeć od środowiska, z którego korzystasz i Twoich preferencji.

![Okno ION API Activity Properties wywołania API dla stawki obniżonej z polami ION API Connector i ION API Call Name](https://lh7-us.googleusercontent.com/vw1hM3W4eCt\_8OG7Ht203tckaWarPOLi463WvQzGgixTMnfk7iC27JzL3iNgd5LmvBzWTFnYa3QNy5y\_oNSHJ9R-Ck5CAgLoBmGurbCn1RZ32jiSJr-LUnL3b0nhHctBqcCx\_25L1Ce-\_va3ZgfKXY8)

#### **API 3 (dół): zwolniony z podatku**

Nazwa i opis będą zależeć od środowiska, z którego korzystasz i Twoich preferencji.

![Okno ION API Activity Properties z Name i Description DocBits-PRO-Free](https://lh7-us.googleusercontent.com/C0wmqAkrlgyXlMjKsGMOqre4MPLuHawrZB1oYDzkGFocperUB5dKea7kx44hrA\_Kz6Ptx495cQbwq\_EHfEGNvvpr\_0dvCuUS2zz0-SARyuNbf2gKsK3vTdd4Sfg3jWtE1YAN3o0VpoK\_HRn7T-fFOR8)

Po wykonaniu wszystkich powyższych czynności SAVE i ACTIVATE przepływ danych poprzez naciśnięcie następujących przycisków

![Przyciski zapisu i aktywacji pod polem roboczym przepływu danych](https://lh7-us.googleusercontent.com/f8gkYY1Z\_W1if2h1es9vbjebtDX0zGiqY4p9OD68gKSAcNU6si-guvyIg8hzdjP7TulZ6Yq8NcbT2EyuHleVeNxpY\_6TDlbgIUaxDJ72ILcy8kVvFuSja7FT6gpYhMLFGw7wv-r0XyFN8xIrQ3OuUGI)

## **Wyzwalanie BOD (LN)**

Open LN in Infor

![Strona główna Infor LN z menu aplikacji i wyborem firmy](https://lh7-us.googleusercontent.com/aAKRLInqsogQLv9nye2rHLtVFlW4yaCpnQ8A4cKG5A2145Tl6poOxthfo2InYimNk5dd8RabYrX9xP7sPO0aJ5ThF07ZVfKvUXBqVoxRJg53IhpeOeiA4B\_CGOpeLKWlPbCf4EaFXjgzmBOcezocF9k)

Przejdź do Wspólne → BOD Wiadomości → Opublikuj BOD → Opublikuj podstawowe dane finansowe

![Sesja Publish Financial Master Data w Infor LN z kartą Options, trybem Insertion i wyborem firmy](https://lh7-us.googleusercontent.com/pMAgPzyhBNrEsFkTm8-iniHBhEXIPswoJ8URt\_v0fv\_7dSayrS8UkN7F9WMAOZQB9Q6sCe9faRl4rRDDft3VdrzfNUT-IbWxE6GyWPPKZh4R67JRmXmJ2NsTVPdjLo6uJdCpki7QDpgiY\_azWtqaqKA)

Wybierz MORE i kliknij LnTaxCode

![Menu MORE w sesji Publish Financial Master Data z BOD takimi jak AccountingBookDefinition, AccountingEntity i LnTaxCode](https://lh7-us.googleusercontent.com/MtjE7Glgv7e\_F\_CJ4LXMuWk6SaInmNFlKzhGJu71iGgxRWtjI96lX5J0gqxRcj3y1u4E6Aq-xNEpuf83dsjHh6op0qeH89oBMvlVTTD\_VhGs10-gjuIb0eyc9b3dcCk75Wa5sASreXKW6SbQPYrs8sM)

Zaznacz pole wyboru, aby wybrać BZT LnTaxCode

![Lista BOD z wierszem LnTaxCode zaznaczonym polem wyboru oraz przyciskami PROCESS, CLOSE, SELECT ALL i CLEAR ALL](https://lh7-us.googleusercontent.com/VTFntcBK0GVsUdr\_fZBUaN8rXYdufObLE7PnwwNg9QU69zYwKHvwFZ7En9WZ6p\_WGIkVdqEjBBYeIYSuHHJWBWYonwd6Edtr0ZZuGsX3qhNMDWQWefOaGfrYxrq\_yLm6\_gEw967PGp3HK0hzO-G2XiQ)

Przejdź z powrotem do zakładki OPTIONS. Twoja konfiguracja powinna wyglądać następująco

![Karta OPTIONS sesji Publish Financial Master Data z trybem, zakresem wyboru firmy 005108 i opcjami Settings](https://lh7-us.googleusercontent.com/2tr7VHNOLActJCiLGC6jyWsdyqwZV7Je6UsekeoBo57qNpOBDYtOQuoelKOdvLMRo6uQJWn1S4ir\_zRZHAx2C96NyKp4ZjIUyFCYt58T59TqO3ml0ZfiEtSLwdRPp9g8pkMemN0xDS5ao8DL5xgosWE)

Jeśli chcesz opublikować BOD, wybierz PROCESS.

Wynik końcowy powinien dać podobną tabelę w twoim środowisku DocBits.

![Lista dokumentów w DocBits z zaimportowanymi dokumentami kodów podatkowych i ich statusem przetwarzania](https://lh7-us.googleusercontent.com/4wK-mfKl0UNqvp5ngolE54miiwAKxAcOERO2mSDWzZ5t838VhFZrZGzCMeIyg7WDPpHvNzkeWRJV7ZZdsaxwXiFS9uxm29QZUYHhs9gU2v6QgSz07vfjpHXW3oTb5ZiiiTjI93gmV9MDTHbNWJmrvHY)

**Powiązane instrukcje** · [LN](README.md) · [Mapowania pól](../field-mappings.md)
