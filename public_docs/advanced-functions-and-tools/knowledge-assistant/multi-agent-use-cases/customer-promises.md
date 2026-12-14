# Atención al cliente · Renovación de contrato

**¿Qué compromisos de la última conversación siguen abiertos?**

**Responsable** · Responsable de cuenta

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Acta de la conversación, contrato, adenda, informe de prestaciones

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Identificación del cliente y prestación

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Compromisos con estado sin aclarar

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-flow.png" alt="Secuencia · Atención al cliente · Renovación de contrato"><figcaption><p>Secuencia · Atención al cliente · Renovación de contrato</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB12-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB12-01.pdf | Acta de conversación K1 |
| CB12-02.pdf | Anexo K2 |
| CB12-03.pdf | Justificante de prestación K3 |
| CB12-04.xlsx | Registro de clientes |
| CB12-05.docx | Contrato marco |
| CB12-06.csv | Descripción del servicio |
| CB12-07.pdf | Lista de envío |
| CB12-08.png | Preparación de la conversación |
| CB12-09.md | Cambio interno |
| CB12-10.docx | Nota de traspaso |
| CB12-11.pdf | Borrador comercial sin revisar |
| CB12-12.pdf | Solicitud pendiente |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Qué compromisos de la última conversación siguen abiertos? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-files.png" alt="Inicio rápido en el chat · ¿Qué compromisos de la última conversación siguen abiertos?"><figcaption><p>Inicio rápido en el chat · ¿Qué compromisos de la última conversación siguen abiertos?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB12 · Atención al cliente** · Archivos 01 a 10

**CB12 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-kb.png" alt="CB12 · Atención al cliente"><figcaption><p>CB12 · Atención al cliente</p></figcaption></figure>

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

**Knowledge Base Description** · CB12 · Atención al cliente · Renovación de contrato. ¿Qué compromisos de la última conversación siguen abiertos? Identificación del caso · Identificación del cliente y prestación.

**Wiki Extraction Focus** · ¿Qué compromisos de la última conversación siguen abiertos? Separa la solicitud del cliente, el compromiso firmado y la entrega real. ¿Qué informes faltan como prueba?

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-wiki.png" alt="Wiki Extraction Focus · Identificación del cliente y prestación"><figcaption><p>Wiki Extraction Focus · Identificación del cliente y prestación</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Qué compromisos de la última conversación siguen abiertos?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**K4 → recibe según el adicional → informes semanales**

```text
El cliente K4 desea soporte diario. El gestor de cuenta ha tomado la solicitud en revisión.
Para K4 se confirmaron por escrito informes semanales. Este anexo no contiene ningún compromiso sobre soporte diario.
Del último mes consta un informe mensual. No se adjuntan informes semanales individuales.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Identificación del cliente y prestación.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-extract.png" alt="Extraer información propia · Identificación del cliente y prestación"><figcaption><p>Extraer información propia · Identificación del cliente y prestación</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB12 A · Fuente de datos

```text
CB12 A · Renovación de contrato
Distinga deseo del cliente, declaración oral y compromiso confirmado por escrito.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB12 · Atención al cliente
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-A.png" alt="CB12 A · Fuente de datos · Atención al cliente"><figcaption><p>CB12 A · Fuente de datos · Atención al cliente</p></figcaption></figure>

### CB12 B · Regla de revisión

```text
CB12 B · Renovación de contrato
Compruebe para qué compromisos por escrito existe una prueba de prestación.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB12 · Atención al cliente
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-B.png" alt="CB12 B · Regla de revisión · Atención al cliente"><figcaption><p>CB12 B · Regla de revisión · Atención al cliente</p></figcaption></figure>

### CB12 C · Contraprueba

```text
CB12 C · Renovación de contrato
Separa la solicitud del cliente, el compromiso firmado y la entrega real. ¿Qué informes faltan como prueba? Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB12 · Atención al cliente   @CB12 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-C.png" alt="CB12 C · Contraprueba · Atención al cliente"><figcaption><p>CB12 C · Contraprueba · Atención al cliente</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Qué compromisos de la última conversación siguen abiertos?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Cliente K4. El acta K1 menciona el deseo de soporte diario. La adenda K2 confirma informes semanales. La prueba de prestaciones K3 solo contiene el informe mensual.
Agente A · Distinga deseo del cliente, declaración oral y compromiso confirmado por escrito.
Agente B · Compruebe para qué compromisos por escrito existe una prueba de prestación.
Espere a ambos. Conecte los resultados mediante Identificación del cliente y prestación. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-12.png" alt="En el chat antes de enviar · Renovación de contrato"><figcaption><p>En el chat antes de enviar · Renovación de contrato</p></figcaption></figure>

