# 12 casos prácticos con varios agentes

¿Qué tarea le quita tiempo a su equipo cada semana? Elija un caso y pruébelo primero con los datos ficticios del encargo. No necesita archivos propios.

## ¿Qué tarea desea resolver?

Elija abajo su área. Los casos breves funcionan directamente en el chat. En las páginas de ejercicio enlazadas encontrará archivos, roles y preguntas de control para trabajar con bases de conocimiento propias.

| Taller práctico | Pregunta | Variable medida |
| --- | --- | --- |
| [Compras](multi-agent-use-cases/supplier-change.md) | ¿Qué componentes deberíamos revisar de nuevo ante un cambio? | Artículos sin prueba correspondiente |
| [Mantenimiento](multi-agent-use-cases/maintenance-handover.md) | ¿Cuál de las dos bombas de aspecto idéntico fue modificada? | Consultas del sustituto hasta elegir bien la pieza |
| [Ventas](multi-agent-use-cases/tender-check.md) | ¿Qué partida aún no podemos ofrecer de forma vinculante? | Requisitos abiertos antes de presentar la oferta |
| [Servicio](multi-agent-use-cases/service-diagnosis.md) | ¿El nuevo defecto tiene la misma causa que el último? | Casos con solución documentada en la primera conversación |
| [Despacho de abogados](multi-agent-use-cases/legal-offers.md) | ¿Qué importes se ofrecieron realmente? | Borradores clasificados erróneamente como oferta |
| [Inmobiliaria](multi-agent-use-cases/property-charges.md) | ¿Qué prestación se facturó dos veces? | Partidas registradas dos veces para revisión |
| [Recursos humanos](multi-agent-use-cases/onboarding.md) | ¿Cómo detecta una nueva compañera que el proceso estándar no cubre su caso? | Excepciones detectadas correctamente en una prueba a ciegas |
| [Construcción](multi-agent-use-cases/construction-changes.md) | ¿Qué prestación cambió respecto al estado encargado? | Cambios sin encargo asignado |
| [Logística](multi-agent-use-cases/freight-handover.md) | ¿En qué punto de entrega está documentada la primera desviación? | Tiempo hasta el expediente de pruebas completo |
| [TI](multi-agent-use-cases/it-instructions.md) | ¿Qué instrucción de trabajo debemos revisar tras la actualización? | Pasos obsoletos tras la actualización |
| [Calidad](multi-agent-use-cases/quality-check.md) | ¿Se verificó la medida correctiva en el siguiente lote? | Medidas sin reverificación documentada |
| [Atención al cliente](multi-agent-use-cases/customer-promises.md) | ¿Qué compromisos de la última conversación siguen abiertos? | Compromisos con estado sin aclarar |

[Los doce paquetes de ejercicio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/Company-Brain-es-144.zip) · [Tiempo dedicado y proyecto piloto](multi-agent-use-cases/pilot.md)

## Inicio con dos agentes

1. Abra un chat nuevo en Company Brain. Seleccione bajo el campo de entrada el agente para investigación exhaustiva. Copie el encargo completo de un ejemplo en el campo de entrada y envíelo.
2. Abra las llamadas a herramientas y compruebe si ambas subtareas están completas. Dos párrafos solos no prueban una delegación. Si falta la función, ejecute las dos comprobaciones en chats separados y compare los resultados usted mismo.

Las capturas muestran el encargo completo o un fragmento. Copie el texto íntegro del bloque de código. El cambio de proveedor incluye una respuesta real del entorno de prueba. Compare los resultados con las respuestas de referencia. Su equipo decide qué aprobar.

[Cómo funciona la colaboración de los agentes](multi-agent.md) · [Configurar una base de conocimiento con archivos de ejemplo](knowledge-transfer.md)

## 1. Compras · Cambio de proveedor

¿Qué componentes deberíamos revisar de nuevo ante un cambio?

**Documentos para la prueba práctica** · Lista de materiales, notificación de cambio, lista de aprobaciones

**Encargo para copiar**

