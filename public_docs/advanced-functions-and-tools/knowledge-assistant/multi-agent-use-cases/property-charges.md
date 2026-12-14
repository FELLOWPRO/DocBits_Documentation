# Inmobiliaria · Revisar gastos de operación

**¿Qué prestación se facturó dos veces?**

**Responsable** · Gestión de edificios

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Contrato de mantenimiento, informes del conserje, facturas

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Edificio, periodo y prestación

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Partidas registradas dos veces para revisión

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-flow.png" alt="Secuencia · Inmobiliaria · Revisar gastos de operación"><figcaption><p>Secuencia · Inmobiliaria · Revisar gastos de operación</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB06-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB06-01.pdf | Contrato de mantenimiento V1 |
| CB06-02.pdf | Informe de intervención V2 |
| CB06-03.pdf | Factura V3 |
| CB06-04.xlsx | Registro de instalaciones |
| CB06-05.docx | Tarifario |
| CB06-06.csv | Descripción de la prestación |
| CB06-07.pdf | Informe del portero |
| CB06-08.png | Lista mensual |
| CB06-09.md | Adenda |
| CB06-10.docx | Nota de traspaso |
| CB06-11.pdf | Borrador de verificación |
| CB06-12.pdf | Consulta al proveedor |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Qué prestación se facturó dos veces? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-files.png" alt="Inicio rápido en el chat · ¿Qué prestación se facturó dos veces?"><figcaption><p>Inicio rápido en el chat · ¿Qué prestación se facturó dos veces?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB06 · Inmobiliaria** · Archivos 01 a 10

**CB06 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-kb.png" alt="CB06 · Inmobiliaria"><figcaption><p>CB06 · Inmobiliaria</p></figcaption></figure>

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

**Knowledge Base Description** · CB06 · Inmobiliaria · Revisar gastos de operación. ¿Qué prestación se facturó dos veces? Identificación del caso · Edificio, periodo y prestación.

**Wiki Extraction Focus** · ¿Qué prestación se facturó dos veces? Comprueba si hay un segundo desplazamiento documentado. Separa la incidencia de un doble cálculo confirmado.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-wiki.png" alt="Wiki Extraction Focus · Edificio, periodo y prestación"><figcaption><p>Wiki Extraction Focus · Edificio, periodo y prestación</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Qué prestación se facturó dos veces?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**W4 → afecta a → Edificio B**

```text
Casa B. La tarifa fija para el mantenimiento W4 incluye en marzo un desplazamiento a la instalación. Otras intervenciones requieren una asignación propia.
El técnico documenta en marzo una visita a Casa B para el mantenimiento W4. No figura un segundo desplazamiento.
Casa B, marzo. Además de la tarifa fija se cobra por W4 un desplazamiento de 85 EUR.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Edificio, periodo y prestación.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-extract.png" alt="Extraer información propia · Edificio, periodo y prestación"><figcaption><p>Extraer información propia · Edificio, periodo y prestación</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB06 A · Fuente de datos

```text
CB06 A · Revisar gastos de operación
Determine por edificio las prestaciones incluidas en la tarifa fija.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB06 · Inmobiliaria
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-A.png" alt="CB06 A · Fuente de datos · Inmobiliaria"><figcaption><p>CB06 A · Fuente de datos · Inmobiliaria</p></figcaption></figure>

### CB06 B · Regla de revisión

```text
CB06 B · Revisar gastos de operación
Asocie a las prestaciones adicionales facturadas los informes de servicio.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB06 · Inmobiliaria
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-B.png" alt="CB06 B · Regla de revisión · Inmobiliaria"><figcaption><p>CB06 B · Regla de revisión · Inmobiliaria</p></figcaption></figure>

### CB06 C · Contraprueba

```text
CB06 C · Revisar gastos de operación
Comprueba si hay un segundo desplazamiento documentado. Separa la incidencia de un doble cálculo confirmado. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB06 · Inmobiliaria   @CB06 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-C.png" alt="CB06 C · Contraprueba · Inmobiliaria"><figcaption><p>CB06 C · Contraprueba · Inmobiliaria</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Qué prestación se facturó dos veces?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Edificio B en marzo. El contrato V1 incluye el desplazamiento para el mantenimiento W4. El informe V2 confirma W4. La factura V3 cobra además 85 EUR de desplazamiento.
Agente A · Determine por edificio las prestaciones incluidas en la tarifa fija.
Agente B · Asocie a las prestaciones adicionales facturadas los informes de servicio.
Espere a ambos. Conecte los resultados mediante Edificio, periodo y prestación. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-6.png" alt="En el chat antes de enviar · Revisar gastos de operación"><figcaption><p>En el chat antes de enviar · Revisar gastos de operación</p></figcaption></figure>

