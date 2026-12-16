# Pasos y bloques prefabricados

Esta página explica cómo construir una plantilla en el editor ([Plantillas](templates.md)): los grupos de pasos, la
configuración **Advanced** de un paso, los bloques prefabricados y cómo una prueba pasa valores de un paso al siguiente.

## Añadir un paso

En el editor de plantillas, selecciona **+ Add step**. El menú **What should happen next?** enumera los pasos. Los cinco
pasos básicos son **Open page**, **Click**, **Enter something**, **Wait until something is visible** y **Check**.
Cuatro **grupos** contienen los pasos más especializados. Selecciona un grupo para ver sus pasos:

| Grupo | Pasos |
|---|---|
| **Table** | **Check table row**, **Click table row**, **Check count**. Para listas como la lista de documentos del dashboard. |
| **Page** | **Check page address**, **Reload page** (véase [Recargar y reanudar](reload-and-resume.md)), **Hover over element**. |
| **Document** | **Wait for document status**: espera hasta que un documento alcanza un estado, por ejemplo *Ready for validation*. |
| **Values** | **Remember value**: conserva un texto de la página para pasos posteriores. |

**Ready-made blocks** añade varios pasos a la vez (véase más abajo). **More …** ofrece más pasos: seleccionar una opción, subir un archivo, pulsar una tecla,
cambiar un interruptor y tomar una captura de pantalla (el runner en el navegador omite los pasos de captura de pantalla).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Add step menu with the groups Table, Page, Document and Values; the group Page is open</p></figcaption></figure>

Para apuntar un paso a un elemento de la página, selecciónalo en la lista o usa **Pick in app**
([Elegir un elemento en la aplicación](pick-in-app.md)).

## Configuración **Advanced** de un paso

Cada paso tiene una línea **Advanced**. Selecciónala para abrir la configuración de ese paso. La línea contraída muestra lo que
cambiaste, por ejemplo *Advanced · 120 s* o *Advanced · Cleanup*.

| Ajuste | Significado |
|---|---|
| **Time limit (seconds)** | Cuánto puede durar el paso, hasta 120 segundos. Déjalo vacío para el valor predeterminado de 30 segundos. Los pasos que esperan a un documento tienen su propio límite, más largo. |
| **Retries** | Con qué frecuencia DocBits repite el paso si falla (0 a 3). |
| **Optional step (failure does not fail the test)** | Si el paso falla, el registro lo muestra como omitido con su error y la prueba continúa. |
| **Continue on failure** | Solo en pasos **Check**: la prueba continúa tras una comprobación fallida y falla al final. A diferencia de un paso opcional, el fallo sigue visible como una desviación de la ejecución. |
| **Section** | **Prepare**, **Check** o **Cleanup**. **Check** es el valor predeterminado. |

