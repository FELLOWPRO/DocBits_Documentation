# Automatyczny odczyt kodu podatkowego

## **Gdzie to włączyć**

1. Przejdź do **Settings → Document Processing → Classification and Extraction**.
2. Włącz **Auto extract tax code**.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="English automatic tax-code extraction settings."><figcaption><p>Ustawienia automatycznego odczytu kodu podatkowego.</p></figcaption></figure>

## **Co to robi?**

* Po włączeniu system **automatycznie uzupełnia pole kodu podatkowego** na ekranie **Validation Screen**, pod warunkiem że skonfigurowano **pole kodu podatkowego**.



* Logika używana do określenia kodu podatkowego została opisana w poniższej tabeli.

<table data-full-width="true"><thead><tr><th>Typ dokumentu faktury</th><th></th><th>Kod podatkowy</th><th>Lub w polu tekstowym</th><th>Numer PO</th><th>Kraj dostawcy</th><th>Reguła</th></tr></thead><tbody><tr><td>Faktura kosztowa</td><td>Z kwotą podatku</td><td>NAGDH</td><td>LD + % (zaokrąglone do najwyższej wartości bezwzględnej)</td><td>puste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj jest krajem firmy</td></tr><tr><td>Faktura kosztowa</td><td>Bez kwoty podatku</td><td>NAGD0</td><td>LD + % (zaokrąglone do najwyższej wartości bezwzględnej)</td><td>puste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj jest krajem firmy</td></tr><tr><td>Faktura kosztowa</td><td>Bez kwoty podatku</td><td>EUDH</td><td>ED 0 %</td><td>puste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj różni się od kraju firmy i jest krajem UE w tabeli krajów (tcmcs010)</td></tr><tr><td>Faktura zamówienia</td><td>Z kwotą podatku</td><td>NAHGH</td><td>IG + % (zaokrąglone do najwyższej wartości bezwzględnej)</td><td>niepuste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj jest krajem firmy</td></tr><tr><td>Faktura zamówienia</td><td>Bez kwoty podatku</td><td>NAHG0</td><td>IG + % (zaokrąglone do najwyższej wartości bezwzględnej)</td><td>niepuste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj jest krajem firmy</td></tr><tr><td>Faktura zamówienia</td><td>Z kwotą podatku</td><td>EUGH</td><td>ED 0 %</td><td>niepuste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj różni się od kraju firmy i jest krajem UE w tabeli krajów (tcmcs010)</td></tr><tr><td>Faktura kosztowa</td><td>Bez kwoty podatku</td><td>IMGD</td><td>ID 0 %</td><td>puste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj różni się od kraju firmy i nie jest członkiem UE w tabeli krajów (tcmcs010)</td></tr><tr><td>Faktura zamówienia</td><td>Z kwotą podatku</td><td>IMHG</td><td>IG 0 %</td><td>niepuste</td><td>Mogą to być 2 pierwsze cyfry numeru podatkowego <br>lub kraj adresu dostawcy tccom120.cadr  -->  tccom130.cadr, pole tccom130.ccty</td><td>Gdy kraj różni się od kraju firmy i nie jest członkiem UE w tabeli krajów (tcmcs010)</td></tr></tbody></table>
