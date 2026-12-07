# AI Model

## Descripción general

La opción **AI Model** permite definir qué modelo de IA se usa de forma predeterminada para la **extracción de campos** y la **extracción de tablas** durante el procesamiento de documentos.\
La elección del modelo afecta a la calidad de la extracción, al tiempo de procesamiento y al coste en tokens. Los costes dependen de las condiciones de su suscripción.

## Cómo acceder

1.  Vaya a **Settings** → **Document Processing** → **Classification and Extraction** → **General**

    <figure><img src="../../../../.gitbook/assets/site-complete-global-ai-model-options-es.png" alt="La sección Extraction de los ajustes de Classification and Extraction con el menú AI Model abierto"><figcaption><p>El menú <strong>AI Model</strong> en los ajustes de Extraction.</p></figcaption></figure>
2.  Despliegue **Extraction** y localice la opción **AI Model**.



## Opciones de modelo de IA

El menú actual ofrece **Full**, **Fast**, **Nexus**, **Nexus Flash**, **Auto** y **Auto Nexus**. Son nombres de niveles de producto, no nombres de modelos de proveedor. Las opciones disponibles, los modelos subyacentes y los costes por token pueden cambiar, así que consulte las condiciones de su suscripción para conocer los costes actuales.

| Opción | Cuándo usarla |
| --- | --- |
| **Full** | Diseños complejos en los que la calidad de la extracción es lo más importante; compruebe el tiempo de procesamiento y el coste. |
| **Fast** | Documentos del día a día en los que importa la velocidad; el nombre no es una garantía para todos los documentos. |
| **Nexus** | Nivel alternativo; compárelo con la misma muestra de documentos antes de cambiar. |
| **Nexus Flash** | Variante más rápida del nivel Nexus; compruebe tanto la calidad como la latencia en sus diseños. |
| **Auto** | DocBits selecciona un nivel automáticamente; compruebe los resultados y los costes. |
| **Auto Nexus** | Selección automática dentro de los niveles Nexus; compruebe los resultados y los costes. |

Las reglas exactas de selección de las opciones automáticas no se describen aquí. Antes de cambiar el modelo, ejecute la misma muestra de documentos representativos con cada candidato.

Cuando la plantilla de extracción actual no tiene anulación, su ajuste de modelo recurre a la configuración de la organización. Un valor específico de proveedor sin definir no significa de forma universal Fast. Compare una muestra fija antes de cambiar de modelo; un cambio de modelo por sí solo no garantiza la validación de campos, la conciliación con pedidos, la aprobación ni un export correcto.



## Tabla de asignación de modelos de IA

La **pantalla de validación** ofrece un punto de entrada para el modelo específico del proveedor. Su anulación se guarda para la organización y la plantilla de extracción actual (`tfidf_id`); no actualiza sin condiciones todas las plantillas ni los documentos históricos del mismo proveedor.\
\
Para más información, consulte la documentación correspondiente [aquí](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

La tabla de asignación resume las preferencias de extracción relacionadas con la plantilla. Las columnas varían según la versión del producto; use los encabezados actuales para revisar la asociación de proveedor, el modelo, las opciones de extracción y la información de auditoría:

* **Supplier ID** – El identificador único del proveedor
* **AI Model** – El nivel configurado para esta entrada de plantilla
* **Use Structured Extraction (AI)**, si aparece – La preferencia de extracción estructurada de esta entrada
* **E-Text** – Indica si la función E-Text está activada
* **Created By / Modified By / Created On / Modified On** – Quién estableció la entrada y cuándo
* **Action** – Contiene la opción de eliminar la entrada



### Eliminar entrada: quitar anulaciones de plantilla

Antes de que un administrador elimine una entrada, debe identificar su plantilla de extracción y todas las preferencias que contiene. Eliminar puede quitar varias anulaciones de la plantilla, no solo el ajuste de modelo:

1.  Haga clic en los tres puntos de la columna **Action**, junto a la entrada del proveedor, y seleccione **Delete**.


2.  Aparecerá un diálogo de confirmación: confirme que desea eliminar la entrada.



Tras la eliminación, el procesamiento posterior lee la configuración de organización aplicable y los valores de reserva de esta plantilla. Otras plantillas asociadas al mismo proveedor pueden conservar anulaciones independientes. La eliminación no reprocesa automáticamente documentos históricos.

## Ajustes y anulaciones

Structured Output es un ajuste independiente del nivel de modelo. Cámbielo en **More options** del documento; al confirmar se guarda la anulación y se reinicia ese documento. Los indicadores de la lista de ajustes son de solo lectura. Eliminar una entrada de preferencia puede quitar varias anulaciones a la vez. Consulte [Structured Output para tablas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
