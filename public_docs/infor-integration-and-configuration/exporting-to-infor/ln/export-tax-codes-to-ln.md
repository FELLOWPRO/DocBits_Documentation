# Exportar Códigos de Impuestos a LN

## **Descripción general:**

\
Esta guía te guiará por el proceso de configuración para asegurar que los códigos de impuesto se exporten correctamente de DocBits a LN.

## **Códigos de Impuesto Únicos**

### **Paso 1: Configurar Lista de Valores**

1.  Ve a **Ajustes → Procesamiento de documentos → Lista de valores**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-es.png" alt="Listas de valores de DocBits con los nombres propios de la organización ocultos."><figcaption><p>Listas de valores de DocBits con los nombres propios de la organización ocultos.</p></figcaption></figure>
2.  Haz clic en **Nuevo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-es.png" alt="Botón Nuevo sobre las listas de valores"><figcaption><p>Selecciona «Nuevo» para crear una lista de valores.</p></figcaption></figure>
3.  Crea una lista con el nombre `Tax_Country` y haz clic en **Guardar**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Country" width="375"><figcaption><p>Crea la lista Tax_Country para los códigos de país que utiliza LN.</p></figcaption></figure>
4.  Crea las siguientes tres listas adicionales:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Code_Full"><figcaption><p>Guarda los códigos del tipo general en la lista Tax_Code_Full.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Code_Reduced"><figcaption><p>Crea la lista Tax_Code_Reduced para los códigos del tipo reducido.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Code_Free"><figcaption><p>Crea la lista Tax_Code_Free para los códigos de exención.</p></figcaption></figure></div>
5.  Haz clic en una de las listas recién creadas para abrirla. Luego, presiona el botón **Add Row** para agregar una nueva fila.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Introduce los valores de **LN** y selecciona **Guardar**.

    * Si tienes varios valores, haz clic de nuevo en **Add Row** para cada valor adicional.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-es.png" alt="Ventana Crear valores con el código DE en el campo Valor"><figcaption><p>Introduce el código de país tal como figura en LN. En este ejemplo, DE corresponde a Alemania.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-es.png" alt="Formulario para crear un valor con suborganización, sinónimos y traducciones. El idioma corresponde a la traducción del valor. No se ha introducido ni guardado ningún valor."><figcaption><p>Formulario para crear un valor con suborganización, sinónimos y traducciones. El idioma corresponde a la traducción del valor. No se ha introducido ni guardado ningún valor.</p></figcaption></figure></div>

    * **NOTE:** Puedes encontrar los códigos de impuesto en LN en: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Paso 2: Agregar Campos en DocBits**

1.  Navega a **Ajustes → Procesamiento de documentos → Tipos de documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor."><figcaption><p>En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor.</p></figcaption></figure>
2.  Selecciona la pestaña **Campos** del tipo de documento que quieras modificar.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-es.png" alt="Pestaña Campos del tipo de documento Factura"><figcaption><p>Abre «Campos» para configurar los datos fiscales de la factura.</p></figcaption></figure>
3.  En **Tax Rates & Amounts**, crea seis nuevos campos de la siguiente manera:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-es.png" alt="Lista de campos fiscales del tipo de documento Factura"><figcaption><p>Comprueba qué campos existen antes de añadir los que faltan.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-es.png" alt="Campo tax_country vinculado a la lista Tax_Country"><figcaption><p>Selecciona Tax_Country para elegir el país fiscal del tipo general.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-es.png" alt="Campo tax_country_2 vinculado a la lista Tax_Country"><figcaption><p>Usa la misma lista de países para el tipo reducido.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-es.png" alt="Campo tax_country_3 vinculado a la lista Tax_Country"><figcaption><p>Usa la lista Tax_Country también para las operaciones exentas.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-es.png" alt="Campo tax_code_without_country vinculado a Tax_Code_Full"><figcaption><p>Selecciona Tax_Code_Full como lista de códigos del tipo general.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-es.png" alt="Campo tax_code_without_country_2 vinculado a Tax_Code_Reduced"><figcaption><p>Selecciona Tax_Code_Reduced para los códigos del tipo reducido.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Después de guardar cada campo, haz clic en **Save Settings** para aplicar los cambios.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Paso 3: Editar el Diseño**

