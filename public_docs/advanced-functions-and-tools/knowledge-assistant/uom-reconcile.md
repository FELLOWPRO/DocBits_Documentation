# Solicitar en el chat una explicación de las diferencias en unidades de medida

Si la cantidad, la unidad o el precio de una factura no coinciden con el pedido, la recepción de mercancías o el conocimiento de embarque, Company Brain puede decirte **por qué**. Preguntas por una sola factura. El asistente compara factura, pedido, recepción de mercancías y conocimiento de embarque línea por línea, lo convierte todo a una unidad base e indica el factor de conversión y de dónde procede. Sin esta función tendrías que comprobar dos o tres lugares por tu cuenta.

{% hint style="info" %}
Esta función es opcional y está **desactivada de forma predeterminada**. Un administrador la activa por organización (consulta [Configurar la conciliación de unidades de medida](uom-reconcile-setup.md)). Si el asistente no compara los documentos, pregunta a tu administrador si **Unit of measure reconcile** está activado.
{% endhint %}

{% hint style="info" %}
Los ejemplos de esta página utilizan **documentos de demostración inventados**. Los valores se recalcularon en las pruebas automatizadas de la función. Cómo se comporta la función con tus documentos y en tu entorno no se trata en esta página.
{% endhint %}

## Qué obtienes

Para una factura, el asistente compara, en cada línea de la factura, la **cantidad, la unidad, el precio por unidad y el total** entre estos documentos:

1. **Factura**
2. **Pedido**
3. **Recepción de mercancías**
4. **Conocimiento de embarque**

Convierte cada documento a una **unidad base** e indica el **factor de conversión** con su **fuente**. También indica la **tolerancia** que aplicó y los **ID de documento** que utilizó como fuentes.

El asistente puede notificar estos tipos de desviación:

| Desviación | Significado |
| --- | --- |
| Unidad | Los documentos usan unidades distintas, por ejemplo cajas frente a unidades. |
| Tamaño de envase | La misma unidad contiene una cantidad distinta, por ejemplo una caja de 40 lb en el pedido y una caja de 50 lb en la entrega. |
| Cantidad | La cantidad difiere tras la conversión, fuera de la tolerancia. |
| Precio por unidad | El precio por unidad base difiere fuera de la tolerancia. Un precio por caja distinto con el mismo precio por unidad base **no** es una desviación de precio. |
| Importe | El total difiere aunque la cantidad y el precio por unidad coincidan. |
| Conflicto de factor | El factor almacenado para el artículo contradice la tabla estándar, por ejemplo un galón británico frente al galón estadounidense. No se compara nada con este factor y el asistente lo indica. |

Cuando DocBits los tiene, la respuesta contiene además:

* el **motivo de coincidencia** que DocBits registró para la línea en el PO match, o «not logged» si no hay ninguno,
* el **historial de entregas** del proveedor para el artículo, para que se haga visible un cambio de tamaño de envase.

## Cómo preguntar

1. Abre **Company Brain** → **Chat**.
2. Elige el agente **Smart Reasoning** debajo del campo de entrada. Consulta [Elegir el agente adecuado](choose-the-right-agent.md).
3. Pregunta por una factura e indica el **número de factura**, el **nombre de archivo** o el **ID de documento**.

Ejemplos de preguntas:

* «¿Por qué no coinciden las cantidades de la factura FB-INV-1001B?»
* «¿Por qué la factura FB-INV-1002 no coincide con la recepción de mercancías?»
* «La factura FB-INV-1007B ha fallado. ¿Ha cambiado el proveedor el tamaño de la caja respecto a entregas anteriores?»
* «¿Por qué se marcó el precio de la factura FB-INV-1008?»