Los pasos **Prepare** preparan la prueba. Los pasos **Check** son la prueba en sí. Los pasos **Cleanup** eliminan lo que la prueba dejó
atrás, por ejemplo un documento que ha subido. **Los pasos de limpieza se ejecutan aunque la prueba haya fallado** o haya agotado el tiempo, y
un paso de limpieza fallido nunca cambia el resultado de la prueba. Deben ser los últimos pasos de la plantilla; el editor informa de un error si a
un paso de limpieza le sigue un paso normal. No se ejecutan si detienes la prueba o cierras la pestaña.
Una plantilla con pasos de limpieza se guarda como esquema 1.3 (véase [Para desarrolladores](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected</p></figcaption></figure>

**Continue on failure** solo se ofrece en pasos **Check**, por ejemplo **Check field**. Con él, una comprobación
fallida no detiene ni la prueba ni el siguiente archivo de una plantilla de regresión: el registro anota el valor fallido y
la prueba termina como fallida. Déjalo desactivado cuando una comprobación fallida deba detener la prueba en ese paso.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>Advanced settings of a <strong>Wait for document status</strong> step with <strong>Continue on failure</strong>.</p></figcaption></figure>

## Bloques prefabricados

Selecciona **+ Add step** y luego **Ready-made blocks**. Un bloque añade los pasos de una secuencia común junto con los
parámetros que necesita. Puedes cambiar cada paso después.

| Bloque | Qué añade |
|---|---|
| **Upload a document** | Abre el dashboard, abre el diálogo de carga, selecciona el archivo de prueba y confirma. |
| **Check a document field** | Abre un documento y compara un campo con un valor esperado. |
| **Check export status** | Abre un documento y compara su estado. |
| **Upload document and wait until processed** | Sube el archivo de prueba, recuerda el documento nuevo y espera a su estado. |
| **Find row in table** | Comprueba que existe una fila de la lista del dashboard con un número de factura dado y la abre. |
| **Remember value** | Recuerda un texto de la página para pasos posteriores. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Ready-made blocks in the Add step menu</p></figcaption></figure>

### Upload document and wait until processed

Usa este bloque cuando un paso posterior necesite el documento que la prueba acaba de subir. Reconoce el documento nuevo
por sí mismo, no por la fila superior de la lista, de modo que nunca se elige un documento antiguo por error. Después lee
`document_id` de **Field value → Validation header**, lo recuerda para la comprobación de estado y espera hasta que el
documento alcanza el estado esperado (predeterminado *Ready for validation*, hasta 10 minutos; se detiene de inmediato si el
documento obtiene el estado *Error*).
Añade los valores de entrada **fixture** (el archivo de prueba) y **expected_status**, y eleva el tiempo de toda la prueba a al menos 15 minutos.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Steps of the block Upload document and wait until processed</p></figcaption></figure>

{% hint style="info" %}
**Adónde van las cargas:** si tu organización tiene suborganizaciones y el dashboard las muestra todas, el diálogo de carga
normalmente pregunta a qué suborganización pertenece el documento. Una prueba no puede responder esa pregunta. Mientras una
prueba se ejecuta en la pestaña, la carga va a la **primera suborganización que ofrece el diálogo**, sin preguntar.
Fuera de una prueba no cambia nada. Para subir a una suborganización concreta, inicia la prueba desde la vista de
esa suborganización.
{% endhint %}

### Find row in table

El bloque comprueba que la lista del dashboard tiene una fila con el número de factura dado (el valor de entrada **row_value**)
y la abre. Para buscar por otra columna, cambia la columna y el valor en el paso. Ambos pasos pertenecen al
grupo **Table**; **Check count** cuenta filas o cualquier otro elemento.

## Recordar un valor y usarlo después

Una prueba a menudo necesita un valor que solo existe mientras se ejecuta, por ejemplo el ID de un documento que acaba de subir.

1. Añade **Remember value** (grupo **Values**). Elige de dónde viene el valor: un texto de la página, la dirección de la
   página (una parte de la ruta o un parámetro de consulta) o una celda de una fila de tabla. Escribe un nombre en **Remember as**,
   por ejemplo `document_id`. Activa **Treat as secret (never shown)** para valores que no deben aparecer en ningún lugar.
2. En un paso posterior, elige el valor recordado en lugar de escribir uno. El paso muestra un chip como
   *document_id · remembered*. En el JSON de la plantilla se escribe `{{vars.document_id}}`.

Se pueden usar dos tipos de valores en un paso:

| Tipo | Se escribe como | Viene de | Ejemplo |
|---|---|---|---|
| **Input** | `{{params.name}}` | La [entrada](inputs.md) guardada: es la misma para cada ejecución de esa entrada. Créala con el botón de parámetro junto a un valor. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Un paso **Remember value** anterior de la misma ejecución. | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value stores the document ID; the next step waits for that document</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value.png" alt="A step that uses the input value fixture"><figcaption><p>A step that uses the input value fixture</p></figcaption></figure>

Un valor recordado existe solo para la ejecución actual y nunca se guarda en la plantilla ni en el registro. Los valores
recordados sobreviven a una [recarga de página](reload-and-resume.md) dentro de la prueba, salvo que estén marcados como secretos.
