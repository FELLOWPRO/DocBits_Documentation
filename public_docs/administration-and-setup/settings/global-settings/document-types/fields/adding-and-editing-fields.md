# Agregando y Editando Campos

Añada un campo cuando un tipo de documento necesite un valor que DocBits no extrae de forma predeterminada, por ejemplo una referencia específica de un cliente o un cargo. Un campo nuevo aparece en la lista de campos del tipo de documento, donde se establecen sus propiedades. El campo se crea en cuanto guarda el cuadro de diálogo.

## Añadir un campo

1. Abra **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Campos** en la tarjeta del tipo de documento.
2. En el grupo al que pertenece el campo (por ejemplo, *Detalles de la factura*), haga clic en **Crear campo**. Se abre el cuadro de diálogo **Detalles del campo de documentos**.
3. Rellene el cuadro de diálogo:

<figure><img src="../../../../../.gitbook/assets/field_basic_configuration_form-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos con Nombre, Título y Seleccionar tipo de campo" width="375"><figcaption><p>El cuadro de diálogo Detalles del campo de documentos.</p></figcaption></figure>

| Entrada | Significado |
| --- | --- |
| **Nombre** | Nombre técnico del campo. Debe empezar por una letra y solo puede contener letras, dígitos y guiones bajos (sin espacios ni otros caracteres especiales), con un máximo de 64 caracteres, y debe ser único. **No se puede cambiar una vez creado el campo.** |
| **Título** | El nombre que ven los usuarios en la interfaz. |
| **Seleccionar tipo de campo** | El tipo de datos, por ejemplo String, Number, Amount, Date, Boolean, Currency, Dropdown, LOV, Barcode, User dropdown o Group dropdown. **No se puede cambiar una vez creado el campo.** |
| **Seleccione la lista de valores** | Obligatorio para el tipo **Dropdown**: la lista que proporciona las opciones. |
| **Código de barras** y **Patrón de código de barras** | Para el tipo **Barcode**: el tipo de código de barras y el patrón que se debe leer. El patrón es obligatorio. |
| **Habilitar elemento de cargas** | Opcional. Asigna el campo a un elemento de costes para que el importe se transmita como un cargo. Cuando está marcado, **Seleccione el mapa de costes** es obligatorio. Consulte [Crear campos con gastos adicionales](new-fields-with-charges.md). |

Los tipos **User dropdown** y **Group dropdown** se almacenan como campos de texto que ofrecen usuarios o grupos de usuarios para su selección.

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos con la lista de tipos de campo desplegada"><figcaption><p>La lista <strong>Seleccionar tipo de campo</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-dropdown-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos con el tipo Dropdown y la lista de valores"><figcaption><p>Con el tipo <strong>Dropdown</strong> hay que elegir una lista de valores.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207-es.png" alt="Cuadro de diálogo Detalles del campo de documentos con el tipo Barcode, el tipo de código de barras y el patrón"><figcaption><p>Con el tipo <strong>Barcode</strong> se indican el tipo de código de barras y el patrón.</p></figcaption></figure>

4. Haga clic en **Guardar**. El campo se crea de inmediato y aparece en su grupo; no necesita **Guardar ajustes** para la creación en sí. **Atrás** cierra el cuadro de diálogo sin crear el campo. Si no se puede crear el campo, el cuadro de diálogo informa de que el nombre del campo ya existe; compruebe las reglas de nombres indicadas arriba.

## Establecer las propiedades de un campo

Las propiedades de un campo, como **Requerido**, **Solo lectura**, **Oculto**, **Forzar la validación**, **Utilizar IA** y los umbrales de **OCR** y **Puntuación de coincidencia**, no forman parte del cuadro de diálogo. Se establecen en la fila del campo, en la lista de campos. Consulte [Configuración de Propiedades de Campo](configuring-field-properties-1.md) y [Validación y puntuación de coincidencia](setting-validation-and-match-score.md).

## Editar un campo

No existe un cuadro de diálogo de edición para un campo existente. El nombre que ven los usuarios es un campo de entrada en la celda **Campos** de la fila; cámbielo allí y haga clic en **Guardar ajustes**. El nombre técnico y el tipo de datos no se pueden cambiar. Si un campo tiene un nombre o un tipo incorrecto, cree un campo nuevo y deje de utilizar el antiguo; los campos creados por usted se pueden eliminar con el icono de papelera de la fila después de confirmar **¿Está seguro?** (los campos predeterminados están bloqueados). Compruebe los diseños y las reglas que utilizan un campo antes de eliminarlo.

## Grupos

**Crear un nuevo grupo** en la cabecera de la página solicita un **Nombre** (sin espacios) y un **Título** y crea el grupo de inmediato. Un grupo creado por usted se puede eliminar con el icono de papelera de su cabecera; los grupos predeterminados no. Para mover campos entre grupos, márquelos en la primera columna y elija **Reasignar el grupo de campo**.

Encontrará más información sobre la lista de campos y la búsqueda en [Campos](README.md).

**¿Dónde añado un campo?** · [Campos y reglas](../../../../../practice/50-cases.md#set-3) · [Consultoría júnior · configurar notas de crédito](../../../../../practice/50-cases.md#chat-2)
