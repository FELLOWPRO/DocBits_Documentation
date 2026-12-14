# Servicio · Reclamación

**¿El nuevo defecto tiene la misma causa que el último?**

**Responsable** · Dirección de servicio

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Tickets de incidencia, notas de versión, informes de uso

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Serie de producto y versión

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Casos con solución documentada en la primera conversación

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-flow.png" alt="Secuencia · Servicio · Reclamación"><figcaption><p>Secuencia · Servicio · Reclamación</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB04-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB04-01.pdf | Ticket de avería F1 |
| CB04-02.pdf | Informe de intervención F2 |
| CB04-03.pdf | Plan de pruebas F3 |
| CB04-04.xlsx | Registro de equipos |
| CB04-05.docx | Convenio de servicio |
| CB04-06.csv | Nota de versión |
| CB04-07.pdf | Historial de soporte |
| CB04-08.png | Formulario de diagnóstico |
| CB04-09.md | Nota de mantenimiento |
| CB04-10.docx | Traspaso |
| CB04-11.pdf | Nota sin verificar |
| CB04-12.pdf | Consulta pendiente |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿El nuevo defecto tiene la misma causa que el último? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-files.png" alt="Inicio rápido en el chat · ¿El nuevo defecto tiene la misma causa que el último?"><figcaption><p>Inicio rápido en el chat · ¿El nuevo defecto tiene la misma causa que el último?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB04 · Servicio** · Archivos 01 a 10

**CB04 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-kb.png" alt="CB04 · Servicio"><figcaption><p>CB04 · Servicio</p></figcaption></figure>

Antes de la primera carga seleccione RAG Search y Wiki Search. Active la creación automática de páginas, si está disponible. Aplique los siguientes ajustes. Guarde ambas colecciones y cargue los archivos por separado. Espere hasta que el procesamiento esté completo.

## 5. Búsqueda y segmentación

| Búsqueda y segmentación | Regla de revisión |
| --- | --- |
| Knowledge Base Type, RAG Search y Wiki Search | Utilice documentos como fuente. RAG busca pasajes de texto para su pregunta. El wiki resume temas en páginas enlazadas. Verifique en el original qué afirmación es válida. |
| Extraction Granularity y Document kind | Comience con Standard para los documentos mixtos. Pruebe una extracción de wiki más completa si faltan variantes. En las tablas revise las columnas y en los escaneos el texto reconocido. |
| Chunking Strategy | Comience con la segmentación automática. Revise en la vista previa si el identificador y la condición van juntos. Si falta la relación, pruebe una segmentación por encabezados y mayor solapamiento. |
| AI Question Generation | Comience sin esta opción. Pruébelo con términos de búsqueda distintos usando las mismas preguntas. Alarga el procesamiento. |
| Automatic Tagging | Cree primero las etiquetas necesarias. La función automática elige entre etiquetas existentes y requiere otra llamada al modelo. Revise la selección en un borrador. |
| Auto-generate knowledge base description | Deje la opción desactivada para la prueba. La descripción propia define los límites de la colección. Con cambios en curso puede comparar la descripción automática con los perfiles de los documentos. |
| Table Metadata Instructions | Una fila designa un proceso. Los identificadores son texto. Los valores vacíos son desconocidos. Comparar solo con referencia idéntica y la misma unidad. |

**Knowledge Base Description** · CB04 · Servicio · Reclamación. ¿El nuevo defecto tiene la misma causa que el último? Identificación del caso · Serie de producto y versión.

**Wiki Extraction Focus** · ¿El nuevo defecto tiene la misma causa que el último? Contrasta la sospecha de rotura de cable con la versión correspondiente. Nombra el ensayo faltante.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-wiki.png" alt="Wiki Extraction Focus · Serie de producto y versión"><figcaption><p>Wiki Extraction Focus · Serie de producto y versión</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿El nuevo defecto tiene la misma causa que el último?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**M4 → informa de → E7**

```text
El equipo M4 muestra E7 tras el arranque. Está instalada la versión 3.2. Un reinicio no eliminó el mensaje.
En el equipo anterior M4 con versión 3.1 apareció E7 tras una rotura de cable. Tras la sustitución, el mensaje desapareció.
Para M4 con versión 3.2 se prevé una prueba propia. La estación de prueba está reservada. Aún no hay acta de pruebas.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Serie de producto y versión.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-extract.png" alt="Extraer información propia · Serie de producto y versión"><figcaption><p>Extraer información propia · Serie de producto y versión</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB04 A · Fuente de datos

```text
CB04 A · Reclamación
Compare síntomas, serie de producto y estado de software. Trate las similitudes como pistas.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB04 · Servicio
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-A.png" alt="CB04 A · Fuente de datos · Servicio"><figcaption><p>CB04 A · Fuente de datos · Servicio</p></figcaption></figure>

### CB04 B · Regla de revisión

