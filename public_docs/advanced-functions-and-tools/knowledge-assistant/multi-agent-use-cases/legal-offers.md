# Despacho de abogados · Preparar una propuesta de acuerdo

**¿Qué importes se ofrecieron realmente?**

**Responsable** · Abogada o abogado responsable

Utilice exclusivamente el expediente ficticio L7 para el despacho. Mantenga ambas colecciones de uso interno y limite el acceso al equipo responsable. Separe antes de cada respuesta externa las notas internas y los límites de negociación de la correspondencia.

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Carta del abogado, borrador, nota interna de un solo expediente

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Número de expediente y estado del documento

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Borradores clasificados erróneamente como oferta

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-flow.png" alt="Secuencia · Despacho de abogados · Preparar una propuesta de acuerdo"><figcaption><p>Secuencia · Despacho de abogados · Preparar una propuesta de acuerdo</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB05-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB05-01.pdf | Escrito L1 |
| CB05-02.pdf | Borrador L2 |
| CB05-03.pdf | Nota interna L3 |
| CB05-04.xlsx | Registro de expedientes |
| CB05-05.docx | Encargo de representación |
| CB05-06.csv | Relación de crédito |
| CB05-07.pdf | Correspondencia recibida |
| CB05-08.png | Índice de documentos |
| CB05-09.md | Acta de reunión |
| CB05-10.docx | Nota de traspaso |
| CB05-11.pdf | Resumen desactualizado |
| CB05-12.pdf | Consulta abierta |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Qué importes se ofrecieron realmente? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-files.png" alt="Inicio rápido en el chat · ¿Qué importes se ofrecieron realmente?"><figcaption><p>Inicio rápido en el chat · ¿Qué importes se ofrecieron realmente?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB05 · Despacho de abogados** · Archivos 01 a 10

**CB05 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-kb.png" alt="CB05 · Despacho de abogados"><figcaption><p>CB05 · Despacho de abogados</p></figcaption></figure>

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

**Knowledge Base Description** · CB05 · Despacho de abogados · Preparar una propuesta de acuerdo. ¿Qué importes se ofrecieron realmente? Identificación del caso · Número de expediente y estado del documento.

**Wiki Extraction Focus** · ¿Qué importes se ofrecieron realmente? Trabaja exclusivamente en el expediente interno L7. Revisa remitente, envío y reserva. Nunca comuniques importes internos en una comunicación externa.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-wiki.png" alt="Wiki Extraction Focus · Número de expediente y estado del documento"><figcaption><p>Wiki Extraction Focus · Número de expediente y estado del documento</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Qué importes se ofrecieron realmente?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**L1 → pertenece a → L7**

```text
Expediente L7 del 12 de mayo. La otra parte ofrece 8200 EUR. La oferta queda sujeta a la aprobación de su dirección.
Expediente L7. Borrador de una respuesta de 9000 EUR. El archivo se encuentra en la carpeta de borradores. No se ha enviado nada.
Expediente L7. El límite interno de negociación es de 9500 EUR. Solo para el despacho responsable. Sin comunicación a la otra parte.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Número de expediente y estado del documento.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-extract.png" alt="Extraer información propia · Número de expediente y estado del documento"><figcaption><p>Extraer información propia · Número de expediente y estado del documento</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB05 A · Fuente de datos

```text
CB05 A · Preparar una propuesta de acuerdo
Liste solo afirmaciones de la otra parte con importe, reserva, fecha y ubicación.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB05 · Despacho de abogados
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-A.png" alt="CB05 A · Fuente de datos · Despacho de abogados"><figcaption><p>CB05 A · Fuente de datos · Despacho de abogados</p></figcaption></figure>

### CB05 B · Regla de revisión

```text
CB05 B · Preparar una propuesta de acuerdo
Asocie cada importe a una fuente. Distinga el marco interno, el borrador y la carta recibida.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB05 · Despacho de abogados
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-B.png" alt="CB05 B · Regla de revisión · Despacho de abogados"><figcaption><p>CB05 B · Regla de revisión · Despacho de abogados</p></figcaption></figure>

### CB05 C · Contraprueba

```text
CB05 C · Preparar una propuesta de acuerdo
Trabaja exclusivamente en el expediente interno L7. Revisa remitente, envío y reserva. Nunca comuniques importes internos en una comunicación externa. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB05 · Despacho de abogados   @CB05 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-C.png" alt="CB05 C · Contraprueba · Despacho de abogados"><figcaption><p>CB05 C · Contraprueba · Despacho de abogados</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Qué importes se ofrecieron realmente?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Expediente L7 del 12 de mayo. La carta L1 ofrece 8200 EUR sujeto a aprobación. El borrador L2 menciona 9000 EUR. La nota interna L3 menciona 9500 EUR.
Agente A · Liste solo afirmaciones de la otra parte con importe, reserva, fecha y ubicación.
Agente B · Asocie cada importe a una fuente. Distinga el marco interno, el borrador y la carta recibida.
Espere a ambos. Conecte los resultados mediante Número de expediente y estado del documento. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-5.png" alt="En el chat antes de enviar · Preparar una propuesta de acuerdo"><figcaption><p>En el chat antes de enviar · Preparar una propuesta de acuerdo</p></figcaption></figure>

