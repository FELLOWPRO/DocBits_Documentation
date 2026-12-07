# Agregar y editar tipos de documentos

Los administradores pueden crear un tipo de documento personalizado o cambiar la configuración de uno existente. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos** (grupo de la barra lateral **Procesamiento de documentos**). La página separa los **Tipos de documentos predeterminados** integrados de los **Tipos de documentos personalizados**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-20261104-es.png" alt="La página Tipos de documentos: la sección Tipos de documentos predeterminados con la tarjeta Factura, que muestra los interruptores Activar y Extracción, el engranaje Más configuraciones y los enlaces Diseños, Campos, Tablas, Reglas de validación, Reglas de transformación, Guiones, Entrenamiento modelo, E-Doc, Subtipos de documentos y Registros; las demás tarjetas muestran menos enlaces."><figcaption><p>Abra desde la tarjeta de un tipo de documento el ajuste que desea cambiar. La tarjeta Factura ofrece más enlaces porque tiene activadas las reglas de validación y de transformación.</p></figcaption></figure>

## Crear un tipo de documento personalizado

1. Desplácese hasta **Tipos de documentos personalizados** y seleccione **+ Nuevo**. Los tipos predeterminados incluidos en DocBits no se pueden eliminar; cree un tipo personalizado para una nueva categoría.
2. En **Crear**, introduzca un **Nombre** claro. Seleccione **Tabla disponible** si este tipo de documento necesita tablas con líneas de posición. Elija **Auto** para el entrenamiento del modelo con documentos de muestra o **Regex** para el reconocimiento basado en patrones. La **Descripción** y la elección entre **Auto** y **Regex** solo guían los pasos del asistente; la descripción no se guarda con el tipo de documento.
3. Seleccione **Siguiente** para crear el tipo de documento y continuar con la configuración. **Siguiente guarda el nuevo tipo en este momento**; no es solo una vista previa. Evite introducir un nombre de prueba en una organización de producción.
4. Para **Auto**, cargue al menos **10 documentos de muestra** antes de continuar. Para **Regex**, cree al menos **dos patrones**. Estos requisitos provienen del flujo de creación actual. Consulte [Entrenamiento del modelo](model-training/README.md) para obtener detalles sobre el entrenamiento.
5. En **Campos y grupos**, cree los grupos que necesite (pestaña **Grupos**) y al menos un campo (pestaña **Campos**). Si se seleccionó **Tabla disponible**, continúe con el paso de tablas (pestañas **Tablas** y **Columnas**) y configure la tabla. Seleccione **Finalizar** cuando la configuración necesaria esté completa.
6. Active **Activar** en la tarjeta del nuevo tipo. **Un tipo de documento nuevo está inactivo de forma predeterminada**; no procesa documentos hasta que lo active. Si abandona el asistente antes de **Finalizar**, el tipo ya guardado permanece en la lista en un estado incompleto e inactivo.

### Reglas de nomenclatura

* El nombre es obligatorio y puede contener letras, dígitos, espacios, guiones y guiones bajos.
* DocBits convierte los espacios en guiones bajos y el nombre en mayúsculas; el **Título** queda tal como lo escribió.
* El nombre debe ser único y no debe coincidir con un tipo de documento predeterminado (por ejemplo Confirmación de pedido) ni con uno de sus propios tipos.
* El nombre no se puede cambiar después de la creación. Para usar otro nombre, cree un nuevo tipo.

<figure><img src="../../../../.gitbook/assets/dbdc180-custom-new-es.png" alt="Sección de Tipos de documentos personalizados con el botón Nuevo"><figcaption><p>El botón Nuevo inicia el asistente de tipos de documentos personalizados.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207-es.png" alt="Página Crear un nuevo tipo de documento con los pasos Crear, Subir y Campos y grupos, los campos Nombre y Descripción, la casilla Tabla disponible y los botones Auto, Regular y Próximo"><figcaption><p>Elija el tipo y el método de reconocimiento antes de seleccionar Siguiente.</p></figcaption></figure>

## Editar un tipo de documento existente

Busque la tarjeta del tipo en **Tipos de documentos predeterminados** o **Tipos de documentos personalizados**. Los controles de cada tarjeta tienen funciones distintas:

| Control | Qué hace |
| --- | --- |
| **Activar** | Activa o desactiva el procesamiento de este tipo de documento. Compruebe el estado actual antes de cambiarlo. |
| **Extracción** | Alterna entre los modos de extracción **Flex** y **Fix**; no activa ni desactiva el tipo de documento. Pase el cursor sobre el interruptor para ver el modo actual. Solo se puede cambiar en los tipos de documentos personalizados; para los tipos predeterminados DocBits rechaza el cambio con un mensaje de error. |
| **Configuración** (engranaje) | Abre **Más configuraciones** para ese tipo de documento. |
| **Diseños** | Abre el diseño de validación. Consulte [navegación por el Gestor de diseños](layout-manager/navigating-the-layout-manager.md). |
| **Campos** | Abre la configuración de campos. Consulte [agregar y editar campos](fields/adding-and-editing-fields.md). |
| **Tablas** | Abre las columnas de tabla para este tipo de documento. |
| **Reglas de validación** | Abre las [reglas de validación personalizadas](custom-validation-rules.md) de este tipo de documento. Se muestra cuando el gestor de reglas está disponible. |
| **Reglas de transformación** | Abre las [reglas de transformación](transformation-rules/README.md) de este tipo de documento. Se muestra cuando el gestor de reglas está disponible. |
| **Scripts** | Abre los scripts de procesamiento cuando esa función esté disponible. |
| **Entrenamiento del modelo** | Abre los datos de entrenamiento y las opciones del modelo. |
| **E-Doc** | Abre la configuración de documentos electrónicos cuando esté disponible. Consulte [Configuración de E-Doc](edi/README.md). |
| **Subtipos de documentos** | Abre la configuración de subtipos; consulte [Subtipos de documentos](document-sub-types.md). |
| **Registros** | Abre los [registros de ejecución de reglas](custom-validation-rules.md#logs) de este tipo de documento, una fila por regla evaluada. Se muestra cuando está activado Manage Layouts, Reglas de validación personalizadas o Reglas de transformación. |

**Diseños**, **Campos**, **Tablas**, **Entrenamiento del modelo** y **Subtipos de documentos** se muestran siempre; los demás enlaces dependen de las funciones activadas de la organización. Abra la sección correspondiente, realice allí el cambio previsto y compruebe un documento de muestra en la vista de validación antes de usar el tipo actualizado en el procesamiento habitual.

## Eliminar un tipo de documento personalizado

Los tipos personalizados muestran un icono de papelera en su tarjeta; los predeterminados no. Tras confirmar **¿Está seguro?** con **Eliminar**, el tipo se elimina junto con sus grupos de campos, campos, reglas de validación de campos, tablas y columnas de tabla. Los documentos existentes no se modifican y la interfaz no ofrece deshacer. Consulte [Tipos de documentos](README.md#eliminar-un-tipo-de-documento-personalizado).
