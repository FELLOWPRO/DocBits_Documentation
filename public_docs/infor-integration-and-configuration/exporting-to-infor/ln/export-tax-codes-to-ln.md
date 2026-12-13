# Exportar Códigos de Impuestos a LN

## **Descripción general:**

\
Esta guía te guiará a través del proceso de configuración para asegurar que los códigos de impuesto se exporten correctamente de DocBits a LN.

## **Códigos de Impuesto Únicos**

### **Paso 1: Configurar Lista de Valores**

1.  Ve a **Ajustes** -> **Procesamiento de documentos** -> **Búsqueda de datos maestros** -> **Lista de valores**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-es.png" alt="Listas de valores de DocBits; los nombres específicos de la organización están ocultos."><figcaption><p>Listas de valores de DocBits; los nombres específicos de la organización están ocultos.</p></figcaption></figure>
2.  Haz clic en **Nuevo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-es.png" alt="Página Lista de valores con las listas existentes y el botón Nuevo"><figcaption></figcaption></figure>
3.  Crea una lista con el nombre `Tax_Country` y haz clic en **Guardar**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Country" width="563"><figcaption></figcaption></figure>
4.  Crea las siguientes tres listas adicionales:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  Haz clic en una de las listas recién creadas para abrirla. Luego, presiona el botón **Añadir fila** para agregar una nueva fila.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207-es.png" alt="Página Lista de valores con la lista Tax Country seleccionada y el botón Añadir fila arriba a la derecha"><figcaption></figcaption></figure>
6.  Ingresa los valores respectivos deseados de **LN** y presiona **Guardar** para guardar los cambios.

    * Si tienes múltiples valores, puedes volver a hacer clic en **Añadir fila** para agregar una fila por cada valor adicional.

    <div><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-es.png" alt="Panel Crear valores con el valor DE en el campo Valor"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-es.png" alt="Formulario de un valor nuevo: suborganización, sinónimos y traducciones. No se introdujo ni guardó ningún valor; la selección de idioma corresponde a su traducción."><figcaption><p>Formulario de un valor nuevo: suborganización, sinónimos y traducciones. No se introdujo ni guardó ningún valor; la selección de idioma corresponde a su traducción.</p></figcaption></figure></div>

    * **NOTA:** Puedes encontrar los Códigos de Impuesto en LN bajo: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt=""><figcaption></figcaption></figure>

### **Paso 2: Agregar Campos en DocBits**

1.  Navega a **Ajustes** -> **Procesamiento de documentos** -> **Tipos de Documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción."><figcaption><p>Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción.</p></figcaption></figure>
2.  Elige el menú **Campos** correspondiente al Tipo de Documento donde deseas agregar los campos.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-es.png" alt="Página Tipos de documento con el enlace Campos del tipo Factura resaltado"><figcaption></figcaption></figure>
3.  Bajo **Desglose IVA y Base**, crea seis nuevos campos de la siguiente manera:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-es.png" alt="Página Campos del tipo de documento Factura con el botón Crear campo en el grupo Desglose IVA y Base"><figcaption></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Nombre</strong></td><td><strong>Título</strong></td><td><strong>Tipo de campo</strong></td><td><strong>Lista de valores</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_country, un campo Dropdown con la lista Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_country_2, un campo Dropdown con la lista Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_country_3, un campo Dropdown con la lista Tax_Country"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_code_without_country, un Dropdown con la lista Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_code_without_country_2, un Dropdown con la lista Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15.png" alt=""><figcaption></figcaption></figure></div>

4.  Después de guardar cada campo, haz clic en **Guardar ajustes** para aplicar los cambios.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20.png" alt=""><figcaption></figcaption></figure>

### **Paso 3: Editar diseño**