1.  Ve a **Ajustes → Procesamiento de documentos → Tipos de documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor."><figcaption><p>En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor.</p></figcaption></figure>
2.  Abre la pestaña **Diseños** del tipo de documento que quieras modificar.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-es.png" alt="Pestaña Diseños del tipo de documento Factura"><figcaption><p>Abre «Diseños» para modificar la disposición de los campos fiscales.</p></figcaption></figure>
3.  Selecciona el **Document Origin** apropiado para el cual deseas aplicar los Tax Codes

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Desplázate hacia abajo hasta la sección **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-es.png" alt="Grupo de datos fiscales con los importes netos, los impuestos y los porcentajes de IVA"><figcaption><p>Comprueba que cada tipo de IVA tenga sus propios campos de base imponible, cuota y porcentaje.</p></figcaption></figure>
5. Expande el menú desplegable **Form Elements**.
6.  En la sección **Tax Details**, utiliza la herramienta **Horizontal Separator Tool**. Arrástrala y suéltala entre las subsecciones dentro de la sección de impuestos para separarlas claramente y reducir la confusión.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. Expande el menú desplegable **Form Fields**.
8.  Busca **Tax Country** y arrastra y suelta el campo en su área respectiva.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  Busca **Tax Code** y arrastra y suelta el campo en su área correspondiente.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. Guarda la plantilla.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### Paso 4: Verifica que Todo Funcionó

Después de subir un nuevo documento a DocBits con la configuración de documento correcta seleccionada, ahora deberías poder seleccionar los códigos de impuesto que agregaste a las listas en el Paso 1.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## Código de Impuesto Múltiple

### **Paso 1: Configurar Lista de Valores**

1.  Ve a **Ajustes → Procesamiento de documentos → Lista de valores**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-es.png" alt="Listas de valores de DocBits con los nombres propios de la organización ocultos."><figcaption><p>Listas de valores de DocBits con los nombres propios de la organización ocultos.</p></figcaption></figure>
2.  Haz clic en **Nuevo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-es.png" alt="Botón Nuevo sobre las listas de valores"><figcaption><p>Selecciona «Nuevo» para crear una lista de valores.</p></figcaption></figure>
3.  Crea una lista con el nombre `Tax_Country` y haz clic en **Guardar**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Country" width="375"><figcaption><p>Crea la lista Tax_Country para los códigos de país que utiliza LN.</p></figcaption></figure>
4.  Crea las siguientes tres listas adicionales:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Code_Full"><figcaption><p>Guarda los códigos del tipo general en la lista Tax_Code_Full.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Code_Reduced"><figcaption><p>Crea la lista Tax_Code_Reduced para los códigos del tipo reducido.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-es.png" alt="Ventana Crear nueva lista con el nombre Tax_Code_Free"><figcaption><p>Crea la lista Tax_Code_Free para los códigos de exención.</p></figcaption></figure></div>
5.  Haz clic en una de las listas recién creadas para abrirla. Luego, presiona el botón **Add Row** para agregar una nueva fila.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Introduce los valores de **LN** y selecciona **Guardar**.

    * Si tienes varios valores, haz clic de nuevo en **Add Row** para cada valor adicional.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-es.png" alt="Ventana Crear valores con el código DE en el campo Valor"><figcaption><p>Introduce el código de país tal como figura en LN. En este ejemplo, DE corresponde a Alemania.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-es.png" alt="Formulario para crear un valor con suborganización, sinónimos y traducciones. El idioma corresponde a la traducción del valor. No se ha introducido ni guardado ningún valor."><figcaption><p>Formulario para crear un valor con suborganización, sinónimos y traducciones. El idioma corresponde a la traducción del valor. No se ha introducido ni guardado ningún valor.</p></figcaption></figure></div>

    * **NOTE:** Puedes encontrar los códigos de impuesto en LN en: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Paso 2: Agregar Campos en DocBits**

