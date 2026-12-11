# Solución de problemas

La mayoría de los problemas se resuelven con **Rebuild Document** (procesar de nuevo el documento) o con una pregunta más precisa. Las tablas enumeran solo los casos que observamos en nuestras pruebas. Para saber cómo llegar a cada función, consulta [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md).

## Documentos y procesamiento

| Síntoma | Causa (breve) | Acción |
| --- | --- | --- |
| El documento muestra **May be stuck**; la cronología dice «No progress for N minutes» | El procesamiento no ha notificado nada desde hace mucho tiempo. | Abre el documento, abre su canal de procesamiento, elige **Stop parsing** y después **Rebuild Document**. Si no haces nada, el sistema pone el documento en Failed por sí mismo pasado un tiempo. |
| El documento muestra **Failed** con «task stuck in processing…» | Un bloqueo se terminó automáticamente. | **Rebuild Document**. Si sigue igual, comunica el nombre del documento al soporte. |
| Un PDF escaneado no tiene texto tras el procesamiento, o muestra Failed y el mensaje menciona el reconocimiento de texto | No se pudo acceder al reconocimiento de texto, o la imagen cubre solo parte de la página y esta se trata como página de texto. | **Rebuild Document** un poco más tarde. Crea los escaneos a página completa siempre que sea posible. Si persiste, ponte en contacto con tu administrador. |
| Un archivo dañado muestra **Failed** | El archivo no se puede leer. En archivos de Word dañados puede tardar hasta unos 3 minutos en aparecer Failed. | Abre el archivo en su programa original, guárdalo de nuevo y vuelve a cargarlo. |
| Se rechaza la carga | No se aceptan archivos de correo electrónico (.eml), archivos XML, archivos vacíos ni un archivo que ya está en la base de conocimiento. La importación por dirección web está desactivada. | Convierte el archivo a un formato admitido, por ejemplo PDF. Si es un duplicado, el documento existente permanece sin cambios. |
| La carga se detiene con **Storage quota exceeded** | Se ha alcanzado la cuota de almacenamiento de tu organización. | Elimina los documentos que ya no necesites; se libera el espacio. Para obtener más espacio, ponte en contacto con tu administrador. Un documento escrito con **Online Edit** también puede acabar en Failed más tarde cuando se alcanza la cuota. |
| No se puede cargar una foto, **Upload and parse** está en gris | En versiones de prueba anteriores, el procesamiento de imágenes («Multimodal») tenía que estar activado y un modelo elegido para poder cargar fotos en pantalla. No lo hemos vuelto a comprobar en la versión actual. | Activa el procesamiento de imágenes y elige un modelo (administrador). Si el botón sigue en gris, ponte en contacto con el soporte. |
| Tras **Save and Close** en los ajustes de la base de conocimiento, los valores son erróneos | En nuestras pruebas, guardar el tamaño de sección no funcionó de forma fiable; los ajustes existentes podían restablecerse. No lo hemos vuelto a comprobar en la versión actual. | Comprueba los valores después de guardar y no los cambies sin necesidad. Ver y cerrar sin guardar es inofensivo. |
| Un documento de Excel se puede buscar pero no tiene descripción breve | La descripción automática de los documentos de tabla a veces falla. El contenido se lee igualmente. | No hace falta ninguna acción, las preguntas funcionan. Introduce una descripción a mano si quieres una. |

## Preguntas y respuestas