1.  Ve a **Ajustes** -> **Procesamiento de documentos** -> **Tipos de Documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción."><figcaption><p>Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción.</p></figcaption></figure>
2.  Abre el menú **Diseños** para el Tipo de Documento que deseas editar.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-es.png" alt="Página Tipos de documento con el enlace Diseños del tipo Factura resaltado"><figcaption></figcaption></figure>
3.  Selecciona el **Origen del documento** apropiado para el cual deseas aplicar los Códigos de Impuesto.

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt=""><figcaption></figcaption></figure>
4.  Desplázate hacia abajo hasta la sección **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-es.png" alt="Creador de diseño con el grupo Tax Details y los campos de importe neto, importe iva y % iva"><figcaption></figcaption></figure>
5. Expande el menú desplegable **Elementos de formulario**.
6.  En la sección **Tax Details**, utiliza la herramienta **Horizontal Separator**. Arrástrala y suéltala entre las subsecciones dentro de la sección de impuestos para separarlas claramente y reducir la confusión.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22.png" alt=""><figcaption></figcaption></figure>
7. Expanda el menú desplegable **Fields**.
8.  Busca **Tax Country** y arrastra y suelta el campo en su área respectiva.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23.png" alt=""><figcaption></figcaption></figure>
9.  Busca **Tax Code** y arrastra y suelta el campo en su área correspondiente.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24.png" alt=""><figcaption></figcaption></figure>
10. Guarda la plantilla.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt=""><figcaption></figcaption></figure>

### Paso 4: Verifica que todo funcionó

Después de subir un nuevo documento a DocBits con la configuración de documento correcta seleccionada, ahora deberías poder seleccionar los códigos de impuesto que agregaste a las listas en el Paso 1.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt=""><figcaption></figcaption></figure>

## Código de Impuesto Múltiple

### **Paso 1: Configurar Lista de Valores**

1.  Ve a **Ajustes** -> **Procesamiento de documentos** -> **Búsqueda de datos maestros** -> **Lista de valores**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-es.png" alt="Listas de valores de DocBits; los nombres específicos de la organización están ocultos."><figcaption><p>Listas de valores de DocBits; los nombres específicos de la organización están ocultos.</p></figcaption></figure>
2.  Haz clic en **Nuevo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-es.png" alt="Página Lista de valores con las listas existentes y el botón Nuevo"><figcaption></figcaption></figure>
3.  Crea una lista con el nombre `Tax_Country` y haz clic en **Guardar**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Country" width="375"><figcaption></figcaption></figure>
4.  Crea las siguientes tres listas adicionales:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-es.png" alt="Cuadro de diálogo Crear nueva lista con el nombre Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  Haz clic en una de las listas recién creadas para abrirla. Luego, presiona el botón **Añadir fila** para agregar una nueva fila.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207-es.png" alt="Página Lista de valores con la lista Tax Country seleccionada y el botón Añadir fila arriba a la derecha"><figcaption></figcaption></figure>
6.  Ingresa los valores respectivos deseados de **LN** y presiona **Guardar** para guardar los cambios.

    * Si tienes múltiples valores, puedes volver a hacer clic en **Añadir fila** para agregar una fila por cada valor adicional.

    <div><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-es.png" alt="Panel Crear valores con el valor DE en el campo Valor"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-es.png" alt="Formulario de un valor nuevo: suborganización, sinónimos y traducciones. No se introdujo ni guardó ningún valor; la selección de idioma corresponde a su traducción."><figcaption><p>Formulario de un valor nuevo: suborganización, sinónimos y traducciones. No se introdujo ni guardó ningún valor; la selección de idioma corresponde a su traducción.</p></figcaption></figure></div>

    * **NOTA:** Puedes encontrar los Códigos de Impuesto en LN bajo: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt=""><figcaption></figcaption></figure>

### **Paso 2: Agregar Campos en DocBits**

1.  Navega a **Ajustes** -> **Procesamiento de documentos** -> **Tipos de Documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción."><figcaption><p>Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción.</p></figcaption></figure>
2.  Elige el menú **Campos** correspondiente al Tipo de Documento donde deseas agregar los campos.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-es.png" alt="Página Tipos de documento con el enlace Campos del tipo Factura resaltado"><figcaption></figcaption></figure>
3.  Bajo **Desglose IVA y Base**, crea seis nuevos campos de la siguiente manera:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-es.png" alt="Página Campos del tipo de documento Factura con el botón Crear campo en el grupo Desglose IVA y Base"><figcaption></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Nombre</strong></td><td><strong>Título</strong></td><td><strong>Tipo de campo</strong></td><td><strong>Valor</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_country, un campo Dropdown con la lista Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_country_2, un campo Dropdown con la lista Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_country_3, un campo Dropdown con la lista Tax_Country"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_code_without_country, un Dropdown con la lista Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos para tax_code_without_country_2, un Dropdown con la lista Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15.png" alt=""><figcaption></figcaption></figure></div>