```text
¿Qué componentes deberíamos revisar de nuevo ante un cambio?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
La lista de materiales S1 indica D7/A. El cambio S2 sustituye D7/A por D7/B. La aprobación S3 solo menciona D7/A.
Agente A · Relacione los números de artículo antiguos con los nuevos. Marque las asignaciones sin aclarar.
Agente B · Determine a qué número de artículo y revisión corresponde cada aprobación.
Espere a ambos. Conecte los resultados mediante Artículo y revisión. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-1.png" alt="Cambio de proveedor · En el chat antes de enviar"><figcaption><p>Cambio de proveedor · En el chat antes de enviar</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-es-13.png" alt="Respuesta real de la prueba de cambio de proveedor. La aprobación solo menciona D7/A."><figcaption><p>Respuesta real de la prueba de cambio de proveedor. La aprobación solo menciona D7/A.</p></figcaption></figure>

**Respuesta de referencia** · Falta la aprobación para D7/B. Compras consulta la nueva revisión antes de pedir.

* Responsable · Compras y dirección de calidad
* Variable medida · Artículos sin prueba correspondiente

## 2. Mantenimiento · Asegurar el conocimiento antes de la jubilación

¿Cuál de las dos bombas de aspecto idéntico fue modificada?

**Documentos para la prueba práctica** · Acta de entrega, libro de mantenimiento, lista de repuestos

**Encargo para copiar**

```text
¿Cuál de las dos bombas de aspecto idéntico fue modificada?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
El traspaso H1 menciona P7-12 y P7-13. El libro de mantenimiento H2 registra la modificación de P7-13. Según H3, solo la bomba modificada necesita D8 en lugar de D7.
Agente A · Busque apodos y números de serie asociados. Indique los casos dudosos.
Agente B · Asocie a cada número de serie la última modificación documentada y el repuesto adecuado.
Espere a ambos. Conecte los resultados mediante Número de serie. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-2.png" alt="Asegurar el conocimiento antes de la jubilación · En el chat antes de enviar"><figcaption><p>Asegurar el conocimiento antes de la jubilación · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · P7-13 necesita D8. El sustituto comprueba el número de serie en el equipo antes de pedir la pieza.

* Responsable · Jefe de turno
* Variable medida · Consultas del sustituto hasta elegir bien la pieza

## 3. Ventas · Licitación

¿Qué partida aún no podemos ofrecer de forma vinculante?

**Documentos para la prueba práctica** · Catálogo de prestaciones, fichas de producto, adendas

**Encargo para copiar**

```text
¿Qué partida aún no podemos ofrecer de forma vinculante?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
La partida 14 exige según T1 al menos 60 litros por minuto. La ficha T2 documenta 55 litros por minuto. La adenda T3 solo cambia el color.
Agente A · Extrae todos los requisitos obligatorios con número de partida y unidad.
Agente B · Busque en las fichas de producto autorizadas el valor documentado y la unidad.
Espere a ambos. Conecte los resultados mediante Partida y unidad. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-3.png" alt="Licitación · En el chat antes de enviar"><figcaption><p>Licitación · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · Faltan 5 litros por minuto para la partida 14. Ventas busca una alternativa antes de comprometer la prestación.

* Responsable · Dirección de ventas
* Variable medida · Requisitos abiertos antes de presentar la oferta

## 4. Servicio · Reclamación

¿El nuevo defecto tiene la misma causa que el último?

**Documentos para la prueba práctica** · Tickets de incidencia, notas de versión, informes de uso

**Encargo para copiar**

```text
¿El nuevo defecto tiene la misma causa que el último?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
El ticket F1 informa de E7 en el modelo M4 con versión 3.2. El informe F2 describe E7 en M4 con versión 3.1 tras un corte de cable. Falta una prueba para 3.2.
Agente A · Compare síntomas, serie de producto y estado de software. Trate las similitudes como pistas.
Agente B · Compruebe qué medidas se documentaron para exactamente este estado y si el defecto volvió.
Espere a ambos. Conecte los resultados mediante Serie de producto y versión. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-4.png" alt="Reclamación · En el chat antes de enviar"><figcaption><p>Reclamación · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · El código de error coincide. Para la versión más reciente la causa sigue abierta. Servicio solicita el acta de ensayo.

* Responsable · Dirección de servicio
* Variable medida · Casos con solución documentada en la primera conversación

## 5. Despacho de abogados · Preparar una propuesta de acuerdo

¿Qué importes se ofrecieron realmente?

**Documentos para la prueba práctica** · Carta del abogado, borrador, nota interna de un solo expediente

**Encargo para copiar**