El asistente necesita **una factura**. Si varias facturas encajan con tus datos, las enumera y pregunta a cuál te refieres. Esta función no responde a una pregunta sobre muchas facturas a la vez. Consulta [Límites](#limits).

## Cómo leer la respuesta

Una respuesta tiene siempre los mismos componentes. La redacción varía de un caso a otro.

* **Documentos por línea.** Cantidad, unidad, precio por unidad y total de cada documento, con el ID de documento.
* **Unidad base y factor.** Cada cantidad se muestra convertida a la unidad base. El asistente indica el factor y su fuente (consulta [De dónde procede el factor](#where-the-factor-comes-from)).
* **Tipo de desviación.** Uno o varios de los tipos de la tabla anterior, o ninguna desviación.
* **Tolerancia.** El valor, si es un porcentaje o un valor absoluto, y de dónde procede.
* **Veredicto.** Para cada línea: sin desviación, dentro de la tolerancia (solo difieren las unidades o el resto es redondeo), desviación o no verificable.
* **Fuentes.** Los ID de los documentos que utilizó el asistente.

<a href="#where-the-factor-comes-from" id="where-the-factor-comes-from"></a>

### De dónde procede el factor

| Fuente | Significado |
| --- | --- |
| Maestro de artículos | La unidad base y el factor almacenados para el artículo en la línea del pedido. |
| Conocimiento de embarque | Deducido del conocimiento de embarque, por ejemplo cantidad neta por pieza. El asistente lo marca como **derived**. |
| Recepción de mercancías | Deducido de la recepción de mercancías. El asistente lo marca como **derived**. |
| Conversión estándar | Una tabla fija de peso (lb, kg, oz, g) y volumen (gal, l, ml). |

El orden en que el asistente confía en las fuentes:

* Para la **línea del pedido**: maestro de artículos, después la tabla estándar y después la entrega.
* Para **factura, recepción de mercancías y conocimiento de embarque**: conocimiento de embarque, después maestro de artículos y después la tabla estándar.

Un factor que se dedujo **solo de la recepción de mercancías** no puede confirmar esa misma recepción de mercancías. El asistente dice entonces **«not verifiable»** para esa comparación y no la da por correcta. Si no se conoce ningún factor, ves **«factor not determinable»**. El asistente nunca adivina un factor.

### Tolerancia

El asistente lee las tolerancias de DocBits, igual que el PO match:

* **Cantidad y precio unitario:** la tolerancia del artículo y, si no existe, el ajuste del tipo de documento **INVOICE**. El ajuste del tipo de documento solo cuenta si la tolerancia está activada allí.
* **Total:** la tolerancia total del tipo de documento INVOICE y, si no existe, los ajustes de redondeo de la organización.

Si tu organización no ha configurado ninguna de ellas, el asistente utiliza un **valor estándar** del 0,1 por ciento para la cantidad y el precio unitario y de 2,00 para el total, y lo marca como **«Standard»** en la respuesta. La respuesta indica el valor, su unidad y su fuente.

## Ejemplos

Los valores proceden de documentos de demostración inventados. Todos los importes están en USD.

### Ejemplo 1: tamaño de envase, caja de 40 lb frente a caja de 50 lb

Factura FB-INV-1001B: 80 cajas (CS) a 97,50. Pedido FB-PO-1001B: 100 CS a 78,00. El maestro de artículos indica 1 CS = 40 lb. El proveedor envió cajas de 50 lb.

| Documento | Cantidad | Precio por unidad | Total | Factor | Cantidad base |
| --- | ---: | ---: | ---: | --- | ---: |
| Factura FB-INV-1001B | 80 CS | 97,50 | 7.800,00 | 50 lb por CS, conocimiento de embarque (derived) | 4.000 lb |
| Pedido FB-PO-1001B | 100 CS | 78,00 | 7.800,00 | 40 lb por CS, maestro de artículos | 4.000 lb |
| Recepción de mercancías FB-GR-1001B | 4.000 lb | | | unidad base | 4.000 lb |
| Conocimiento de embarque FB-BOL-1001B | 80 cajas, neto 4.000 lb | | | | 4.000 lb |

* Tipos de desviación: **Unidad** y **Tamaño de envase** («40 lb en el maestro de artículos, 50 lb según el conocimiento de embarque»).
* El precio por lb es 1,95 en la factura y en el pedido. Esto **no es una desviación de precio**.
* El asistente muestra también lo que daría el factor del maestro de artículos: 80 x 40 lb = 3.200 lb.
* Veredicto: **desviación** (tamaño de envase).

### Ejemplo 2: cajas frente a unidades, factor solo de la recepción de mercancías

Factura FB-INV-1002: 50 CS a 42,00, total 2.100,00. La recepción de mercancías FB-GR-1002 registra 300 unidades (EA). El conocimiento de embarque indica 50 cajas. No hay ningún factor almacenado en el maestro de artículos.

* El asistente deduce 1 CS = 6 EA de la entrega y lo marca como **derived**: 50 CS = 300 EA, 42,00 por CS = 7,00 por EA.
* Tipo de desviación: **Unidad**.
* Como el factor procede solo de la recepción de mercancías, no puede confirmarla. El veredicto es **not verifiable**.
* Un administrador puede mantener la unidad base y el factor en el maestro de artículos, de modo que el factor no tenga que deducirse de la entrega. Consulta [Configurar la conciliación de unidades de medida](uom-reconcile-setup.md).

### Ejemplo 3: kilogramo frente a libra, redondeo

Factura FB-INV-1003: 1.200 kg a 5,80, total 6.960,00. Pedido FB-PO-1003: 2.646 lb a 2,63, total 6.958,98. Recepción de mercancías FB-GR-1003: 2.645 lb.

* Fuente del factor: **conversión estándar** (no deducido). 1.200 kg = 2.645,55 lb.
* Precio por lb: 2,63 en la factura (5,80 por kg) y 2,63 en el pedido.
* El total difiere en 1,02. Con la tolerancia estándar de 2,00 queda dentro de la tolerancia.
* Tipo de desviación: **Unidad**. Veredicto: **dentro de la tolerancia**. Todas las comparaciones de cantidad están también dentro de la tolerancia.

### Ejemplo 4: el proveedor cambió el tamaño del envase

Factura FB-INV-1007B: 120 cajas de cartón (CTN) a 60,00. Pedido: 100 CTN a 72,00, maestro de artículos 1 CTN = 30 lb. Recepción de mercancías FB-GR-1007B: 3.000 lb. Una entrega anterior del mismo proveedor, FB-GR-1007A, tenía cajas de 30 lb.

* El precio por lb es 2,40 en la factura y en el pedido.
* Tipos de desviación: **Unidad** y **Tamaño de envase**.
* A partir del historial de entregas, el asistente añade: «entrega anterior FB-GR-1007A: 1 CTN = 30 lb, ahora 25 lb».
* Veredicto: **desviación** (tamaño de envase). El peso y el precio por lb son los mismos; solo cambió el tamaño de la caja.

## Qué significan «not logged» y «not verifiable»

* **not logged:** DocBits no tiene ningún registro del motivo del PO match para esta línea. El asistente no adivina un motivo.
* **not verifiable:** no se pudo convertir o comparar un documento, por ejemplo porque el factor procede solo de la misma recepción de mercancías, la divisa difiere o falta un factor. **No** significa que la línea esté bien.

## Por qué aparece «no invoice found»

Solo ves las facturas de **tu propia vista**. Si tu usuario trabaja en una suborganización, las facturas de otras suborganizaciones **no se encuentran**. El asistente responde entonces que no ha encontrado ninguna factura y no dice si la factura existe en otro lugar. Si esperas que la factura exista, comprueba el número de factura y pregunta a tu administrador en qué organización estás trabajando.

<a href="#limits" id="limits"></a>

## Límites

* **Leer, no modificar.** El asistente explica. No modifica factores de conversión, unidades ni documentos. Una sugerencia de corrección no forma parte de esta función.
* **Una factura por pregunta.** La función trabaja con facturas. Para otros tipos de documento no encuentra un punto de partida.
* **Como máximo 50 líneas de factura y 5 pedidos por pregunta.** Si una factura tiene más, la respuesta lo indica («gaps») y compara solo las primeras.
* **Las entregas parciales, las facturas parciales y las notas de crédito no se valoran como desviación.** Una cantidad inferior al pedido o a la entrega no se notifica como desviación. Las líneas con cantidad o importe negativos (nota de crédito, anulación) no se comparan.
* **Divisa.** La divisa de la factura se compara con la del pedido. Si difiere o se desconoce, el precio y el total **no son comparables**.
* **Sin adivinar números.** Un número que puede leerse de dos maneras, como «12,500», no se compara.
* **Los datos deben existir en DocBits.** El pedido, la recepción de mercancías y el conocimiento de embarque deben estar disponibles en DocBits, por ejemplo mediante la sincronización con el ERP. Si falta un documento, la respuesta lo muestra como una laguna.

## Mensajes que puedes ver

| Mensaje | Qué significa | Qué hacer |
| --- | --- | --- |
| no invoice found | No existe en tu vista ninguna factura con este número, nombre de archivo o ID, o pertenece a otra suborganización. | Comprueba el número o el ID. Pregunta a tu administrador en qué organización estás trabajando. |
| several invoices match | Más de una factura encaja con tus datos. | Indica a cuál te refieres, por ejemplo con el ID de documento. |
| factor not determinable | No se conoce ningún factor de conversión para una unidad. | Pide a tu administrador que mantenga la unidad base y el factor en el maestro de artículos. |
| not verifiable | La comparación no puede hacerse de forma fiable. | Lee el motivo en la respuesta, por ejemplo «factor derived from the same goods receipt». |
| not logged | DocBits no tiene ningún motivo de coincidencia registrado para esta línea. | No hace falta nada. |
| Standard (tolerancia) | No se encontró ninguna tolerancia de tu organización; se aplican los valores estándar. | Pregunta a tu administrador si debe configurarse una tolerancia. |

Consulta también: [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md), [Elegir el agente adecuado](choose-the-right-agent.md), [Solicitar en el chat una explicación de los tiempos de procesamiento de facturas](invoice-processing-times.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).