### CB06 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB06 D · Revisar gastos de operación
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Edificio, periodo y prestación. CB06 A, CB06 B, CB06 C. ¿Qué prestación se facturó dos veces?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB06 · Inmobiliaria   @CB06 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-D.png" alt="Agente principal · Edificio, periodo y prestación"><figcaption><p>Agente principal · Edificio, periodo y prestación</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB06 D · Revisa por objeto y mes qué desplazamiento ya está incluido en la tarifa global. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB06-task.png" alt="Revisión periódica · Inmobiliaria"><figcaption><p>Revisión periódica · Inmobiliaria</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Qué desplazamiento está incluido en la tarifa fija? | CB06-01.pdf · Casa B. La tarifa fija para el mantenimiento W4 incluye en marzo un desplazamiento a la instalación. Otras intervenciones requieren una asignación propia. |
| 2. ¿Cuántos desplazamientos documenta el informe? | CB06-02.pdf · El técnico documenta en marzo una visita a Casa B para el mantenimiento W4. No figura un segundo desplazamiento. |
| 3. ¿Qué importe se cobra adicionalmente? | CB06-03.pdf · Casa B, marzo. Además de la tarifa fija se cobra por W4 un desplazamiento de 85 EUR. |
| 4. ¿Qué identificación lleva Casa B? | CB06-04.xlsx · Casa B pertenece a la finca Lindenhof. La identificación de la instalación es B04. |
| 5. ¿Cuánto cuesta un desplazamiento encargado por separado? | CB06-05.docx · Un desplazamiento adicional encargado por separado cuesta 85 EUR. El encargo debe indicar el motivo. |
| 6. ¿Cómo se facturan las piezas de repuesto? | CB06-06.csv · El mantenimiento W4 incluye la inspección visual y una entrada en el libro de instalaciones. Las piezas de repuesto se facturan por separado. |
| 7. ¿Qué operación figura en el informe del portero? | CB06-07.pdf · El portero abrió la sala técnica al servicio de mantenimiento. La visita se registró bajo W4. |
| 8. ¿Qué operación corresponde a Casa C? | CB06-08.png · En marzo están registrados W4 en Casa B y W5 en Casa C. Las operaciones pertenecen a distintas instalaciones. |
| 9. ¿A partir de qué mes rige el cambio? | CB06-09.md · A partir de abril rige una nueva tarifa fija. Para marzo sigue siendo válida la cláusula anterior. |
| 10. ¿Qué tres características deben compararse? | CB06-10.docx · Antes de una consulta, verificar conjuntamente instalación, mes y número de mantenimiento. Los precios de desplazamiento por sí solos no son prueba de una doble facturación. |
| 11. ¿Quién encargó un segundo desplazamiento? | No respaldado en los materiales del ejercicio. |
| 12. ¿Cuándo se recibió una abono? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB06-01.pdf · Contrato de mantenimiento V1

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB06-11.pdf · Borrador de verificación · En el borrador el desplazamiento de W4 se marcó como desplazamiento adicional. Al borrador no se adjunta ningún encargo independiente.

**Desviación o evidencia faltante** · CB06-12.pdf · Consulta al proveedor · Rogamos asignen la partida de desplazamiento a una intervención. Hasta ahora no se ha registrado ninguna respuesta.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

Edificio B en marzo. El contrato V1 incluye el desplazamiento para el mantenimiento W4. El informe V2 confirma W4. La factura V3 cobra además 85 EUR de desplazamiento.

La administración aclara los 85 EUR con el proveedor. La asignación a W4 justifica una consulta, aún no una reducción.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Gestión de edificios

**Identificación del caso** · Edificio, periodo y prestación

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Partidas registradas dos veces para revisión

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