1.  Navega a **Ajustes → Procesamiento de documentos → Tipos de documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor."><figcaption><p>En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor.</p></figcaption></figure>
2.  Selecciona la pestaña **Campos** del tipo de documento que quieras modificar.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-es.png" alt="Pestaña Campos del tipo de documento Factura"><figcaption><p>Abre «Campos» para configurar los datos fiscales de la factura.</p></figcaption></figure>
3.  En **Tax Rates & Amounts**, crea seis nuevos campos de la siguiente manera:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-es.png" alt="Lista de campos fiscales del tipo de documento Factura"><figcaption><p>Comprueba qué campos existen antes de añadir los que faltan.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-es.png" alt="Campo tax_country vinculado a la lista Tax_Country"><figcaption><p>Selecciona Tax_Country para elegir el país fiscal del tipo general.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-es.png" alt="Campo tax_country_2 vinculado a la lista Tax_Country"><figcaption><p>Usa la misma lista de países para el tipo reducido.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-es.png" alt="Campo tax_country_3 vinculado a la lista Tax_Country"><figcaption><p>Usa la lista Tax_Country también para las operaciones exentas.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-es.png" alt="Campo tax_code_without_country vinculado a Tax_Code_Full"><figcaption><p>Selecciona Tax_Code_Full como lista de códigos del tipo general.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-es.png" alt="Campo tax_code_without_country_2 vinculado a Tax_Code_Reduced"><figcaption><p>Selecciona Tax_Code_Reduced para los códigos del tipo reducido.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Después de guardar cada campo, haz clic en **Save Settings** para aplicar los cambios.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Paso 3: Editar el Diseño**

1.  Ve a **Ajustes → Procesamiento de documentos → Tipos de documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor."><figcaption><p>En el tipo de documento correspondiente, selecciona los campos. No se ha modificado ningún interruptor.</p></figcaption></figure>
2.  Abre la pestaña **Diseños** del tipo de documento que quieras modificar.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-es.png" alt="Pestaña Diseños del tipo de documento Factura"><figcaption><p>Abre «Diseños» para modificar la disposición de los campos fiscales.</p></figcaption></figure>
3.  Selecciona el **Document Origin** apropiado para el cual deseas aplicar los Tax Codes

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Desplázate hacia abajo hasta la sección **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-es.png" alt="Grupo de datos fiscales con los importes netos, los impuestos y los porcentajes de IVA"><figcaption><p>Comprueba que cada tipo de IVA tenga sus propios campos de base imponible, cuota y porcentaje.</p></figcaption></figure>
5. Expande el menú desplegable **Form Elements**.
6.  En la sección Tax Details utiliza la herramienta **Sub Group**. Arrástrala y Suéltala junto a un campo existente

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  Para nombrar tu subgrupo, haz clic en el subgrupo e ingresa el nombre deseado en el campo **Label**.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  Arrastra y suelta los campos que correspondan a este grupo en el campo **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. Expande el menú desplegable **Fields**.
10. Busca **Tax** y arrastra y suelta los campos respectivos, como **Tax Country** y **Tax Code**, en el subgrupo correspondiente.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. Repite los pasos 5 a 10 2 veces para alcanzar el siguiente estado:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. Guarda la plantilla.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### Paso 4: Verifica que Todo Funcionó y los Cambios Resultantes

Después de subir un nuevo documento a DocBits con la configuración de documento correcta seleccionada, podrás seleccionar los códigos de impuesto que agregaste en el Paso 1 y agregar múltiples códigos de impuesto configurados en el Paso 3.

* El documento comenzará con tres secciones distintas: una para los importes de Tax Full, una para los importes de Tax Reduced y una para los importes de Tax Free.
* Al hacer clic en el botón más dentro de una sección se creará un duplicado, lo que permite múltiples envíos a la tasa de impuesto seleccionada.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* Las secciones se pueden eliminar haciendo clic en el botón de eliminar.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* Los importes totales se calcularán como una suma de todas las secciones
* La validación del importe total se modificará en función de todas las secciones de impuestos
* Los scripts para nuevas secciones solo se pueden aplicar una vez que se hayan agregado campos a la vista.

### Nota para LN:

En **LN**, la posición USt se completará en función del número de posición del menú desplegable Tax Code/Tax Country. Solo se enviará el número de posición para la exportación.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **Mapeo de Exportación**

Para vincular la Línea de Impuesto con la Línea de Costo:

1. Agrega `TaxLine` a la lista **InvoiceCostFields**.
2. Agrega la siguiente entrada, siguiendo el ejemplo a continuación:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**Guías relacionadas** · [Integración de Infor LN](README.md) · [Exportación a INFOR](../README.md)
