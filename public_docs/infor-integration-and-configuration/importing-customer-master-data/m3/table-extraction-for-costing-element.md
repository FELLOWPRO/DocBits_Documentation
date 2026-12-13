# Importar elementos de costo de M3 para la extracción de tablas

Si DocBits muestra **«Costing elements are not properly configured»** al abrir un documento, pida a un administrador que compruebe tanto los datos importados de elementos de costo como el ajuste de extracción de tablas. Esta guía muestra dónde preparar los datos y dónde comprobarlos en DocBits.

## 1. Preparar la exportación de M3

1. En su entorno M3, abra **PPS280** y seleccione las filas de elementos de costo que necesita su organización. Los menús y las filas disponibles dependen de su tenant de M3 y de sus permisos.
2. Si su pantalla de M3 ofrece **Tools → Export to Excel**, exporte las filas seleccionadas o todas las filas necesarias. Compruebe el alcance antes de exportar: el cuadro de diálogo histórico que se muestra a continuación tiene un número máximo de filas.
3. Conserve la exportación original. Trabaje con una copia para poder comprobar cada columna asignada con su origen en M3.

<figure><img src="../../../.gitbook/assets/image (431).png" alt="Ejemplo histórico de M3 PPS280 con el menú Tools abierto para una exportación a Excel"><figcaption><p>Ejemplo histórico de M3: localice la acción de exportación en su propio tenant.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (432).png" alt="Cuadro de diálogo histórico de M3 Export to Excel con filas seleccionadas, todas las filas y opciones de formato de datos"><figcaption><p>Ejemplo histórico de M3: elija las filas y el formato de forma deliberada.</p></figcaption></figure>

## 2. Preparar un CSV para DocBits

Asigne la exportación a estos nombres de columna antes de guardarla como CSV. Compruebe con su administrador de M3 el significado de cada columna de origen; las posiciones de las letras en una exportación de Excel no son una interfaz estable.

| Columna de DocBits | Valor que debe comprobarse en la exportación de M3 |
| --- | --- |
| `costing_element` | Código del elemento de costo |
| `description` | Nombre legible del elemento |
| `charge_operator` | Operador del cargo |
| `charge_type` | Tipo de cargo |
| `distribution_method` | Método de distribución |
| `distribution_type` | Tipo de distribución |
| `charge_sequence_number` | Número de secuencia, cuando lo proporcione su configuración |

Elimine del CSV las columnas que no correspondan. Revise algunas filas, incluidos caracteres especiales y valores vacíos, antes de importar. La captura siguiente es un **ejemplo antiguo de hoja de cálculo de M3**, no una plantilla de importación de DocBits.

<figure><img src="../../../.gitbook/assets/image (106).png" alt="Hoja de cálculo histórica de M3 con códigos y nombres de elementos de costo y columnas de origen adicionales antes de la asignación"><figcaption><p>Utilice la hoja de cálculo solo para identificar los datos de origen; asigne sus columnas según su significado.</p></figcaption></figure>

## 3. Importar en DocBits

1. Abra **Settings → Document Processing → Lookup Master Data**.
2. En **Imported**, seleccione el botón **más**. Se abre **Upload CSV**.
3. Introduzca `costing_element` como **Data Type** y seleccione su CSV en **File**.
4. Establezca **Delimiter** con el separador que utiliza su archivo. Es posible que el cuadro de diálogo actual muestre inicialmente `;`; no dé por hecho que el archivo usa una coma.
5. Revise **On Conflict**, **Replace All** y **Auto Generate Id** con su administrador antes de cargar. Estas opciones pueden modificar los datos importados existentes. **Cancel** cierra el cuadro de diálogo sin importar; **Upload** inicia la importación una vez comprobados el CSV y las opciones.
6. Tras la importación, abra la nueva entrada en **Imported** y confirme que se ven los códigos y las descripciones de elementos de costo esperados.

<figure><img src="../../../.gitbook/assets/dbdc160-lookup-master-data-en.png" alt="Pantalla actual de DocBits Lookup Master Data en inglés con el grupo Imported y su botón más"><figcaption><p><em>Imagen · inglés</em> — El botón más junto a Imported abre el cuadro de diálogo de carga de CSV.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc160-upload-csv-en.png" alt="Cuadro de diálogo actual Upload CSV en inglés con Data Type, File, Delimiter, On Conflict, Replace All y Auto Generate Id"><figcaption><p><em>Imagen · inglés</em> — Haga coincidir el delimitador con su archivo y revise las opciones de reemplazo antes de cargar.</p></figcaption></figure>

## 4. Comprobar el ajuste de extracción

Abra **Settings → Document Processing → Classification and Extraction → Extraction** y localice **Table extraction for costing element**. Compruebe que el ajuste está configurado para el tipo de documento que está probando. A continuación, vuelva a abrir un documento adecuado y confirme que el error de configuración original ha desaparecido. Si persiste, facilite a su administrador el tipo de documento, el código del elemento de costo y el texto exacto del error.

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207.png" alt="Pantalla actual de DocBits Classification and Extraction, sección Extraction, con el ajuste Table extraction for costing element"><figcaption><p>El ajuste se encuentra en la sección Extraction de Classification and Extraction.</p></figcaption></figure>

Las capturas de Sandbox de los cuadros de diálogo Lookup Master Data y Upload CSV muestran los controles actuales en la organización sintética **DocBits Documentation Test A**. Durante la preparación de esta guía no se cargó ninguna exportación de M3 ni ningún CSV, por lo que el resultado de la importación debe comprobarse en su propio entorno.

**Guías relacionadas** · [M3](README.md) · [Asignación de campos](../field-mappings.md)
