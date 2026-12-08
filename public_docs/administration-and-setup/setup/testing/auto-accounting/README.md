# Contabilidad Automática de Prueba

La Contabilidad Automática necesita un módulo habilitado, datos maestros de contabilidad y una factura con importes o líneas de posición utilizables. Esta guía separa la configuración que puede comprobar antes de abrir una factura de las comprobaciones que requieren una conexión a LN o M3 configurada.

## Comprobar la configuración del módulo

1. Abra **Ajustes → Módulo → Pedido y Finanzas** (grupo **Procesamiento de Documentos** de la barra lateral) y expanda la tarjeta **Contabilidad automática**. Cada cambio de esta página se guarda al instante.
2. Elija el **Tipo** de su sistema conectado (**LN** o **M3**). Active **Contabilidad automática** solo cuando los datos maestros y la conexión necesarios estén listos.
3. Cuando esté activada, seleccione la lista de **Cuentas** y las listas de dimensiones adecuadas para su sistema. Para LN, los campos visibles son **Rango de dimensiones** y **Nombre de la lista de dimensiones**. Para M3 son **Rango de dimensiones**, **Dimension General Dropdown** y **PO Account List Name**. Use **Líneas contables claras al editar datos fiscales.** solo si se debe pedir a los usuarios que eliminen las líneas contables existentes cada vez que cambie el importe neto, el código de impuesto o el país de impuesto de una línea de impuestos.

<figure><img src="../../../../.gitbook/assets/testing-auto-accounting-off-es-20261010.png" alt="Ajustes del módulo Pedido y Finanzas en español con la Contabilidad automática desactivada y el Tipo establecido en LN"><figcaption><p>La contabilidad automática está desactivada en la organización de prueba de Sandbox en español.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-es.png" alt="La tarjeta Contabilidad automática con el interruptor activado y el Tipo M3, que muestra las listas Cuentas, Rango de dimensiones, Dimension General Dropdown y PO Account List Name y el interruptor Líneas contables claras al editar datos fiscales."><figcaption><p>Los campos que se muestran cuando Contabilidad automática está activada y el tipo es M3.</p></figcaption></figure>

## Probar con una factura configurada

Use una factura cuyas líneas de posición y datos maestros de contabilidad estén disponibles. Ábrala en la pantalla de validación y seleccione **Contabilidad automática**. Si la acción no aparece, compruebe la configuración del módulo y si esta factura es elegible. Valide la factura antes de navegar; la aplicación guarda y valida cuando se selecciona la acción.

En la pantalla de contabilidad, verifique lo siguiente con sus propios datos de LN o M3:

1. Ejecute **Validate Setup** donde esté disponible y resuelva la configuración de cuentas o dimensiones que falte antes de continuar. Un resultado verde solo describe las comprobaciones de su entorno.
2. Compruebe si la factura debe asignarse por su **total** o por **líneas de posición individuales**. Compare los importes de contabilidad con la factura original.
3. Si divide un importe, seleccione la cuenta prevista para cada línea dividida. Introduzca importes o porcentajes y compruebe que los valores asignados suman el importe principal. Añada o elimine una línea solo cuando sea necesario.
4. Revise cualquier **Unsettled amount** o advertencia de validación y corríjala antes de guardar o exportar. Confirme el resultado en el sistema conectado por separado.

### Trabajar con líneas de posición

Cada línea de posición de la pantalla de contabilidad lleva un botón **remove** en su columna de acciones, de modo que se puede quitar de la contabilización una línea de posición principal y no solo las filas divididas que hay debajo. Al quitar una línea, los totales se recalculan de inmediato: compruebe después el **Unsettled amount** y asegúrese de que sigue coincidiendo con la factura.

Las líneas que añade se numeran a continuación de la línea a la que pertenecen: una línea añadida bajo la posición 1 pasa a ser **1.1**, la siguiente **1.2**. La numeración indica de un vistazo qué filas divididas pertenecen a qué línea de posición cuando una posición se reparte entre varias cuentas.

### Vaciar una dimensión opcional

Una dimensión que ya ha rellenado puede dejarse de nuevo en blanco: abra la dimensión y utilice su control de borrado. Esto funciona solo con dimensiones **opcionales**. Una dimensión obligatoria para su configuración, o una de solo lectura, conserva su valor y no ofrece control de borrado: rellénela con el valor correcto en lugar de intentar vaciarla.

La organización de prueba de Sandbox utilizada para las capturas de pantalla anteriores no tiene configuradas listas de cuentas y dimensiones ni líneas de posición de factura para este flujo. Por lo tanto, la pantalla de contabilidad, la división, los controles de líneas de posición y de dimensiones descritos arriba y la exportación **no se probaron ni se muestran aquí**. No utilice las capturas de configuración como prueba de que la contabilidad o la exportación tuvieron éxito.

Para la configuración específica del sistema, continúe con la [guía de LN](ln.md) o la [guía de M3](m3.md).
