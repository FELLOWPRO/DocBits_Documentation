# Clasificación y extracción

## Descripción general

**Clasificación y extracción** controla cómo reconoce DocBits qué tipo de documento ha recibido (clasificación) y cómo lee de él los valores y las tablas (extracción). Los administradores lo utilizan para ajustar la división, la extracción de tablas, la comparación de importes y la asignación automática del tipo de documento para toda la organización. Los cambios afectan a los documentos que se procesen después.

En estos ajustes puede:

* Controlar cómo se **dividen** los documentos cargados y cuántas páginas se procesan
* Decidir si se permite el redondeo al **comparar importes**
* Configurar la **extracción de tablas**, incluido el modelo de IA utilizado por proveedor
* Activar o desactivar el procesamiento de archivos **ZUGFeRD** no compatibles
* Definir **reglas de clasificación** que asignan un tipo de documento automáticamente
* Revisar los **Modelos de IA** y sus etiquetas entrenadas

La página tiene **General** y **Reglas de clasificación**, además de **Modelos de IA** cuando el módulo de modelos y etiquetas está habilitado para su organización. Los modelos de clasificación personalizados y las etiquetas de **Modelos de IA** son independientes del selector de nivel de extracción de **General → Extracción**.

| Pestaña | Contenido |
|---|---|
| General | División de documentos, Procesamiento de documentos, Formato de cantidad, Extracción y Documento electrónico |
| Reglas de clasificación | Reglas regex que clasifican documentos por nombre de origen |
| Modelos de IA | Modelos entrenados a medida con sus etiquetas, tipos de documento y prioridad |

## Acceder a los ajustes de clasificación y extracción <a href="#acceder-a-los-ajustes-de-classification-and-extraction" id="acceder-a-los-ajustes-de-classification-and-extraction"></a>

Vaya a **Configuración** → **Procesamiento de documentos** → **Clasificación y extracción**.

## ¿Qué ajuste actúa en qué paso del proceso?

<figure><img src="../../../../.gitbook/assets/process-extraction-es-20261028.png" alt="Proceso desde el archivo hasta el dato reconocido: entrada, tipo de documento, valores extraídos y resultado"><figcaption><p>Clasificación y extracción en cada paso del proceso. El diagrama es esquemático; el comportamiento real lo determinan los ajustes activos de su organización.</p></figcaption></figure>

La clasificación responde a la pregunta **“What kind of document is this?”**. La extracción responde **“What values does it contain?”**. Los ajustes de esta página afectan a distintos puntos del procesamiento y no deben entenderse como un único interruptor de IA.

1. **Prepare input:** en los PDF se puede usar el texto existente o el OCR; los documentos electrónicos compatibles pueden aportar valores estructurados. Una división activada puede separar un documento entrante según el código de barras o los criterios QR configurados.
2. **Determine document type:** las reglas de clasificación y los modelos asignan los documentos a un tipo y, si es necesario, a un subtipo. Esta asignación debe distinguirse de la posterior extracción de campos y tablas.
3. **Extract values:** las tablas pueden seguir rutas distintas según la configuración y las reglas guardadas aplicables. Los campos de cabecera tienen sus propios indicadores de origen. Por tanto, el modelo de IA seleccionado por sí solo no explica cada fila ni cada valor de campo.
4. **Trace the result:** en la pantalla de validación, compruebe qué pestaña de tabla contiene las filas y qué indicador de origen tiene un campo de cabecera. Si falta un paso de procesamiento, lea los logs del documento antes de cambiar ajustes.

### Distinguir entre ruta de reglas y ruta de IA

Las reglas de tabla guardadas adecuadas pueden determinar la extracción de la tabla para la plantilla o el proveedor correspondiente. Sin reglas adecuadas, se puede usar la ruta de IA cuando la extracción de tablas por IA está activada. Las columnas individuales pueden tener sus propias opciones de IA. Que un campo de cabecera se haya rellenado con IA no significa que la tabla también se haya extraído con IA; los campos de cabecera y las tablas se deciden por separado.

