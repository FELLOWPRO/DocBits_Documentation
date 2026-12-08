# Barcodetoewijzing

### Overzicht

De instelling **Barcodetoewijzing** (Barcode Assignment) voegt een barcodehulpmiddel toe aan het **validatiescherm voor documenten**. Het leest de barcodes en QR-codes die in een document worden gevonden en laat u **hun waarden aan de velden van het document toewijzen** — bijvoorbeeld een order-, referentie- of pakbonnummer uit een barcode invullen in plaats van het te typen.

Deze instelling is **standaard uitgeschakeld**.

### Hoe in te schakelen

1. Ga naar **Settings**.
2. Selecteer **Document Processing** (zijbalkgroep **Documentverwerking**).
3. Selecteer **Module** en open **Document Integration**.
4. Open de sectie **Document Type**.
5. Zoek **Barcode Assignment** en zet de schakelaar aan.

<figure><img src="../../../../.gitbook/assets/barcode_assignment_toggle.png" alt="Schakelaar Barcodetoewijzing"><figcaption><p>De schakelaar Barcodetoewijzing in Settings → Document Processing → Module → Document Integration.</p></figcaption></figure>

### Wat u krijgt als u het inschakelt

Zodra de instelling is ingeschakeld, verschijnt er een nieuwe **barcodeknop** (een QR-code-pictogram) in de werkbalk aan de rechterkant van het **validatiescherm**. Deze knop is het startpunt van de hele functie — zonder de instelling blijft het pictogram verborgen.

<figure><img src="../../../../.gitbook/assets/barcode_assignment_validation_icon.png" alt="Het barcodepictogram (QR-code) in de validatiewerkbalk"><figcaption><p>Wanneer de instelling is ingeschakeld, verschijnt het barcodepictogram in de validatiewerkbalk.</p></figcaption></figure>

Hier ziet u het pictogram in context op het validatiescherm, naast het document dat wordt gecontroleerd:

<figure><img src="../../../../.gitbook/assets/s150-barcode_assignment_validation_screen-nl.png" alt="Validatie van een fictieve factuur met barcode en QR-code."><figcaption><p>Validatie van een fictieve factuur met barcode en QR-code.</p></figcaption></figure>

### Hoe barcodes worden gelezen

DocBits detecteert de barcodes tijdens de documentverwerking en biedt hun gedecodeerde waarden aan voor toewijzing. Eén document kan meerdere barcodetypes bevatten — bijvoorbeeld een **QR-code**, een **Code 128** en een **EAN-13** — die elk een andere waarde coderen, zoals een ordernummer, een factuurnummer of een leveranciers-GLN.

<figure><img src="../../../../.gitbook/assets/barcode_assignment_demo_invoice.png" alt="Demofactuur met meerdere barcodetypes"><figcaption><p>Voorbeeld van een DocBits-demofactuur met drie barcodetypes (QR-code → ordernummer, Code 128 → factuurnummer, EAN-13 → leveranciers-GLN), die elk een waarde coderen die u aan een veld kunt toewijzen.</p></figcaption></figure>

{% hint style="info" %}
Welke barcodetypes worden gedetecteerd, wordt bepaald door de instelling **Bar-Code / QR Code Extraction**. Als het dialoogvenster *“no barcodes extracted found”* toont, zorg er dan voor dat barcode-extractie is ingeschakeld en dat de verwachte types (bijvoorbeeld QR-code, Code 128, EAN-13) zijn geselecteerd. Zie [Bar-Code / QR Code Extraction](bar-code-qr-code-extraction/README.md).
{% endhint %}

### Het dialoogvenster Barcodetoewijzing gebruiken

1. Open een document op het **validatiescherm**.
2. Klik op het **barcodepictogram** in de rechter werkbalk.
3. Het dialoogvenster **Barcodetoewijzing** toont elke barcode die DocBits in het document heeft gedetecteerd, weergegeven als `Barcode <n> : <waarde>`.

<figure><img src="../../../../.gitbook/assets/s150-barcode_assignment_dialog-nl.png" alt="Uitgelezen barcodes aan documentvelden koppelen."><figcaption><p>Uitgelezen barcodes aan documentvelden koppelen.</p></figcaption></figure>

4. Open voor elke barcode de vervolgkeuzelijst en kies het veld waarin de waarde moet komen.

<figure><img src="../../../../.gitbook/assets/s150-barcode_assignment_field_options-nl.png" alt="Beschikbare velden in het venster voor barcodekoppeling."><figcaption><p>Beschikbare velden in het venster voor barcodekoppeling.</p></figcaption></figure>

5. Zodra u een veld selecteert, wordt dat veld gevuld met de waarde van de barcode.

<figure><img src="../../../../.gitbook/assets/s150-barcode_assignment_field_mapped-nl.png" alt="Niet-opgeslagen koppeling met het inkooporderveld."><figcaption><p>Niet-opgeslagen koppeling met het inkooporderveld.</p></figcaption></figure>

### Voordelen

* **Snellere, foutloze invoer**: Neem waarden rechtstreeks uit een barcode over in plaats van ze met de hand te lezen en te typen.
* **Minder typefouten**: Een gescande waarde is precies wat er in de barcode is gecodeerd.
* **U houdt de controle**: U bepaalt tijdens de validatie welke barcode in welk veld komt.

### Wanneer deze functie gebruiken

* **Documenten met barcodes**: Wanneer uw documenten barcodes/QR-codes bevatten waarvan de waarden in specifieke velden horen (bijv. order- of referentienummers).
* **Handmatige validatieworkflows**: Wanneer iemand documenten controleert en velden snel uit barcodes wil vullen.
* **Laat uitgeschakeld** als uw documenten geen bruikbare barcodes hebben, of als u alleen de automatische barcode-/QR-**extractie** nodig hebt — zie [Bar-Code / QR Code Extraction](bar-code-qr-code-extraction/README.md).

{% hint style="info" %}
**Dit is bedoeld om een barcode-/QR-waarde uit te lezen en deze tijdens de validatie aan een veld toe te wijzen.** Het automatisch extraheren van gestructureerde gegevens uit betaalcodes (zoals Swiss QR Bill of GiroCode) — en het splitsen van een bestand met meerdere pagina's bij barcodescheidingspagina's — worden afgehandeld door een **andere** instelling: [Bar-Code / QR Code Extraction](bar-code-qr-code-extraction/README.md).
{% endhint %}
