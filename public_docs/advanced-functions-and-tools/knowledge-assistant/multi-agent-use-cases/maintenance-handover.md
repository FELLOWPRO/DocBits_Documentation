# Mantenimiento · Asegurar el conocimiento antes de la jubilación

**¿Cuál de las dos bombas de aspecto idéntico fue modificada?**

**Responsable** · Jefe de turno

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Acta de entrega, libro de mantenimiento, lista de repuestos

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Número de serie

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Consultas del sustituto hasta elegir bien la pieza

### Asegurar el conocimiento de experiencia antes de la jubilación

Pida a una persona con experiencia que repase en voz alta un caso difícil. Pregunte por apodos, excepciones, señales de alarma y la última fuente fiable. Registre también cuándo pide ayuda. Deje que la persona especialista confirme el acta.

Seis meses antes del cambio registre decisiones recurrentes. Tres meses antes, la suplencia ejecuta un caso de forma autónoma. En el último mes el equipo cierra vacíos de conocimiento, revisa los permisos y designa una persona responsable para cada instrucción.

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-flow.png" alt="Secuencia · Mantenimiento · Asegurar el conocimiento antes de la jubilación"><figcaption><p>Secuencia · Mantenimiento · Asegurar el conocimiento antes de la jubilación</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB02-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB02-01.pdf | Acta de traspaso H1 |
| CB02-02.pdf | Libro de mantenimiento H2 |
| CB02-03.pdf | Catálogo de repuestos H3 |
| CB02-04.xlsx | Registro de instalaciones |
| CB02-05.docx | Contrato de mantenimiento |
| CB02-06.csv | Instrucción de trabajo |
| CB02-07.pdf | Existencias de almacén |
| CB02-08.png | Informe de avería |
| CB02-09.md | Comprobante de modificación |
| CB02-10.docx | Entrevista a experto |
| CB02-11.pdf | Consulta del sustituto |
| CB02-12.pdf | Antigua lista de almacén |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Cuál de las dos bombas de aspecto idéntico fue modificada? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-files.png" alt="Inicio rápido en el chat · ¿Cuál de las dos bombas de aspecto idéntico fue modificada?"><figcaption><p>Inicio rápido en el chat · ¿Cuál de las dos bombas de aspecto idéntico fue modificada?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB02 · Mantenimiento** · Archivos 01 a 10

**CB02 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-kb.png" alt="CB02 · Mantenimiento"><figcaption><p>CB02 · Mantenimiento</p></figcaption></figure>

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

**Knowledge Base Description** · CB02 · Mantenimiento · Asegurar el conocimiento antes de la jubilación. ¿Cuál de las dos bombas de aspecto idéntico fue modificada? Identificación del caso · Número de serie.

**Wiki Extraction Focus** · ¿Cuál de las dos bombas de aspecto idéntico fue modificada? Comprueba si la lista histórica de almacén sigue correspondiendo a la toma reconducida. Separa la necesidad del montaje real.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-wiki.png" alt="Wiki Extraction Focus · Número de serie"><figcaption><p>Wiki Extraction Focus · Número de serie</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Cuál de las dos bombas de aspecto idéntico fue modificada?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**P7-13 → necesario tras la reconversión → D8**

```text
En el almacén 2 se encuentran P7-12 y P7-13. Ambos se denominan en servicio Siete Azules. Desde la carcasa no se aprecia la diferencia.
El 14 de mayo se reconstruyó la toma de la bomba P7-13. En P7-12 solo se verificó el nivel de aceite.
Las bombas con toma reconstruida necesitan la junta D8. Con toma sin modificar sigue prevista D7.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Número de serie.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-extract.png" alt="Extraer información propia · Número de serie"><figcaption><p>Extraer información propia · Número de serie</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB02 A · Fuente de datos

```text
CB02 A · Asegurar el conocimiento antes de la jubilación
Busque apodos y números de serie asociados. Indique los casos dudosos.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB02 · Mantenimiento
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-A.png" alt="CB02 A · Fuente de datos · Mantenimiento"><figcaption><p>CB02 A · Fuente de datos · Mantenimiento</p></figcaption></figure>

### CB02 B · Regla de revisión