La guía de diagnóstico [¿Qué ruta de extracción se utilizó?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) explica pestañas, identificadores de origen y protocolos. La página [AI model](ai-model.md) explica el estándar de la organización y las anulaciones relacionadas con la plantilla.

<figure><img src="../../../../.gitbook/assets/classify-overview-es-1231.png" alt="Clasificación y extracción con las pestañas General, Reglas de clasificación y Modelos de IA."><figcaption><p>En General puede revisar la división de los documentos y el límite de páginas antes de modificar los ajustes.</p></figcaption></figure>

{% hint style="warning" %}
Los ajustes de aquí se aplican a toda la organización y a los documentos que se procesen después. Reinicie un documento para volver a extraerlo con un ajuste modificado.
{% endhint %}

## General

La pestaña **General** agrupa los ajustes en secciones plegables. La mayoría de los controles se guardan cuando cambia su valor. Si modifica el **Patrón de código de barras** y el campo contiene un valor, valídelo antes de guardarlo. Si cambia la versión de la extracción de tablas, DocBits le pedirá que confirme el cambio. Revise la organización y el comportamiento previsto antes de editar un control.

### División de documentos <a href="#document-splitting" id="document-splitting"></a>

**Dividir** decide si un documento cargado se divide en varios documentos cuando aparece un código de barras en una de sus páginas. El desplegable ofrece:

* Sin división, DocBits procesa el archivo como un único documento. Es la opción predeterminada.
* **Dividido por código de barras/código QR** – el documento se divide en cada código de barras detectado.

<figure><img src="../../../../.gitbook/assets/classify-split-es-1231.png" alt="División por código de barras o QR con los tipos CODE-128 y QR-CODE. El patrón está oculto."><figcaption><p>Compruebe qué tipos de código activan la división y si el patrón limita las coincidencias.</p></figcaption></figure>

Cuando se selecciona **Dividido por código de barras/código QR**, aparecen dos campos más:

* **Tipo de código de barras** – uno o varios tipos de código de barras que se deben detectar, por ejemplo *CODE-128* o *QR-CODE*.
* **Patrón de código de barras** – una regex que el valor del código de barras debe cumplir para que se active la división. Déjelo vacío para dividir con cualquier código de barras de los tipos seleccionados. El patrón se valida antes de guardarse; una expresión no válida se notifica de inmediato.

Tras una división correcta, el documento principal se elimina y las páginas continúan como documentos independientes que comparten el mismo lote.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Ilustración isométrica de ocho hojas en una bandeja con un escáner que lee un código de barras en la hoja 6. Hay separadores delante de las hojas 3 y 6 que dividen las hojas en tres documentos, y una banda elástica rodea toda la bandeja."><figcaption><p>Ejemplo con el patrón <code>^INV\d{6}$</code>: los códigos de las hojas 3 y 6 coinciden y cada uno inicia un documento nuevo, el código de la hoja 4 no coincide y no divide nada, y la banda elástica representa el lote que comparten los documentos resultantes.</p></figcaption></figure>

### Procesamiento de documentos <a href="#document-processing" id="document-processing"></a>

**Páginas para procesar** limita cuántas páginas se someten a OCR, se clasifican y se extraen por documento.

<figure><img src="../../../../.gitbook/assets/classify-process-es-1231.png" alt="El campo Páginas para procesar contiene el valor 10."><figcaption><p>En este ejemplo se procesan las diez primeras páginas. Para procesarlas todas, deje el campo vacío o escriba 0.</p></figcaption></figure>

* Vacío o **0** significa que se procesan todas las páginas.
* Un número *N* limita el OCR, la clasificación y la extracción a las primeras *N* páginas. El documento completo se sigue almacenando, mostrando y exportando; las páginas que superan el límite se muestran en modo de solo lectura.

### Formato de cantidad <a href="#amount-formatting" id="amount-formatting"></a>