4.  Después de guardar cada campo, haz clic en **Guardar ajustes** para aplicar los cambios.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20.png" alt=""><figcaption></figcaption></figure>

### **Paso 3: Editar diseño**

1.  Ve a **Ajustes** -> **Procesamiento de documentos** -> **Tipos de Documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-es.png" alt="Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción."><figcaption><p>Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción.</p></figcaption></figure>
2.  Abre el menú **Diseños** para el Tipo de Documento que deseas editar.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-es.png" alt="Página Tipos de documento con el enlace Diseños del tipo Factura resaltado"><figcaption></figcaption></figure>
3.  Selecciona el **Origen del documento** apropiado para el cual deseas aplicar los Códigos de Impuesto

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt=""><figcaption></figcaption></figure>
4.  Desplázate hacia abajo hasta la sección **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-es.png" alt="Creador de diseño con el grupo Tax Details y los campos de importe neto, importe iva y % iva"><figcaption></figcaption></figure>
5. Expande el menú desplegable **Elementos de formulario**.
6.  En la sección Tax Details, utiliza la herramienta **Sub Group**. Arrástrala y suéltala junto a un campo existente.

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt=""><figcaption></figcaption></figure>
7.  Para nombrar tu subgrupo, haz clic en el subgrupo e ingresa el nombre deseado en el campo **Etiqueta**.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt=""><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt=""><figcaption></figcaption></figure></div>
8.  Arrastra y suelta los campos que correspondan a este grupo en el campo **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt=""><figcaption></figcaption></figure>
9. Expanda el menú desplegable **Fields**.
10. Busca **Tax** y arrastra y suelta los campos respectivos, como **Tax Country** y **Tax Code**, en el subgrupo correspondiente.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt=""><figcaption></figcaption></figure>
11. Repite los pasos 5 a 10 2 veces para alcanzar el siguiente estado:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt=""><figcaption></figcaption></figure>
12. Guarda la plantilla.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt=""><figcaption></figcaption></figure>

### Paso 4: Verifica que todo funcionó y los cambios resultantes

Después de subir un nuevo documento a DocBits con la configuración de documento correcta seleccionada, podrás seleccionar los códigos de impuesto que agregaste en el Paso 1 y agregar múltiples códigos de impuesto configurados en el Paso 3.

* El documento comenzará con tres secciones distintas: una para montos de Impuesto Completo, una para montos de Impuesto Reducido y una para montos de Impuesto Libre.
* Hacer clic en el botón más dentro de una sección creará un duplicado, permitiendo múltiples envíos a la tasa de impuesto seleccionada.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt=""><figcaption></figcaption></figure>

* Las secciones se pueden eliminar haciendo clic en el botón de eliminar.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt=""><figcaption></figcaption></figure>

* Los Montos Totales se calcularán como una suma de todas las secciones.
* La validación del Monto Total se modificará en función de todas las secciones de impuestos.
* Los scripts para nuevas secciones solo se pueden aplicar una vez que se hayan agregado campos a la vista.

### Nota para LN:

En **LN**, la posición USt se completará en función del número de posición del menú desplegable Tax Code/Tax Country. Solo se enviará el número de posición para exportar.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt=""><figcaption></figcaption></figure>

#### **Mapeo de Exportación**

Para vincular la Línea de Impuesto con la Línea de Costo:

1. Agrega `TaxLine` a la lista **InvoiceCostFields**.
2. Agrega la siguiente entrada, siguiendo el ejemplo a continuación:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt=""><figcaption></figcaption></figure>

**Guías relacionadas** · [Integración con Infor LN](README.md) · [Exportación a Infor](../README.md)
