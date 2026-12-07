# Scripts de Ejemplo

Estos ejemplos muestran tareas típicas de scripts en el procesamiento de documentos. Cada uno incluye una breve descripción, el disparador al que está destinado, el script completo, una explicación y las funciones que utiliza.

{% hint style="warning" %}
**Adáptelos antes de usarlos.** Los ejemplos son puntos de partida, no soluciones terminadas. Los nombres de campo (por ejemplo `supplier_id`, `purchase_order`, `net_amount`), los nombres de tablas y columnas, las tablas de búsqueda, los grupos de usuarios, los umbrales, las monedas y los códigos fiscales son marcadores de posición que debe ajustar a su propio tipo de documento y organización. Pruebe cada script en una organización de prueba con documentos representativos antes de activarlo para documentos reales.
{% endhint %}

## Dónde se crean los scripts

Los scripts pertenecen a un tipo de documento. Abra **Ajustes → Tipos de documentos** (grupo **Procesamiento de documentos**), seleccione **Scripts** en el tipo de documento y use **Nuevo**. El **Trigger** que elija allí decide cuándo se ejecuta el script. Consulte [Activación y administración de scripts](../../script-activation-and-management.md) y [Prueba de scripts](../../testing-scripts.md).

## Disparadores

Los nombres de disparador siguientes son los que ofrece el editor de scripts, con una excepción: `ON_AUTO_LOOKUP_POPULATION` lo inicia el sistema cuando una búsqueda rellena campos y **no se puede seleccionar** en el editor. Los ejemplos usan sobre todo `AFTER_FORMATTING` y `ON_FIELD_CHANGE`.

| Disparador | Cuándo se ejecuta el script |
| --- | --- |
| `AFTER_EXTRACTION` | Después de extraer los valores del documento. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Antes o después del paso de transformación. |
| `BEFORE_PO_MATCHING` | Antes de la conciliación de pedidos. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Antes o después del paso de validación. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Antes o después de dar formato a los valores (fechas, importes). `AFTER_FORMATTING` es la opción habitual para comprobaciones y cálculos en documentos recién procesados; se ejecuta una vez por ejecución de procesamiento. |
| `ON_FIELD_CHANGE` | Cada vez que un usuario cambia un campo en la pantalla de validación, de modo que reglas como «obligatorio si» se mantienen actualizadas mientras se trabaja. |
| `ON_TABLE_CHANGE` | Cada vez que un usuario cambia una tabla. |
| `ON_AUTO_LOOKUP_POPULATION` | Cuando una búsqueda rellena campos automáticamente. No se puede seleccionar en el editor. |
| `ON_SAVE` | Cuando un usuario guarda el documento. |
| `APPROVAL` | En el paso de aprobación. |
| `ALL` | En la mayoría de los puntos de disparo, y siempre después de los scripts del disparador específico. Úselo con cuidado, porque el script se ejecuta entonces con mucha frecuencia. |

## Ejemplos por Caso de Uso

### Validación de datos
- [Validación de Proveedor por Lookup](lookup-supplier-validation.md) — Validar el proveedor frente a los datos maestros
- [Validación de Suma de Tabla](table-sum-validation.md) — Comprobar que los totales de línea coinciden con el importe neto

### Automatización
- [Coincidencia Automática de OC](auto-po-matching.md) — Iniciar la conciliación automática de pedidos
- [Auto-Exportación por Condiciones](status-auto-export.md) — Omitir la validación para facturas de bajo riesgo (usar con cuidado)
- [Cálculo de Fecha de Vencimiento](due-date-calculation.md) — Calcular condiciones de pago y omitir fines de semana

### Reglas de negocio
- [Detección de Código Fiscal](tax-code-detection.md) — Derivar un código fiscal del texto del documento y de los importes
- [Tarea por Monto Elevado](task-high-amount.md) — Crear una tarea de aprobación para facturas grandes
- [Campos Obligatorios Dinámicos](dynamic-required-fields.md) — Cambiar los campos obligatorios según la moneda

### Búsqueda de texto completo y vectorial
Estos ejemplos necesitan que la búsqueda de texto completo esté habilitada para su organización (consulte [Funciones de Búsqueda Fulltext y Vectorial](../fulltext-search-functions.md)).
- [Detección de Facturas Duplicadas](duplicate-invoice-detection.md) — Encontrar posibles facturas duplicadas
- [Detección de Documentos Similares](similar-document-detection.md) — Mostrar un aviso para documentos muy similares
- [Búsqueda de Texto de Cumplimiento](compliance-text-search.md) — Usar el archivo para encontrar proveedores que usaron antes una frase de cumplimiento
- [Validación de Proveedor ERP](erp-vendor-validation.md) — Validar el proveedor frente a los datos maestros del ERP
- [Completar Campos desde el Historial](fill-missing-fields-from-history.md) — Sugerir un nombre de proveedor a partir de documentos anteriores

### Más ejemplos
- [Cálculo de Cargos Totales](calculating-total-charges-script-for-docbits-1.md) — Sumar importes de flete y embalaje
- [Eliminar Líneas Vacías](delete-lines-with-empty-quantity-and-amount.md) — Eliminar filas vacías y comprobar el importe neto
- [Formatear y Combinar Campos](more-examples.md) — Rellenar números de referencia, construir números de factura extendidos
- [USD como Moneda Predeterminada](usd-as-default-currency.md) — Establecer y comprobar una moneda predeterminada