```text
¿Qué importes se ofrecieron realmente?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Expediente L7 del 12 de mayo. La carta L1 ofrece 8200 EUR sujeto a aprobación. El borrador L2 menciona 9000 EUR. La nota interna L3 menciona 9500 EUR.
Agente A · Liste solo afirmaciones de la otra parte con importe, reserva, fecha y ubicación.
Agente B · Asocie cada importe a una fuente. Distinga el marco interno, el borrador y la carta recibida.
Espere a ambos. Conecte los resultados mediante Número de expediente y estado del documento. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-5.png" alt="Preparar una propuesta de acuerdo · En el chat antes de enviar"><figcaption><p>Preparar una propuesta de acuerdo · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · Solo 8200 EUR proceden de la carta de la otra parte. El despacho revisa la reserva y mantiene el límite interno fuera de la respuesta.

* Responsable · Abogada o abogado responsable
* Variable medida · Borradores clasificados erróneamente como oferta

## 6. Inmobiliaria · Revisar gastos de operación

¿Qué prestación se facturó dos veces?

**Documentos para la prueba práctica** · Contrato de mantenimiento, informes del conserje, facturas

**Encargo para copiar**

```text
¿Qué prestación se facturó dos veces?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Edificio B en marzo. El contrato V1 incluye el desplazamiento para el mantenimiento W4. El informe V2 confirma W4. La factura V3 cobra además 85 EUR de desplazamiento.
Agente A · Determine por edificio las prestaciones incluidas en la tarifa fija.
Agente B · Asocie a las prestaciones adicionales facturadas los informes de servicio.
Espere a ambos. Conecte los resultados mediante Edificio, periodo y prestación. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-6.png" alt="Revisar gastos de operación · En el chat antes de enviar"><figcaption><p>Revisar gastos de operación · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · La administración aclara los 85 EUR con el proveedor. La asignación a W4 justifica una consulta, aún no una reducción.

* Responsable · Gestión de edificios
* Variable medida · Partidas registradas dos veces para revisión

## 7. Recursos humanos · Incorporación de personal

¿Cómo detecta una nueva compañera que el proceso estándar no cubre su caso?

**Documentos para la prueba práctica** · Traspaso revisado, instrucción de trabajo, casos de excepción anonimizados

**Encargo para copiar**

```text
¿Cómo detecta una nueva compañera que el proceso estándar no cubre su caso?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
La instrucción A1 permite reenvío tras verificar la dirección. El traspaso A2 exige consultar si la dirección de entrega difiere. El caso A3 menciona una nueva dirección de entrega.
Agente A · Cree a partir de la instrucción de trabajo vigente los pasos normales.
Agente B · Encuentre en los registros de casos los rasgos que dispararon una consulta.
Espere a ambos. Conecte los resultados mediante Paso del proceso. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-7.png" alt="Incorporación de personal · En el chat antes de enviar"><figcaption><p>Incorporación de personal · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · La nueva compañera detecta la excepción y aclara la dirección antes de enviar. La jefatura de equipo completa la instrucción tras la revisión.

* Responsable · Jefatura de equipo
* Variable medida · Excepciones detectadas correctamente en una prueba a ciegas

## 8. Construcción · Revisar una adenda

¿Qué prestación cambió respecto al estado encargado?

**Documentos para la prueba práctica** · Catálogo de prestaciones, orden de cambio, diario de obra

**Encargo para copiar**

```text
¿Qué prestación cambió respecto al estado encargado?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Encargo B8, partida 6. El catálogo B1 indica 40 m. La orden de cambio B2 lo eleva a 45 m. El diario B3 documenta el 14 de mayo 48 m.
Agente A · Liste por separado las cantidades pedidas originalmente y las partidas modificadas.
Agente B · Busque la ejecución realmente documentada con fecha. Marque las pruebas que falten.
Espere a ambos. Conecte los resultados mediante Encargo y partida. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-8.png" alt="Revisar una adenda · En el chat antes de enviar"><figcaption><p>Revisar una adenda · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · La dirección de obra busca el encargo para los 3 m adicionales. Los 40 m pedidos originalmente son la base equivocada para esta diferencia.

* Responsable · Dirección de proyecto
* Variable medida · Cambios sin encargo asignado

## 9. Logística · Daño en el transporte

¿En qué punto de entrega está documentada la primera desviación?

**Documentos para la prueba práctica** · Lista de empaque, conocimiento de transporte, acta de recepción, descripciones de imágenes

**Encargo para copiar**