Dos interruptores controlan cómo se comparan los importes con los datos maestros y los pedidos.

<figure><img src="../../../../.gitbook/assets/classify-amount-es-1231.png" alt="Formato de cantidad con las opciones de redondeo y coincidencia exacta desactivadas."><figcaption><p>Con ambos interruptores desactivados se aplica la tolerancia predeterminada.</p></figcaption></figure>

| Permitir redondeo | Requerir coincidencia exacta | Diferencia permitida al comparar importes |
| --- | --- | --- |
| desactivado | desactivado | ±0.05 (comportamiento predeterminado) |
| activado | desactivado | ±0.5 |
| desactivado | activado | ninguna, los importes deben coincidir exactamente |

Solo uno de los dos interruptores puede estar activo a la vez; activar uno desactiva el otro. Elija la coincidencia exacta solo si sus datos maestros y sus pedidos contienen los mismos importes hasta el céntimo.

### Extracción de tablas <a href="#table-extraction" id="table-extraction"></a>

{% hint style="info" %}
**Prerequisites for a working table extraction**

* El tipo de documento tiene **table columns** (Configuración → Procesamiento de documentos → Tipos de documento → [Table Columns](../../global-settings/document-types/table-columns/README.md)). Sin columnas no hay dónde extraer.
* **Extracción de tabla** o **Extracción de tabla de IA** está activado más abajo, para toda la organización.
* El documento tiene texto legible: se ejecutó el OCR, o se usa E-Text en los PDF generados digitalmente ([Ajustes de OCR](../ocr-settings.md)).
* El entrenamiento y las anulaciones del modelo de IA se aplican **per layout**, no por nombre de proveedor. Una tabla entrenada se aplica a todos los documentos que DocBits asigna a ese layout. Normalmente proceden de un solo proveedor, pero también pueden ser de otro proveedor con un layout muy similar.
{% endhint %}

Puede extraer tablas de los documentos activando **Extracción de tabla** o **Extracción de tabla de IA**. Una tabla entrenada (ya sea basada en IA o manual) siempre está vinculada a un layout reconocido.

<figure><img src="../../../../.gitbook/assets/classify-table-es-1231.png" alt="Sección Extracción con las opciones Extracción de tabla y Extracción de tabla de IA activadas."><figcaption><p>Aquí puede comprobar si se permite la extracción por reglas, por IA o por ambos métodos.</p></figcaption></figure>

