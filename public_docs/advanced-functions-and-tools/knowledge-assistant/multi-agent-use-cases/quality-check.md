# Calidad · Desviación recurrente

**¿Se verificó la medida correctiva en el siguiente lote?**

**Responsable** · Dirección de calidad

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Actas de inspección, lista de medidas, informe de seguimiento

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Lote e ID de medida

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Medidas sin reverificación documentada

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-flow.png" alt="Secuencia · Calidad · Desviación recurrente"><figcaption><p>Secuencia · Calidad · Desviación recurrente</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB11-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB11-01.pdf | Informe de inspección Q1 |
| CB11-02.pdf | Acta de medidas Q2 |
| CB11-03.pdf | Informe posterior Q3 |
| CB11-04.xlsx | Registro de lotes |
| CB11-05.docx | Convenio de ensayo |
| CB11-06.csv | Plan de ensayo |
| CB11-07.pdf | Registro de mantenimiento |
| CB11-08.png | Lista de muestras |
| CB11-09.md | Nota de modificación |
| CB11-10.docx | Traspaso |
| CB11-11.pdf | Informe mensual sin revisar |
| CB11-12.pdf | Aprobación pendiente |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Se verificó la medida correctiva en el siguiente lote? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-files.png" alt="Inicio rápido en el chat · ¿Se verificó la medida correctiva en el siguiente lote?"><figcaption><p>Inicio rápido en el chat · ¿Se verificó la medida correctiva en el siguiente lote?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB11 · Calidad** · Archivos 01 a 10

**CB11 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-kb.png" alt="CB11 · Calidad"><figcaption><p>CB11 · Calidad</p></figcaption></figure>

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

**Knowledge Base Description** · CB11 · Calidad · Desviación recurrente. ¿Se verificó la medida correctiva en el siguiente lote? Identificación del caso · Lote e ID de medida.

**Wiki Extraction Focus** · ¿Se verificó la medida correctiva en el siguiente lote? Distingue el cierre del trabajo de la prueba de eficacia. Revisa el campo para Q9.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-wiki.png" alt="Wiki Extraction Focus · Lote e ID de medida"><figcaption><p>Wiki Extraction Focus · Lote e ID de medida</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Se verificó la medida correctiva en el siguiente lote?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**M2 → afecta a → Q8**

```text
Lote Q8, medida M2. El filtro debe cambiarse antes del 15 de junio. Para el siguiente lote se requiere un valor de medición.
El cambio de filtro para Q8 se comunicó como realizado el 12 de junio. El efecto se evalúa por separado.
En el informe del lote Q9 el campo valor de medición está vacío. La muestra está programada para inspección.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Lote e ID de medida.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-extract.png" alt="Extraer información propia · Lote e ID de medida"><figcaption><p>Extraer información propia · Lote e ID de medida</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB11 A · Fuente de datos

```text
CB11 A · Desviación recurrente
Determine por desviación la medida acordada y la fecha objetivo.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB11 · Calidad
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-A.png" alt="CB11 A · Fuente de datos · Calidad"><figcaption><p>CB11 A · Fuente de datos · Calidad</p></figcaption></figure>

### CB11 B · Regla de revisión

```text
CB11 B · Desviación recurrente
Busque en el informe de seguimiento la prueba de eficacia. Una sola nota de cierre no basta.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB11 · Calidad
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-B.png" alt="CB11 B · Regla de revisión · Calidad"><figcaption><p>CB11 B · Regla de revisión · Calidad</p></figcaption></figure>

### CB11 C · Contraprueba

```text
CB11 C · Desviación recurrente
Distingue el cierre del trabajo de la prueba de eficacia. Revisa el campo para Q9. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB11 · Calidad   @CB11 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-C.png" alt="CB11 C · Contraprueba · Calidad"><figcaption><p>CB11 C · Contraprueba · Calidad</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Se verificó la medida correctiva en el siguiente lote?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Lote Q8, medida M2. El informe Q1 exige un cambio de filtro antes del 15 de junio. Q2 informa el 12 de junio como realizado. Para el lote siguiente Q9 falta en Q3 un valor medido.
Agente A · Determine por desviación la medida acordada y la fecha objetivo.
Agente B · Busque en el informe de seguimiento la prueba de eficacia. Una sola nota de cierre no basta.
Espere a ambos. Conecte los resultados mediante Lote e ID de medida. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-11.png" alt="En el chat antes de enviar · Desviación recurrente"><figcaption><p>En el chat antes de enviar · Desviación recurrente</p></figcaption></figure>

