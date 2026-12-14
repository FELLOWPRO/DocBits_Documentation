# Ventas · Licitación

**¿Qué partida aún no podemos ofrecer de forma vinculante?**

**Responsable** · Dirección de ventas

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Catálogo de prestaciones, fichas de producto, adendas

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Partida y unidad

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Requisitos abiertos antes de presentar la oferta

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-flow.png" alt="Secuencia · Ventas · Licitación"><figcaption><p>Secuencia · Ventas · Licitación</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB03-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB03-01.pdf | Catálogo de prestaciones T1 |
| CB03-02.pdf | Ficha de datos del producto T2 |
| CB03-03.pdf | Adenda T3 |
| CB03-04.xlsx | Lista de posiciones |
| CB03-05.docx | Condiciones de participación |
| CB03-06.csv | Cálculo de costes |
| CB03-07.pdf | Consulta a técnica |
| CB03-08.png | Lista de comprobación |
| CB03-09.md | Planificación de plazos |
| CB03-10.docx | Nota de reunión |
| CB03-11.pdf | Borrador de oferta |
| CB03-12.pdf | Consulta abierta de licitador |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Qué partida aún no podemos ofrecer de forma vinculante? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-files.png" alt="Inicio rápido en el chat · ¿Qué partida aún no podemos ofrecer de forma vinculante?"><figcaption><p>Inicio rápido en el chat · ¿Qué partida aún no podemos ofrecer de forma vinculante?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB03 · Ventas** · Archivos 01 a 10

**CB03 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-kb.png" alt="CB03 · Ventas"><figcaption><p>CB03 · Ventas</p></figcaption></figure>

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

**Knowledge Base Description** · CB03 · Ventas · Licitación. ¿Qué partida aún no podemos ofrecer de forma vinculante? Identificación del caso · Partida y unidad.

**Wiki Extraction Focus** · ¿Qué partida aún no podemos ofrecer de forma vinculante? Calcula la distancia al requisito. Indica qué cambio afecta al límite de rendimiento.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-wiki.png" alt="Wiki Extraction Focus · Partida y unidad"><figcaption><p>Wiki Extraction Focus · Partida y unidad</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Qué partida aún no podemos ofrecer de forma vinculante?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**V5 → alcanza → 55 l/min**

```text
La posición 14 exige como mínimo 60 litros por minuto. El valor debe estar documentado para el tipo de equipo ofrecido.
El modelo V5 alcanza en el punto de funcionamiento exigido 55 litros por minuto. Para valores superiores no existe ninguna medición.
El color de los equipos cambia de gris a azul. Todos los demás requisitos de T1 siguen vigentes.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Partida y unidad.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-extract.png" alt="Extraer información propia · Partida y unidad"><figcaption><p>Extraer información propia · Partida y unidad</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB03 A · Fuente de datos

```text
CB03 A · Licitación
Extrae todos los requisitos obligatorios con número de partida y unidad.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB03 · Ventas
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-A.png" alt="CB03 A · Fuente de datos · Ventas"><figcaption><p>CB03 A · Fuente de datos · Ventas</p></figcaption></figure>

### CB03 B · Regla de revisión

```text
CB03 B · Licitación
Busque en las fichas de producto autorizadas el valor documentado y la unidad.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB03 · Ventas
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-B.png" alt="CB03 B · Regla de revisión · Ventas"><figcaption><p>CB03 B · Regla de revisión · Ventas</p></figcaption></figure>

### CB03 C · Contraprueba

```text
CB03 C · Licitación
Calcula la distancia al requisito. Indica qué cambio afecta al límite de rendimiento. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB03 · Ventas   @CB03 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-C.png" alt="CB03 C · Contraprueba · Ventas"><figcaption><p>CB03 C · Contraprueba · Ventas</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Qué partida aún no podemos ofrecer de forma vinculante?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
La partida 14 exige según T1 al menos 60 litros por minuto. La ficha T2 documenta 55 litros por minuto. La adenda T3 solo cambia el color.
Agente A · Extrae todos los requisitos obligatorios con número de partida y unidad.
Agente B · Busque en las fichas de producto autorizadas el valor documentado y la unidad.
Espere a ambos. Conecte los resultados mediante Partida y unidad. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-3.png" alt="En el chat antes de enviar · Licitación"><figcaption><p>En el chat antes de enviar · Licitación</p></figcaption></figure>

### CB03 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB03 D · Licitación
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Partida y unidad. CB03 A, CB03 B, CB03 C. ¿Qué partida aún no podemos ofrecer de forma vinculante?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB03 · Ventas   @CB03 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-D.png" alt="Agente principal · Partida y unidad"><figcaption><p>Agente principal · Partida y unidad</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB03 D · Compara los nuevos adicionales con la posición 14. Notifica carencias en la ficha técnica. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB03-task.png" alt="Revisión periódica · Ventas"><figcaption><p>Revisión periódica · Ventas</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Qué prestación mínima exige la posición 14? | CB03-01.pdf · La posición 14 exige como mínimo 60 litros por minuto. El valor debe estar documentado para el tipo de equipo ofrecido. |
| 2. ¿Qué prestación está documentada para V5? | CB03-02.pdf · El modelo V5 alcanza en el punto de funcionamiento exigido 55 litros por minuto. Para valores superiores no existe ninguna medición. |
| 3. ¿Qué modifica la adenda? | CB03-03.pdf · El color de los equipos cambia de gris a azul. Todos los demás requisitos de T1 siguen vigentes. |
| 4. ¿Cuántos equipos comprende la posición 14? | CB03-04.xlsx · La posición 14 comprende tres bombas con conexión propia. La prestación debe demostrarse por equipo. |
| 5. ¿Dónde deben indicarse las desviaciones? | CB03-05.docx · Las desviaciones deben indicarse individualmente en la carta de acompañamiento. La oferta debe incluir la ficha de datos. |
| 6. ¿Qué prestación queda excluida del precio? | CB03-06.csv · Para V5 se han calculado 1200 EUR por equipo. El montaje no está incluido. |
| 7. ¿Qué exige Ventas antes de la presentación? | CB03-07.pdf · ¿Se puede ofrecer una segunda serie? Ventas necesita un informe de medición antes de presentar la oferta. |
| 8. ¿Quién verifica el caudal? | CB03-08.png · Técnica verifica el caudal. Ventas controla la integridad de la oferta. |
| 9. ¿Cuándo está planificada la revisión interna? | CB03-09.md · Revisión interna el 7 de junio. Presentación de la documentación el 10 de junio. |
| 10. ¿Qué alternativa está en discusión? | CB03-10.docx · Se discutió un equipo alternativo V6. Su idoneidad aún no está verificada. |
| 11. ¿Cuál es el valor de medición confirmado para V6? | No respaldado en los materiales del ejercicio. |
| 12. ¿Cuándo aprobó el contratista la desviación? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB03-02.pdf · Ficha de datos del producto T2

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB03-11.pdf · Borrador de oferta · V5 cumple todos los requisitos. La afirmación se basa en una estimación y aún no ha sido verificada por técnica.

**Desviación o evidencia faltante** · CB03-12.pdf · Consulta abierta de licitador · ¿Se puede ofrecer un punto de funcionamiento diferente? Una respuesta sigue pendiente.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

La partida 14 exige según T1 al menos 60 litros por minuto. La ficha T2 documenta 55 litros por minuto. La adenda T3 solo cambia el color.

Faltan 5 litros por minuto para la partida 14. Ventas busca una alternativa antes de comprometer la prestación.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Dirección de ventas

**Identificación del caso** · Partida y unidad

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Requisitos abiertos antes de presentar la oferta

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