| Síntoma | Causa (breve) | Acción |
| --- | --- | --- |
| La respuesta es «no está en los documentos» aunque conoces el documento | El documento todavía no está en Completed, se eliminó o el número de tu pregunta difiere. El asistente no confunde números parecidos. | Comprueba el estado, copia el número exactamente del documento y vuelve a preguntar. |
| La respuesta dice que **no puede verificar** un número o un nombre impreso en el documento | El documento se indexó de forma incompleta, o la pregunta buscó en todas las bases de conocimiento en lugar de en la que contiene el documento. | Selecciona la base de conocimiento con **@**, elige después **Rebuild Document** y vuelve a preguntar. Consulta [Bases de conocimiento: qué se lee y cómo preguntar](knowledge-bases-and-search.md). |
| Una pregunta de vigencia («¿Sigue vigente …?») acaba en «To be clarified» o «Not unambiguous» en lugar de Sí o No | El documento indica una fecha de validez caducada pero lleva él mismo la nota «valid». La respuesta se matiza entonces. | Añade: **«Responde con sí o no e indica la fecha de validez.»** Con esta formulación, el asistente dio un No claro con la fecha en los casos que comprobamos. |
| Una respuesta no tiene ninguna referencia de fuente en la que se pueda hacer clic | En casos individuales poco frecuentes el valor era correcto pero faltaba la referencia. | Vuelve a preguntar o añade «Nombra la fuente.» Comprueba siempre el valor en el documento. |
| El número de página de un documento largo está desplazado en una unidad | En una ejecución de prueba la respuesta dijo página 8; el pasaje estaba en la página 7. | Abre siempre la vista previa y confirma allí la página. |
| Una pregunta sobre una foto queda sin respuesta, o la galería está vacía («No caption») | Las fotos cargadas por sí solas se leen mediante reconocimiento de texto: pregunta por el **texto** de la foto, no por lo que muestra la imagen. La galería muestra solo las imágenes incrustadas en documentos y las descripciones están actualmente vacías. | Pregunta por valores escritos en la foto, por ejemplo números, clases o cantidades. Para la galería, el procesamiento de imágenes de la base de conocimiento debe estar activado. |
| Excel como fuente se abre, pero la fila no aparece resaltada | La vista previa no puede saltar a una fila de las tablas. | El archivo se abre; busca allí el valor indicado. |
| Una respuesta tarda más | En nuestras pruebas, las respuestas tardaron de media entre 6 y 9 segundos, algunas hasta 25 segundos; las preguntas sobre contradicciones tardaron más. | Espera, no vuelvas a enviar la pregunta. |

## Plantilla sectorial y permisos

| Síntoma | Causa (breve) | Acción |
| --- | --- | --- |
| Falta la pestaña **Organisation** con **Plantillas de la industria** en Ajustes | No eres administrador. Solo los administradores ven la pestaña. | Pide a tu administrador que active la plantilla. |
| La plantilla está activada, pero faltan los agentes en Chat | Has iniciado sesión en otra organización, o la plantilla se desactivó con **Switch off**. Las plantillas se aplican por organización; los agentes desaparecen al desactivarlas, los documentos se conservan. | Comprueba la organización en la parte superior derecha y que la tarjeta de **Plantillas de la industria** muestre «On». |
| No se ofrecen cargar, editar, eliminar ni descargar | Tu rol es Viewer. | Pide a tu administrador que cambie tu rol a Contributor. |

## Funcionamiento

| Síntoma | Causa (breve) | Acción |
| --- | --- | --- |
| No se puede mover una carpeta; el mensaje aparece en chino | La carpeta de destino está dentro de la carpeta que se mueve. El mensaje todavía no está traducido. | Elige una carpeta de destino fuera de la carpeta que se mueve. Otros mensajes, por ejemplo al cancelar el procesamiento, tampoco están todavía traducidos en parte. |
| Aparece un error al guardar los metadatos | Se admiten como máximo 20 campos por documento. | Elimina los campos que no necesites. |
| Aparece «Chunk was modified by another user» al editar una sección | Una segunda persona modificó la misma sección. | Recarga la página y vuelve a hacer el cambio. |
| Un diagrama Mermaid de un documento Markdown aparece como una línea de texto | Los diagramas en Markdown no se dibujan. | Guarda también la información como texto o tabla. |
| La copia de una base de conocimiento no se distingue del original | La copia tiene el mismo nombre. | Cambia el nombre de la copia. |

## Notas preventivas

Estos casos no se dieron en nuestras pruebas:

* **Un documento permanece mucho tiempo en «In queue».** En importaciones grandes, los documentos esperan su turno. Espera unos minutos; si aparece **May be stuck**, procede como se indica más arriba.
* **Los números de las tablas de PDF parecen incorrectos.** Comprueba el valor en la vista previa (consulta [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md#pdf-tables)).
* **La respuesta está en el idioma equivocado.** En todas las pruebas la respuesta siguió el idioma de la pregunta, incluso con documentos en otro idioma. Esto no está garantizado. Si hace falta, indica en la pregunta en qué idioma quieres la respuesta.
* **Falta la entrada de menú Company Brain.** El módulo debe estar activado para tu organización. Ponte en contacto con tu administrador.