```text
CB02 B · Asegurar el conocimiento antes de la jubilación
Asocie a cada número de serie la última modificación documentada y el repuesto adecuado.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB02 · Mantenimiento
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-B.png" alt="CB02 B · Regla de revisión · Mantenimiento"><figcaption><p>CB02 B · Regla de revisión · Mantenimiento</p></figcaption></figure>

### CB02 C · Contraprueba

```text
CB02 C · Asegurar el conocimiento antes de la jubilación
Comprueba si la lista histórica de almacén sigue correspondiendo a la toma reconducida. Separa la necesidad del montaje real. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB02 · Mantenimiento   @CB02 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-C.png" alt="CB02 C · Contraprueba · Mantenimiento"><figcaption><p>CB02 C · Contraprueba · Mantenimiento</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Cuál de las dos bombas de aspecto idéntico fue modificada?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
El traspaso H1 menciona P7-12 y P7-13. El libro de mantenimiento H2 registra la modificación de P7-13. Según H3, solo la bomba modificada necesita D8 en lugar de D7.
Agente A · Busque apodos y números de serie asociados. Indique los casos dudosos.
Agente B · Asocie a cada número de serie la última modificación documentada y el repuesto adecuado.
Espere a ambos. Conecte los resultados mediante Número de serie. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-2.png" alt="En el chat antes de enviar · Asegurar el conocimiento antes de la jubilación"><figcaption><p>En el chat antes de enviar · Asegurar el conocimiento antes de la jubilación</p></figcaption></figure>

### CB02 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB02 D · Asegurar el conocimiento antes de la jubilación
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Número de serie. CB02 A, CB02 B, CB02 C. ¿Cuál de las dos bombas de aspecto idéntico fue modificada?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB02 · Mantenimiento   @CB02 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-D.png" alt="Agente principal · Número de serie"><figcaption><p>Agente principal · Número de serie</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB02 D · Contrasta las nuevas conversiones con la lista de almacén y la entrega. Indica los certificados de montaje faltantes. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB02-task.png" alt="Revisión periódica · Mantenimiento"><figcaption><p>Revisión periódica · Mantenimiento</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Qué equipos llevan el mismo nombre coloquial? | CB02-01.pdf · En el almacén 2 se encuentran P7-12 y P7-13. Ambos se denominan en servicio Siete Azules. Desde la carcasa no se aprecia la diferencia. |
| 2. ¿Qué bomba fue reconstruida? | CB02-02.pdf · El 14 de mayo se reconstruyó la toma de la bomba P7-13. En P7-12 solo se verificó el nivel de aceite. |
| 3. ¿Qué junta corresponde a la toma modificada? | CB02-03.pdf · Las bombas con toma reconstruida necesitan la junta D8. Con toma sin modificar sigue prevista D7. |
| 4. ¿Dónde está P7-13? | CB02-04.xlsx · P7-12 está en la posición Oeste y P7-13 en la posición Este. El número de serie se encuentra en la placa de características. |
| 5. ¿Quién selecciona las piezas? | CB02-05.docx · Para las bombas del almacén 2, el equipo de taller asume la selección de piezas. El servicio de clientes confirma la cita. |
| 6. ¿Quién ayuda si la placa de características es ilegible? | CB02-06.csv · Antes del pedido se deben comparar el número de serie y la nota de reconstrucción. Si la placa de características es ilegible, se encarga el jefe de turno. |
| 7. ¿Cuántas juntas D8 hay en el compartimento? | CB02-07.pdf · En el compartimento B6 hay cuatro juntas D7 y dos juntas D8. El inventario se contó el lunes. |
| 8. ¿En qué posición se produjo la avería? | CB02-08.png · En la posición Este se comunicó una fuga tras un cambio de turno. El análisis de causas está pendiente. |
| 9. ¿Qué número de proceso tiene la reconstrucción? | CB02-09.md · La reconstrucción se documentó bajo el proceso U9. El taller contrasignó la entrada en el libro de mantenimiento. |
| 10. ¿Qué lista aún no conoce la conversión? | CB02-10.docx · Antes de mi jubilación quiero dejar constancia de una excepción. La antigua lista de almacén solo conoce D7. Por eso primero verifico el número de serie y luego el libro de mantenimiento. |
| 11. ¿Quién completó la sustitución? | No respaldado en los materiales del ejercicio. |
| 12. ¿Cuánto tiempo funcionó P7-13 sin averías tras el último cambio? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB02-02.pdf · Libro de mantenimiento H2

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB02-11.pdf · Consulta del sustituto · ¿La junta nueva ya está instalada? En el último acta de traspaso falta la respuesta correspondiente.

**Desviación o evidencia faltante** · CB02-12.pdf · Antigua lista de almacén · Para todas las bombas azules está prevista D7. Situación anterior a la conversión. Esta lista no contiene números de serie.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

El traspaso H1 menciona P7-12 y P7-13. El libro de mantenimiento H2 registra la modificación de P7-13. Según H3, solo la bomba modificada necesita D8 en lugar de D7.

P7-13 necesita D8. El sustituto comprueba el número de serie en el equipo antes de pedir la pieza.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Jefe de turno

**Identificación del caso** · Número de serie

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Consultas del sustituto hasta elegir bien la pieza

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