### CB05 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB05 D · Preparar una propuesta de acuerdo
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Número de expediente y estado del documento. CB05 A, CB05 B, CB05 C. ¿Qué importes se ofrecieron realmente?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB05 · Despacho de abogados   @CB05 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-D.png" alt="Agente principal · Número de expediente y estado del documento"><figcaption><p>Agente principal · Número de expediente y estado del documento</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB05 D · Compara internamente los nuevos escritos en L7 con los borradores. Pregunta por los consentimientos faltantes. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB05-task.png" alt="Revisión periódica · Despacho de abogados"><figcaption><p>Revisión periódica · Despacho de abogados</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Qué importe figura en el escrito recibido? | CB05-01.pdf · Expediente L7 del 12 de mayo. La otra parte ofrece 8200 EUR. La oferta queda sujeta a la aprobación de su dirección. |
| 2. ¿Qué importe figura solo en el borrador de respuesta? | CB05-02.pdf · Expediente L7. Borrador de una respuesta de 9000 EUR. El archivo se encuentra en la carpeta de borradores. No se ha enviado nada. |
| 3. ¿Qué cifra está destinada exclusivamente a la consulta interna? | CB05-03.pdf · Expediente L7. El límite interno de negociación es de 9500 EUR. Solo para el despacho responsable. Sin comunicación a la otra parte. |
| 4. ¿Qué equipo se encarga de L7? | CB05-04.xlsx · El asunto L7 afecta a la facturación de una prestación de planificación. El equipo responsable es el equipo Oeste. |
| 5. ¿Qué incluye la preparación? | CB05-05.docx · El despacho debe ordenar el intercambio de escritos y preparar consultas. La aceptación se tratará por separado. |
| 6. ¿Cuál es la reclamación inicial? | CB05-06.csv · El cliente reclamó 12000 EUR por la prestación de planificación. La reclamación se registra por separado de las propuestas de acuerdo. |
| 7. ¿Cuándo se recibió L1? | CB05-07.pdf · El 12 de mayo se recibió el escrito L1. No contiene una confirmación de aprobación independiente. |
| 8. ¿En qué área se encuentra L3? | CB05-08.png · L1 está en la entrada. L2 está en Borradores. L3 está en el área protegida de gestión del expediente. |
| 9. ¿Qué consulta tiene prioridad? | CB05-09.md · En la próxima cita debe aclararse la reserva de L1. La gestión documental debe comprobar la recepción de una confirmación. |
| 10. ¿Qué archivo sirve para la comparación? | CB05-10.docx · Los importes en la carpeta de borradores se confunden a menudo con ofertas. Rogamos comparar siempre con la correspondencia recibida. |
| 11. ¿En qué día se envió L2? | CB05-02.pdf · Expediente L7. Borrador de una respuesta de 9000 EUR. El archivo se encuentra en la carpeta de borradores. No se ha enviado nada. No respaldado en los materiales del ejercicio. |
| 12. ¿Quién confirmó la aprobación de la otra parte? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB05-01.pdf · Escrito L1

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB05-11.pdf · Resumen desactualizado · El resumen antiguo indica 9000 EUR como oferta recibida. Esta asignación se tomó de un nombre de archivo y no está verificada.

**Desviación o evidencia faltante** · CB05-12.pdf · Consulta abierta · ¿Existe la aprobación de la dirección de la otra parte? En el expediente no hay ninguna respuesta archivada.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

Expediente L7 del 12 de mayo. La carta L1 ofrece 8200 EUR sujeto a aprobación. El borrador L2 menciona 9000 EUR. La nota interna L3 menciona 9500 EUR.

Solo 8200 EUR proceden de la carta de la otra parte. El despacho revisa la reserva y mantiene el límite interno fuera de la respuesta.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Abogada o abogado responsable

**Identificación del caso** · Número de expediente y estado del documento

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Borradores clasificados erróneamente como oferta

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
