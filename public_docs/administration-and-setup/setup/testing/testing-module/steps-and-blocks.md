# Pasos y bloques prefabricados

Esta página explica cómo construir una plantilla en el editor ([Plantillas](templates.md)): los grupos de pasos, la
configuración avanzada de un paso, los bloques prefabricados y cómo una prueba pasa valores de un paso al siguiente.

## Añadir un paso

En el editor de plantillas, selecciona **+ Agregar paso**. El menú **¿Qué debería suceder a continuación?** enumera los pasos. Los cinco
pasos básicos son **Abrir página**, **Hacer clic**, **Introduce algo**, **Espera hasta que algo sea visible** y **Verificar**.
Cuatro **grupos** contienen los pasos más especializados. Selecciona un grupo para ver sus pasos:

| Grupo | Pasos |
|---|---|
| **Tabla** | **Verificar fila de la tabla**, **Hacer clic en la fila de la tabla**, **Verificar cantidad**. Para listas como la lista de documentos del dashboard. |
| **Página** | **Verificar dirección de la página**, **Recargar página** (véase [Recargar y reanudar](reload-and-resume.md)), **Pasar el cursor sobre el elemento**. |
| **Documento** | **Esperar el estado del documento**: espera hasta que un documento alcanza un estado, por ejemplo *Listo para la validación*. |
| **Valores** | **Memorizar valor**: conserva un texto de la página para pasos posteriores. |

La opción **Bloques prefabricados** añade varios pasos a la vez (véase más abajo). **Más …** ofrece más pasos: seleccionar una opción, subir un archivo, pulsar una tecla,
cambiar un interruptor y tomar una captura de pantalla (el runner en el navegador omite los pasos de captura de pantalla).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups-es.png" alt="Menú Agregar paso con el grupo Página desplegado"><figcaption><p>En «Página» puedes verificar la dirección, recargar la página o pasar el cursor sobre un elemento.</p></figcaption></figure>

Para apuntar un paso a un elemento de la página, selecciónalo en la lista o usa **Pick in app**
([Elegir un elemento en la aplicación](pick-in-app.md)).

## Configuración **Advanced** de un paso

Cada paso tiene una línea **Avanzado**. Selecciónala para abrir la configuración de ese paso. La línea contraída muestra lo que
cambiaste, por ejemplo *Avanzado · 120 s* o *Avanzado · Limpieza*.

| Ajuste | Significado |
|---|---|
| **Límite de tiempo (segundos)** | Cuánto puede durar el paso, hasta 120 segundos. Déjalo vacío para el valor predeterminado de 30 segundos. Los pasos que esperan a un documento tienen su propio límite, más largo. |
| **Reintentos** | Con qué frecuencia DocBits repite el paso si falla (0 a 3). |
| **Paso opcional (un fallo no hace fallar la prueba)** | Si el paso falla, el registro lo muestra como omitido con su error y la prueba continúa. |
| **Continue on failure** | Solo en pasos **Comprobación**: la prueba continúa tras una comprobación fallida y falla al final. A diferencia de un paso opcional, el fallo sigue visible como una desviación de la ejecución. |
| **Sección** | **Preparación**, **Comprobación** o **Limpieza**. **Comprobación** es el valor predeterminado. |