**Extracción de tabla** – Activa la extracción de tablas basada en reglas. Las tablas se entrenan por layout en la pantalla de validación (*Go to table extraction view*).\
Más información sobre el entrenamiento [aquí](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**Extracción de tabla de IA** – Usa IA para extraer tablas de cualquier proveedor sin entrenamiento. Si los resultados de un layout no son lo bastante precisos, entrene la tabla con un documento de ese layout; las reglas guardadas tienen entonces prioridad sobre la IA para ese layout.

**Utilice la visión artificial para la extracción de tablas (IA).** Elija la entrada para la extracción de tablas por IA en un desplegable de cuatro modos. Se trata de una selección de modo, no de un interruptor de encendido/apagado aparte. Cambiar el modo seleccionado guarda el ajuste de inmediato:

* **Desactivado (solo texto)** – solo se utiliza el texto del OCR.
* **Solo imágenes** – solo se lee la imagen de la página.
* **Híbrido (texto e imágenes)** – la capa de texto y la imagen de la página se combinan en la misma solicitud.
* **Automático (se decide según el documento)** – DocBits elige la entrada de solo texto o híbrida para cada documento.

<figure><img src="../../../../.gitbook/assets/classify-vision-es-1231.png" alt="Modos de visión artificial con Desactivado (solo texto) seleccionado."><figcaption><p>Puede usar texto, imágenes o ambos. En el modo automático, DocBits elige la entrada para cada documento.</p></figcaption></figure>

**Utilizar extracción estructurada (IA)** – el interruptor establece el valor predeterminado de salida estructurada de la organización. Las columnas solicitadas dependen de la selección de tres estados de Use AI; las anulaciones de plantilla y el entrenamiento del proveedor también influyen. Lea la [guía completa de configuración, vista previa y ejemplo](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) para Structured Output para tablas.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-es-20261104.png" alt="Controles actuales de Extraction. Structured Output está desactivado en esta configuración existente, por lo que no se muestra ninguna vista previa del esquema."><figcaption><p>Controles actuales de Extraction. Structured Output está desactivado en esta configuración existente, por lo que no se muestra ninguna vista previa del esquema.</p></figcaption></figure>

**Extracción de tablas para el cálculo de costes** – si está activado, DocBits puede extraer elementos de coste de las tablas a nivel de línea y clasificarlos en consecuencia.\
Explicación detallada disponible [aquí](table-extraction-for-costing-element.md).

**Extraer automáticamente el código fiscal** – si está activado, el sistema rellena automáticamente el campo **Tax Code** en la pantalla de validación, siempre que haya un campo de código de impuestos configurado.\
Más información sobre este ajuste [aquí](auto-extract-tax-code.md).

**Guardar reglas de extracción (solo administradores)** – solo los administradores pueden hacer clic en *Save Rules* en el entrenamiento de tablas. Actívelo cuando los usuarios guarden una y otra vez reglas que rompen la extracción de un proveedor.

**Extraer campos ocultos** – también se extraen los campos marcados como ocultos en los ajustes de campos. Úselo cuando un valor sea necesario para una regla o una exportación pero no deba mostrarse en la pantalla de validación.

**Modelo de IA** – establece el modelo de la organización para la extracción de campos y tablas. El menú ofrece Full, Fast, Nexus, Nexus Flash, Auto y Auto Nexus. Compruebe disponibilidad, calidad, tiempo de ejecución y coste con documentos representativos. Un nivel no siempre es el más preciso o el más rápido para cada documento. Las anulaciones de plantilla pueden sustituir el ajuste de la organización. La tabla situada debajo del selector muestra:

* Qué **suppliers** utilizan qué modelo de IA
* Si utilizan la extracción estructurada (IA) y E-Text
* Opciones para eliminar una entrada y restablecer así el proveedor al valor predeterminado

Este ajuste se explica en detalle [aquí](ai-model.md).

#### ¿Por qué la tabla es distinta según el proveedor?

El procesamiento de tablas depende de las reglas y los ajustes guardados en el contexto del proveedor o la plantilla correspondiente:

* **Saved rules** (entrenamiento de tablas): posición de la tabla y asignación de sus columnas en el layout de ese proveedor.
* **AI table tags and formatting rules**: indicaciones que el usuario guardó para la tabla AI de ese layout.
* **Template-specific AI model:** la selección realizada en la pantalla de validación se guarda por organización y plantilla de extracción actual. No cambia automáticamente todas las plantillas del mismo proveedor. Sin una anulación, se utiliza el ajuste de organización aplicable.

Así, el proveedor A con reglas guardadas muestra una tabla determinista en la pestaña *Extracted table* de la pantalla de validación, mientras que el proveedor B sin reglas recibe la *AI Extracted table*. Para que el proveedor B se comporte como A, entrene una vez la tabla de B. Para restablecer un proveedor, elimine sus reglas en la pantalla de validación o restablezca sus datos de entrenamiento en la tabla AI Model. Esto presupone que DocBits asigna A y B a layouts distintos: si ambos comparten un layout, también comparten las reglas guardadas, y eliminarlas afecta a los dos.

<a id="preference-keys"></a>

#### Claves de preferencia

Cada interruptor de esta sección se guarda como una preferencia de la organización. Utilice la clave cuando establezca el valor a través de la API (`/preferences/set_preference`), un script o el DocBits MCP (`get_preference` / `set_preference`).

| Ajuste | Clave de preferencia | Valores | Valor predeterminado | Ámbito |
|---|---|---|---|---|
| Dividir | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organización |
| Tipo de código de barras | `SPLIT_DOCUMENT_BARCODE_TYPE` | lista de nombres de tipos de código de barras | vacío | Organización |
| Patrón de código de barras | `SPLIT_DOCUMENT_BARCODE_PATTERN` | cadena regex | vacío | Organización |
| Páginas para procesar | `RESTRICT_TO_PAGES` | número; vacío o `0` = todas las páginas | `150` (consulte las notas) | Organización |
| Permitir redondeo durante la comparación de importes | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organización |
| Requerir coincidencia exacta para comparación de montos | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organización |
| Extracción de tabla | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organización |
| Extracción de tabla de IA | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organización |
| Visión artificial para la extracción de tablas (IA) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; cuando no está definida, la preferencia anterior determina el modo | vacío, equivale a `off` (consulte las notas) | Organización |
| Visión artificial para la extracción de tablas (interruptor anterior) | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; en la práctica significa `vision` | `false` | Organización |
| Utilizar extracción estructurada (IA) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | valor del entorno (consulte las notas) | Organización; se puede anular por layout |
| Extracción de tablas para el cálculo de costes | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organización |
| Extraer automáticamente el código fiscal | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organización |
| Guardar reglas de extracción (solo administradores) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organización |
| Extraer campos ocultos | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organización |
| Modelo de IA | `AI_MODEL` | nombre del nivel: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (se establece con el selector AI Model; los valores técnicos almacenados los gestiona DocBits) | valor del entorno (consulte las notas) | Organización; se puede anular por layout |
| Versión de la extracción de tablas (diálogo de confirmación) | `TBL_EXT_VERSION` | cadena de versión | – | Organización |
| Ajustes de OCR → Usar los datos de IA para las tablas si están disponibles | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organización |
| Ajustes de OCR → Usar el texto electrónico si está disponible | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organización; se puede anular por layout |

Notas:

* Las preferencias booleanas se guardan como las cadenas `true` / `false`. Una clave no definida utiliza el valor predeterminado de ese ajuste; la interfaz muestra **Extract hidden fields** como activado cuando no está definida. No suponga que toda clave ausente significa false. En la mayoría de estas claves, DocBits convierte `1` o `0` en `true` / `false`. No lo hace con todas: `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` y `CHARGES_TABLE_EXTRACTION`, por ejemplo, se guardan exactamente como se envían. Envíe siempre `true` o `false`.
* `RESTRICT_TO_PAGES`: mientras su organización no haya guardado un valor propio, se aplica el valor predeterminado de `150` páginas. Un valor vacío guardado o `0` significa todas las páginas.
* `AI_MODEL` y `USE_STRUCTURED_EXTRACTION` no tienen un valor predeterminado fijo: mientras su organización no haya guardado un valor propio, se aplica el valor predeterminado de su entorno de DocBits. La página de ajustes muestra el valor vigente. En un layout nuevo sin reglas de tabla guardadas, DocBits puede activar automáticamente la extracción estructurada y guardarlo para ese layout; consulte [Structured Output para tablas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Un `TABLE_EXTRACTION_VISION_MODE` sin definir se resuelve a partir del interruptor anterior `TABLE_EXTRACTION_USE_VISION`: `true` se resuelve como `vision`, cualquier otro valor como `off`.
* Cambiar una clave surte efecto en los documentos procesados a partir de ese momento. Reinicie un documento para volver a extraerlo con el nuevo ajuste.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` y `USE_ETEXT_IF_AVAILABLE` se pueden anular para un solo layout: un administrador abre un documento con ese layout en la pantalla de validación y cambia el ajuste en **More options**. La anulación tiene entonces prioridad sobre la preferencia de la organización y el documento se reinicia. Consulte [Modelo de IA específico del proveedor](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) y [Structured Output para tablas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* A través del [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md), `get_preference` lee una clave y `set_preference` la escribe. Para escribir se necesitan permisos de administrador de la organización.

### Documento electrónico <a href="#electronic-document" id="electronic-document"></a>

**Procesar ZUGFeRD PDF no admitido** – Si está activado, las versiones de **ZUGFeRD** no compatibles se procesan como PDF estándar y el XML incrustado se ignora.

La lista de versiones de **ZUGFeRD** compatibles se encuentra [aquí](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/classify-edoc-es-1231.png" alt="Documento electrónico con la opción Procesar ZUGFeRD PDF no admitido activada."><figcaption><p>Si la versión de ZUGFeRD no es compatible, este ajuste permite procesar el PDF sin utilizar el XML incrustado.</p></figcaption></figure>

## Reglas de clasificación <a href="#classification-rules" id="classification-rules"></a>

La pestaña **Reglas de clasificación** lista las reglas que asignan un tipo de documento automáticamente durante el procesamiento. Cada regla compara un **regex pattern** con el nombre de origen del documento y, si coincide, establece el tipo de documento y opcionalmente un subtipo de documento.

Cambie a la pestaña haciendo clic en **Reglas de clasificación** en la parte superior de la página.

<figure><img src="../../../../.gitbook/assets/classify-rules-es-1231.png" alt="Búsqueda por columna, botón Agregar y encabezados de la tabla de reglas de clasificación."><figcaption><p>Busque una regla por sus datos o seleccione Agregar para definir una nueva.</p></figcaption></figure>

La tabla tiene una fila por regla con estas columnas:

* **Tipo** – dónde se aplica el patrón. Existen dos tipos: **Barcode** y **E-Mail**.
* **Patrón** – la regex guardada para la regla.
* **Tipo de documento** – el tipo de documento que se asigna cuando el patrón coincide.
* **Subtipo de documento** – el subtipo de documento que se asigna cuando el patrón coincide.
* **Suborganización** – la suborganización a la que se limita la regla. Vacío significa que la regla se aplica a todas las suborganizaciones.
* **Acciones** – el menú de la fila con *Edit* y *Delete*.

El campo de búsqueda situado encima de la tabla filtra todas las columnas, incluidas las etiquetas mostradas de las columnas de desplegable.

### Añadir una nueva regla de clasificación

1.  Haga clic en **Agregar** encima de la tabla.

    <figure><img src="../../../../.gitbook/assets/classify-rule-es-1231.png" alt="Formulario Configurar la regla de clasificación con el campo Patrón y el interruptor Mostrar ayuda."><figcaption><p>El último campo permite elegir el subtipo de documento. En esta versión aparece con la etiqueta incorrecta «Tipo de documento subconsportado».</p></figcaption></figure>
2. Rellene los campos:
   * **Patrón** (obligatorio) – la regex que busca la regla.
   * **Tipo** (obligatorio) – **Barcode** o **E-Mail**. Esto decide contra qué nombre de origen se compara el patrón.
   * **Suborganización** *(opcional)* – limita la regla a una suborganización.
   * **Tipo de documento** – el tipo de documento que se asigna cuando el patrón coincide.
   * **Subtipo de documento** *(opcional)* – un tipo más específico; la lista depende del tipo de documento seleccionado. Cambiar el tipo de documento borra el subtipo de documento.
3.  Haga clic en **Guardar**.

El diálogo valida el patrón antes de guardar. Un patrón que ya utiliza otra regla se rechaza con *Pattern already exists*; un patrón vacío se rechaza con el mensaje de campo obligatorio.

#### Ayuda del patrón

El interruptor **Mostrar ayuda** situado debajo del campo de patrón abre una referencia en línea con los formatos de nombre de origen contra los que se compara el patrón:

* **O365** – `Correo electrónico compartido + Carpeta › Correo electrónico compartido › Carpeta › Correo electrónico › ID`
* **Gmail** – `Correo electrónico + Carpeta › Carpeta › Correo electrónico › ID`

<figure><img src="../../../../.gitbook/assets/classify-help-es-1231.png" alt="Ayuda con los formatos de origen de O365 y Gmail y dos ejemplos de expresiones regulares."><figcaption><p>Compruebe el orden de los campos del servicio de correo. Los dos puntos separan los campos del nombre de origen.</p></figcaption></figure>

Ejemplos incluidos en el panel:

* `.*@acme\.de.*` – cualquier origen de ese buzón
* `^ap@acme\.de:.*` – un buzón concreto, cualquier carpeta

Consejo: ancle con `^` / `$` para coincidencias exactas, escape los puntos como `\.` y use `:` como separador de campos. Prevalece el primer conjunto de campos presente en el nombre de origen.

Si utiliza el tipo **E-Mail**, el patrón se compara con los nombres de buzón y carpeta del correo importado, no con el contenido del documento.

### Editar una regla de clasificación

1.  Haga clic en los tres puntos de la columna **Acciones** de la regla que desea cambiar.
2.  Seleccione **Edit**. El diálogo se abre con los valores actuales de la regla.
3. Realice sus cambios en el patrón, el tipo, la suborganización, el tipo de documento o el subtipo de documento.
4.  Haga clic en **Guardar**.

Se aplica la misma validación que al añadir una regla: el patrón no puede estar vacío ni duplicar el patrón de otra regla.

### Eliminar una regla de clasificación

1. Haga clic en los tres puntos de la columna **Acciones**.
2. Seleccione **Delete**.

La regla se elimina de la lista de inmediato. Eliminar una regla no cambia los documentos que ya se clasificaron con ella.

## Modelos de IA <a href="#ai-models" id="ai-models"></a>

La pestaña **Modelos de IA** muestra los modelos entrenados a medida disponibles para la clasificación de documentos y sus etiquetas. Solo aparece cuando el módulo de modelos y etiquetas está habilitado para su organización.

<figure><img src="../../../../.gitbook/assets/classify-models-es-1231.png" alt="Pestaña Modelos de IA seleccionada sin modelos disponibles."><figcaption><p>Si su organización aún no tiene modelos personalizados, la lista está vacía. En esta versión aparece el mensaje «ningún record fue encontrado».</p></figcaption></figure>

La pestaña muestra los modelos personalizados disponibles para su organización.

### Modelos

Cada modelo es una entrada expandible con:

* El **model name** y una insignia **Default** en el modelo que se utiliza cuando no se aplica ningún otro.
* El número de **labels** entrenadas para ese modelo.
* Por modelo, una vez expandido: **Tipo**, **First page only** y **Version**.

Debajo de esa información se listan las etiquetas del modelo.

### Etiquetas

Las etiquetas son lo que aprende el modelo. Cada etiqueta asigna un patrón que el modelo reconoce a un tipo de documento.

* **Name** – el nombre de la etiqueta.
* **Next model** – un modelo que continúa procesando la salida de esta etiqueta.
* **DOC TYPE** – el tipo de documento que asigna la etiqueta.
* **Subtipo de documento** – un tipo más específico para la etiqueta.
* **Priority** – el orden en que se evalúan las etiquetas; primero los números más bajos.

El campo de búsqueda situado encima de la tabla de etiquetas filtra las etiquetas del modelo seleccionado.

### Editar una etiqueta

Haga clic en el icono del lápiz de una fila de etiqueta para abrir el diálogo de edición. Ofrece **Next model** y **Tipo de documento**; establezca uno de los dos, ya que el diálogo requiere o un modelo siguiente o un tipo de documento. Haga clic en **Guardar** para aplicar el cambio.

## Páginas relacionadas

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output para tablas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [Modelo de IA](ai-model.md) – los seis niveles de extracción y cómo obtiene un proveedor su propio modelo
* [Extraer automáticamente el código fiscal](auto-extract-tax-code.md)
* [Extracción de tablas para el cálculo de costes](table-extraction-for-costing-element.md)
* [Ajustes de OCR](../ocr-settings.md)