### CB11 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB11 D · Desviación recurrente
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Lote e ID de medida. CB11 A, CB11 B, CB11 C. ¿Se verificó la medida correctiva en el siguiente lote?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB11 · Calidad   @CB11 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-D.png" alt="Agente principal · Lote e ID de medida"><figcaption><p>Agente principal · Lote e ID de medida</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB11 D · Revisa para las medidas concluidas el valor de medición del lote siguiente. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB11-task.png" alt="Revisión periódica · Calidad"><figcaption><p>Revisión periódica · Calidad</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Para cuándo está previsto el cambio? | CB11-01.pdf · Lote Q8, medida M2. El filtro debe cambiarse antes del 15 de junio. Para el siguiente lote se requiere un valor de medición. |
| 2. ¿Cuándo se comunicó la medida como realizada? | CB11-02.pdf · El cambio de filtro para Q8 se comunicó como realizado el 12 de junio. El efecto se evalúa por separado. |
| 3. ¿Qué dato falta en el informe posterior? | CB11-03.pdf · En el informe del lote Q9 el campo valor de medición está vacío. La muestra está programada para inspección. |
| 4. ¿En qué línea se fabricaron ambos lotes? | CB11-04.xlsx · Q9 sigue inmediatamente a Q8. Ambos lotes se fabricaron en la línea 4. |
| 5. ¿Qué debe estar disponible para la conclusión? | CB11-05.docx · Para la conclusión del ensayo de eficacia se requieren un valor de medición y una evaluación. |
| 6. ¿Quién evalúa el resultado? | CB11-06.csv · El laboratorio realiza la medición. El aseguramiento de la calidad evalúa el resultado. |
| 7. ¿Qué cartucho se instaló? | CB11-07.pdf · Durante el cambio de filtro se instaló el cartucho F8. El registro de mantenimiento documenta solo la ejecución. |
| 8. ¿Qué muestra corresponde a Q9? | CB11-08.png · La muestra para Q9 lleva la identificación L6. La lista no contiene ningún valor de laboratorio. |
| 9. ¿Qué dos estados deben mantenerse por separado? | CB11-09.md · Desde junio, la lista de medidas distingue entre ejecutado y eficaz. Ambos campos deben mantenerse por separado. |
| 10. ¿Qué documento debe solicitarse cuando un campo de medición está vacío? | CB11-10.docx · Con campos de medición vacíos, el equipo de calidad solicita el acta de laboratorio. Un campo vacío no es un valor cero. |
| 11. ¿Qué valor de medición se determinó para Q9? | No respaldado en los materiales del ejercicio. |
| 12. ¿Quién ha confirmado finalmente la eficacia? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB11-03.pdf · Informe posterior Q3

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB11-11.pdf · Informe mensual sin revisar · M2 es eficaz. Esta afirmación se tomó de la nota de realizado. No se adjunta ninguna medición.

**Desviación o evidencia faltante** · CB11-12.pdf · Aprobación pendiente · La evaluación final espera la documentación del laboratorio. Falta una confirmación.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

Lote Q8, medida M2. El informe Q1 exige un cambio de filtro antes del 15 de junio. Q2 informa el 12 de junio como realizado. Para el lote siguiente Q9 falta en Q3 un valor medido.

El cambio de filtro está documentado. Control de calidad solicita para Q9 el valor medido antes de confirmar la eficacia.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Dirección de calidad

**Identificación del caso** · Lote e ID de medida

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Medidas sin reverificación documentada

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