### CB12 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB12 D · Renovación de contrato
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Identificación del cliente y prestación. CB12 A, CB12 B, CB12 C. ¿Qué compromisos de la última conversación siguen abiertos?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB12 · Atención al cliente   @CB12 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-D.png" alt="Agente principal · Identificación del cliente y prestación"><figcaption><p>Agente principal · Identificación del cliente y prestación</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB12 D · Compara por adicional de contrato los informes exigibles con los certificados de prestación disponibles. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB12-task.png" alt="Revisión periódica · Atención al cliente"><figcaption><p>Revisión periódica · Atención al cliente</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Qué deseo expresó el cliente? | CB12-01.pdf · El cliente K4 desea soporte diario. El gestor de cuenta ha tomado la solicitud en revisión. |
| 2. ¿Qué prestación se confirmó por escrito? | CB12-02.pdf · Para K4 se confirmaron por escrito informes semanales. Este anexo no contiene ningún compromiso sobre soporte diario. |
| 3. ¿Qué tipo de informe consta como justificante? | CB12-03.pdf · Del último mes consta un informe mensual. No se adjuntan informes semanales individuales. |
| 4. ¿Cuándo está planificada la próxima reunión? | CB12-04.xlsx · K4 es atendido por el equipo Norte. La próxima reunión de contrato tiene lugar en julio. |
| 5. ¿Qué documentos complementan el alcance de las prestaciones? | CB12-05.docx · El alcance de las prestaciones se complementa mediante anexos confirmados. La persona de contacto es el servicio de atención al cliente. |
| 6. ¿Qué contiene el informe semanal? | CB12-06.csv · El informe semanal contiene las solicitudes pendientes y el estado de tramitación. El resumen mensual recopila las cifras. |
| 7. ¿Qué canal consta para el informe mensual? | CB12-07.pdf · En la lista consta un informe mensual para K4. El canal de envío es el portal de clientes. |
| 8. ¿Qué se trata por separado? | CB12-08.png · El servicio de atención al cliente recopila justificantes de las prestaciones acordadas. Los nuevos deseos se tratan por separado. |
| 9. ¿Cuándo asume el sustituto? | CB12-09.md · Desde julio un sustituto atiende al cliente. El sustituto recibe la documentación contractual aprobada. |
| 10. ¿Qué debe verificar el sustituto antes de comprometerse? | CB12-10.docx · En la conversación se debatieron el soporte diario como posibilidad. Antes de comprometerse, verificar el alcance confirmado. |
| 11. ¿Cuándo se comprometió el soporte diario por escrito? | No respaldado en los materiales del ejercicio. |
| 12. ¿Cuándo recibió el cliente el último informe semanal? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB12-02.pdf · Anexo K2

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB12-11.pdf · Borrador comercial sin revisar · El soporte diario ya está acordado. El borrador se basa exclusivamente en la conversación K1.

**Desviación o evidencia faltante** · CB12-12.pdf · Solicitud pendiente · Rogar que se aporten los informes semanales individuales y los justificantes de envío. La documentación aún no está disponible.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

Cliente K4. El acta K1 menciona el deseo de soporte diario. La adenda K2 confirma informes semanales. La prueba de prestaciones K3 solo contiene el informe mensual.

El gestor de cuenta consulta por los informes semanales. Para el soporte diario aquí solo hay un deseo.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Responsable de cuenta

**Identificación del caso** · Identificación del cliente y prestación

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Compromisos con estado sin aclarar

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