En **Preparación**, configura el entorno. En **Comprobación**, ejecuta la prueba. Los pasos de **Limpieza** eliminan lo que la prueba dejó
atrás, por ejemplo un documento que ha subido. **Los pasos de limpieza se ejecutan aunque la prueba haya fallado** o haya agotado el tiempo, y
un paso de limpieza fallido nunca cambia el resultado de la prueba. Deben ser los últimos pasos de la plantilla; el editor informa de un error si a
un paso de limpieza le sigue un paso normal. No se ejecutan si detienes la prueba o cierras la pestaña.
Una plantilla con pasos de limpieza se guarda como esquema 1.3 (véase [Para desarrolladores](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step-es.png" alt="Opciones avanzadas de un paso con la sección Limpieza seleccionada"><figcaption><p>Los pasos de limpieza se ejecutan incluso si la prueba falla.</p></figcaption></figure>

**Continue on failure** solo se ofrece en pasos **Comprobación**, por ejemplo **Check field**. Con él, una comprobación
fallida no detiene ni la prueba ni el siguiente archivo de una plantilla de regresión: el registro anota el valor fallido y
la prueba termina como fallida. Déjalo desactivado cuando una comprobación fallida deba detener la prueba en ese paso.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Opciones de espera del estado de un documento con un límite de 600 segundos"><figcaption><p>La captura en inglés muestra la opción <strong>Continue on failure</strong> para continuar tras un fallo.</p></figcaption></figure>

## Bloques prefabricados

Selecciona **+ Agregar paso** y luego **Bloques prefabricados**. Un bloque añade los pasos de una secuencia común junto con los
parámetros que necesita. Puedes cambiar cada paso después.

| Bloque | Qué añade |
|---|---|
| **Subir un documento** | Abre el dashboard, abre el diálogo de carga, selecciona el archivo de prueba y confirma. |
| **Verifique un campo del documento** | Abre un documento y compara un campo con un valor esperado. |
| **Comprobar el estado de exportación** | Abre un documento y compara su estado. |
| **Subir el documento y esperar a que se procese** | Sube el archivo de prueba, recuerda el documento nuevo y espera a su estado. |
| **Buscar fila en la tabla** | Comprueba que existe una fila de la lista del dashboard con un número de factura dado y la abre. |
| **Memorizar valor** | Recuerda un texto de la página para pasos posteriores. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks-es.png" alt="Bloques prefabricados disponibles en el editor de pruebas"><figcaption><p>Selecciona un bloque para insertar varios pasos a la vez. Por ejemplo, puedes subir un documento y esperar a que se procese.</p></figcaption></figure>

### Upload document and wait until processed

Usa este bloque cuando un paso posterior necesite el documento que la prueba acaba de subir. Reconoce el documento nuevo
por sí mismo, no por la fila superior de la lista, de modo que nunca se elige un documento antiguo por error. Después lee
`document_id` de **Field value → Validation header**, lo recuerda para la comprobación de estado y espera hasta que el
documento alcanza el estado esperado (predeterminado *Listo para la validación*, hasta 10 minutos; se detiene de inmediato si el
documento obtiene el estado *Error*).
Añade los valores de entrada **fixture** (el archivo de prueba) y **expected_status**, y eleva el tiempo de toda la prueba a al menos 15 minutos.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Bloque de carga y espera que lee document_id en la cabecera de validación"><figcaption><p>La captura en inglés muestra los pasos para subir un documento y esperar a que se procese.</p></figcaption></figure>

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
grupo **Tabla**; **Verificar cantidad** cuenta filas o cualquier otro elemento.

## Recordar un valor y usarlo después

Una prueba a menudo necesita un valor que solo existe mientras se ejecuta, por ejemplo el ID de un documento que acaba de subir.

1. Añade **Memorizar valor** (grupo **Valores**). Elige de dónde viene el valor: un texto de la página, la dirección de la
   página (una parte de la ruta o un parámetro de consulta) o una celda de una fila de tabla. Escribe un nombre en **Memorizar como**,
   por ejemplo `document_id`. Activa **Tratar como secreto (nunca se muestra)** para valores que no deben aparecer en ningún lugar.
2. En un paso posterior, elige el valor recordado en lugar de escribir uno. El paso muestra un chip como
   *document_id · memorizado*. En el JSON de la plantilla se escribe `{{vars.document_id}}`.

Se pueden usar dos tipos de valores en un paso:

| Tipo | Se escribe como | Viene de | Ejemplo |
|---|---|---|---|
| **Input** | `{{params.name}}` | La [entrada](inputs.md) guardada: es la misma para cada ejecución de esa entrada. Créala con el botón de parámetro junto a un valor. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Un paso **Memorizar valor** anterior de la misma ejecución. | *document_id · memorizado* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait-es.png" alt="Dos pasos para memorizar el identificador de un documento y esperar a que esté listo para la validación"><figcaption><p>El primer paso guarda el identificador en document_id. El siguiente utiliza ese valor para comprobar el estado del mismo documento.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value-es.png" alt="Paso que sube un archivo de prueba usando el valor de entrada fixture"><figcaption><p>La entrada fixture permite elegir un archivo diferente en cada ejecución sin cambiar el paso.</p></figcaption></figure>

Un valor recordado existe solo para la ejecución actual y nunca se guarda en la plantilla ni en el registro. Los valores
recordados sobreviven a una [recarga de página](reload-and-resume.md) dentro de la prueba, salvo que estén marcados como secretos.