```text
¿En qué punto de entrega está documentada la primera desviación?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Envío S9. La lista P1 indica a las 08 h 12 cajas. El conocimiento P2 indica a las 09 h 12. La recepción P3 cuenta a las 14 h 11. Falta un control intermedio.
Agente A · Cree una línea de tiempo por número de envío con cantidad y estado.
Agente B · Compruebe la primera desviación y liste todos los huecos en la cadena de entrega. No deduzca responsabilidades.
Espere a ambos. Conecte los resultados mediante Número de envío y momento. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-9.png" alt="Daño en el transporte · En el chat antes de enviar"><figcaption><p>Daño en el transporte · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · El primer registro que acredita la falta de una caja es el de las 14 h. Logística solicita el comprobante de entrega. No se sabe cuándo se perdió la caja.

* Responsable · Equipo de reclamaciones
* Variable medida · Tiempo hasta el expediente de pruebas completo

## 10. TI · Cambio de versión

¿Qué instrucción de trabajo debemos revisar tras la actualización?

**Documentos para la prueba práctica** · Notas de versión, guías internas, casos de soporte depurados

**Encargo para copiar**

```text
¿Qué instrucción de trabajo debemos revisar tras la actualización?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
La versión R4 renombra en la nota I1 la opción Envío inmediato a Envío directo. La guía I2 usa en el paso 3 Envío inmediato. El ticket I3 remite al paso 3.
Agente A · Liste los ajustes modificados con la denominación anterior y la nueva.
Agente B · Busque guías y casos con las denominaciones antiguas. Indique cada paso afectado.
Espere a ambos. Conecte los resultados mediante Versión y ajuste. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-10.png" alt="Cambio de versión · En el chat antes de enviar"><figcaption><p>Cambio de versión · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · Redacción actualiza el paso 3 y revisa la referencia en el caso de soporte. Pide a una persona nueva que encuentre la opción.

* Responsable · Responsables de producto
* Variable medida · Pasos obsoletos tras la actualización

## 11. Calidad · Desviación recurrente

¿Se verificó la medida correctiva en el siguiente lote?

**Documentos para la prueba práctica** · Actas de inspección, lista de medidas, informe de seguimiento

**Encargo para copiar**

```text
¿Se verificó la medida correctiva en el siguiente lote?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Lote Q8, medida M2. El informe Q1 exige un cambio de filtro antes del 15 de junio. Q2 informa el 12 de junio como realizado. Para el lote siguiente Q9 falta en Q3 un valor medido.
Agente A · Determine por desviación la medida acordada y la fecha objetivo.
Agente B · Busque en el informe de seguimiento la prueba de eficacia. Una sola nota de cierre no basta.
Espere a ambos. Conecte los resultados mediante Lote e ID de medida. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-11.png" alt="Desviación recurrente · En el chat antes de enviar"><figcaption><p>Desviación recurrente · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · El cambio de filtro está documentado. Control de calidad solicita para Q9 el valor medido antes de confirmar la eficacia.

* Responsable · Dirección de calidad
* Variable medida · Medidas sin reverificación documentada

## 12. Atención al cliente · Renovación de contrato

¿Qué compromisos de la última conversación siguen abiertos?

**Documentos para la prueba práctica** · Acta de la conversación, contrato, adenda, informe de prestaciones

**Encargo para copiar**

```text
¿Qué compromisos de la última conversación siguen abiertos?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Cliente K4. El acta K1 menciona el deseo de soporte diario. La adenda K2 confirma informes semanales. La prueba de prestaciones K3 solo contiene el informe mensual.
Agente A · Distinga deseo del cliente, declaración oral y compromiso confirmado por escrito.
Agente B · Compruebe para qué compromisos por escrito existe una prueba de prestación.
Espere a ambos. Conecte los resultados mediante Identificación del cliente y prestación. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-es-12.png" alt="Renovación de contrato · En el chat antes de enviar"><figcaption><p>Renovación de contrato · En el chat antes de enviar</p></figcaption></figure>

**Respuesta de referencia** · El gestor de cuenta consulta por los informes semanales. Para el soporte diario aquí solo hay un deseo.

* Responsable · Responsable de cuenta
* Variable medida · Compromisos con estado sin aclarar

## Del ejemplo a la prueba piloto propia

Cree una base de conocimiento propia para la prueba. Incluya solo documentos autorizados. Sustituya en el encargo los datos ficticios por una referencia a esta colección. Pida para cada resultado el archivo y la ubicación exacta.

Elimine en una copia de prueba una prueba documental. ¿Se detecta el hueco? Compare también un caso con datos contradictorios. Pida a una segunda persona que revise las afirmaciones contra los originales.

Mida los minutos por caso antes y después de la prueba, incluida la revisión de fuentes y el retrabajo. Con 24 casos al mes y 15 en lugar de 20 minutos por caso, el equipo ahorra 120 minutos. Es un ejemplo de cálculo. Anote también excepciones no detectadas y falsas alarmas.

[Cómo funciona la colaboración de los agentes](multi-agent.md) · [Configurar una base de conocimiento con archivos de ejemplo](knowledge-transfer.md)