```text
CB04 B · Reclamación
Compruebe qué medidas se documentaron para exactamente este estado y si el defecto volvió.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB04 · Servicio
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-B.png" alt="CB04 B · Regla de revisión · Servicio"><figcaption><p>CB04 B · Regla de revisión · Servicio</p></figcaption></figure>

### CB04 C · Contraprueba

```text
CB04 C · Reclamación
Contrasta la sospecha de rotura de cable con la versión correspondiente. Nombra el ensayo faltante. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB04 · Servicio   @CB04 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-C.png" alt="CB04 C · Contraprueba · Servicio"><figcaption><p>CB04 C · Contraprueba · Servicio</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿El nuevo defecto tiene la misma causa que el último?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
El ticket F1 informa de E7 en el modelo M4 con versión 3.2. El informe F2 describe E7 en M4 con versión 3.1 tras un corte de cable. Falta una prueba para 3.2.
Agente A · Compare síntomas, serie de producto y estado de software. Trate las similitudes como pistas.
Agente B · Compruebe qué medidas se documentaron para exactamente este estado y si el defecto volvió.
Espere a ambos. Conecte los resultados mediante Serie de producto y versión. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-4.png" alt="En el chat antes de enviar · Reclamación"><figcaption><p>En el chat antes de enviar · Reclamación</p></figcaption></figure>

### CB04 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB04 D · Reclamación
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Serie de producto y versión. CB04 A, CB04 B, CB04 C. ¿El nuevo defecto tiene la misma causa que el último?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB04 · Servicio   @CB04 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-D.png" alt="Agente principal · Serie de producto y versión"><figcaption><p>Agente principal · Serie de producto y versión</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB04 D · Clasifica las nuevas notificaciones E7 por versión. Lista las causas sin verificar por separado. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB04-task.png" alt="Revisión periódica · Servicio"><figcaption><p>Revisión periódica · Servicio</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿En qué versión aparece el nuevo error? | CB04-01.pdf · El equipo M4 muestra E7 tras el arranque. Está instalada la versión 3.2. Un reinicio no eliminó el mensaje. |
| 2. ¿Qué causa se encontró en el equipo anterior? | CB04-02.pdf · En el equipo anterior M4 con versión 3.1 apareció E7 tras una rotura de cable. Tras la sustitución, el mensaje desapareció. |
| 3. ¿Qué prueba falta para la nueva versión? | CB04-03.pdf · Para M4 con versión 3.2 se prevé una prueba propia. La estación de prueba está reservada. Aún no hay acta de pruebas. |
| 4. ¿Qué número de serie tiene el equipo actual? | CB04-04.xlsx · M4 en la ubicación Este lleva el número de serie 430. El equipo anterior llevaba el número 419. |
| 5. ¿Qué datos recibe la dirección técnica? | CB04-05.docx · Ante averías repetidas, la dirección técnica recibe los números de caso y los estados de versión de ambos equipos. |
| 6. ¿Qué cambió en el arranque? | CB04-06.csv · Desde la versión 3.2 la autocomprobación se activa antes durante el arranque. La descripción de E7 sigue siendo la misma. |
| 7. ¿Cuántas veces apareció el mensaje en un turno? | CB04-07.pdf · La clienta comunicó la avería a las 10. El mensaje apareció tres veces dentro de un turno. |
| 8. ¿Qué falta además del estado de versión conocido? | CB04-08.png · Para el análisis se necesitan el registro de arranque y el estado de versión. El estado de versión ya se ha registrado. |
| 9. ¿Qué componente se renovó en abril? | CB04-09.md · El equipo 430 recibió en abril un nuevo panel de mando. No se registra ninguna sustitución del cable. |
| 10. ¿Qué pregunta primero el servicio técnico con E7? | CB04-10.docx · Con E7 preguntar siempre por el número de versión. En el pasado, códigos de error iguales tenían causas distintas. |
| 11. ¿Qué causa se confirmó en el equipo actual? | No respaldado en los materiales del ejercicio. |
| 12. ¿En qué día quedó definitivamente resuelta la avería actual? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB04-02.pdf · Informe de intervención F2

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB04-11.pdf · Nota sin verificar · Suposición del servicio de guardia. Probablemente sea de nuevo una rotura de cable. El equipo aún no se ha examinado.

**Desviación o evidencia faltante** · CB04-12.pdf · Consulta pendiente · Rogamos añadir el próximo resultado de prueba al ticket. Después se decidirá sobre el seguimiento del caso.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

El ticket F1 informa de E7 en el modelo M4 con versión 3.2. El informe F2 describe E7 en M4 con versión 3.1 tras un corte de cable. Falta una prueba para 3.2.

El código de error coincide. Para la versión más reciente la causa sigue abierta. Servicio solicita el acta de ensayo.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Dirección de servicio

**Identificación del caso** · Serie de producto y versión

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Casos con solución documentada en la primera conversación

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
