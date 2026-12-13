# Gestor de diseños

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Diseños y reglas de selección del tipo de documento Invoice: las pestañas Diseños y Reglas de selección, el chip de tipo de documento, las pestañas de pantalla Validación de campos, Aprobación, Rechazar y Revisar, las tarjetas de diseño con su distintivo A medida y las acciones Editar, Clon y Borrar, y el botón Nuevo diseño"><figcaption><em>Imagen · inglés</em> — El Gestor de diseños para el tipo de documento Invoice.</figcaption></figure>

El **Gestor de diseños** decide cómo ve un tipo de documento quien valida, aprueba, rechaza y revisa documentos: qué campos y grupos aparecen en la pantalla, en qué orden y cómo se comporta cada campo. Cada tipo de documento tiene sus propios diseños.

El enlace **Diseños** de la tarjeta del tipo de documento abre siempre esta página, **Diseños y reglas de selección**. Los diseños son disposiciones de campos reutilizables, independientes del origen del documento, y las [reglas de selección](layout-selection-rules.md) deciden qué diseño recibe un documento. Si **Manage Layouts** está desactivado para el tipo de documento, la página solo gestiona los diseños y estos se abren en el creador basado en el origen que se describe en [Origin Layouts](../../../../setup/document-types/origin-layouts.md).

#### Pantallas y tipos de diseño

La validación, la aprobación, el rechazo y la revisión son pantallas distintas, y cada una tiene sus propios diseños, sus propias reglas y su propio diseño predeterminado: una regla de aprobación nunca cambia la pantalla de validación. Cambie de pantalla con las pestañas **Validación de campos**, **Aprobación**, **Rechazar** y **Revisar**.

#### Tarjetas de diseño

En la pestaña **Diseños**, cada diseño de la pantalla seleccionada es una tarjeta. La tarjeta muestra el nombre del diseño, si pertenece a su organización (**A medida**) o es la **Configuración predeterminada del sistema**, cuándo se editó por última vez y si alguna regla de selección lo tiene como destino (**No está sujeto a las normas** o **Target of n rules**). **Editar** abre el diseño en el Creador de diseño. **Clon** lo copia con el nombre que usted elija; el nombre sugerido es el nombre del diseño seguido de **(Clone)**, y a un nombre que ya está en uso se le añade un número, por ejemplo **(2)**. **Borrar** elimina un diseño a medida tras confirmarlo; un diseño al que todavía apunta una regla de selección no se puede eliminar hasta que cambie o elimine la regla. El diseño predeterminado del sistema solo se puede consultar (**Vista** en lugar de **Editar**) y clonar, no modificar ni eliminar. **Nuevo diseño** pide un nombre y abre el Creador de diseño con el diseño nuevo y vacío. Cuando solo es posible un diseño por tipo (el creador basado en el origen), DocBits abre el diseño existente y se lo indica en lugar de crear un segundo diseño. El filtro situado sobre las tarjetas alterna entre los diseños **Todo**, **Mis diseños** y **Sistema**.

#### El Creador de diseño

**Editar** abre el [Creador de diseño](navigating-the-layout-manager.md):

* **Estructura**, **Campos** y **Elementos** a la izquierda: el diseño como árbol, cada campo del tipo de documento con un contador de los campos ya colocados, y los grupos y elementos de formulario que puede arrastrar al lienzo.
* El **lienzo** central muestra el diseño tal como lo ve el usuario. **Diseño principal** y **Tabla** alternan entre la página y una tabla de líneas, y **Documento** abre el documento de ejemplo junto a él.
* El panel **Propiedades** de la derecha sigue al elemento seleccionado, con sus ajustes agrupados en **Visualización**, **Comportamiento**, **Valores y listas** y **Automatización**. Los grupos y los separadores horizontales también tienen **Bordes y espaciado**, y los elementos de tabla tienen una sección **Tabla**.

**Guardar** en la cabecera almacena el diseño; antes, DocBits comprueba si el diseño tiene problemas, como un nombre que falta, un campo utilizado dos veces o un grupo vacío. Consulte [Guardar y aplicar cambios](save-and-apply-changes.md) para la comprobación, deshacer y rehacer, los botones JSON y la configuración del diseño.

#### Qué diseño recibe un documento

La pestaña **Reglas de selección** de cada pantalla contiene las reglas que eligen el diseño, y la fila **RETROCEDER** es el diseño predeterminado que se usa cuando ninguna regla coincide. Las reglas se comprueban cada vez que se abre un documento, por lo que un cambio de diseño guardado también se aplica a los documentos procesados anteriormente. Consulte [Reglas de selección de diseño](layout-selection-rules.md).

#### Buenas prácticas

* Agrupe los campos relacionados y ponga arriba de cada grupo los campos que la gente necesita primero.
* Clone el diseño estándar y ajuste la copia en lugar de empezar desde cero, de modo que todos los diseños conserven la misma estructura básica. El diseño predeterminado del sistema solo se puede consultar.
* Los ajustes de obligatoriedad, validación y OCR pertenecen al campo, no al diseño; un diseño solo decide qué se muestra y dónde.
* Tras un cambio, abra un documento real del tipo y compruebe el resultado. Los diseños de las pantallas de validación, aprobación, rechazo y revisión son independientes.

#### Páginas relacionadas

* [Navegando el Administrador de Diseño](navigating-the-layout-manager.md)
* [Configurar las propiedades de un campo](configuring-field-properties.md)
* [Usar la vista previa del diseño](using-the-template-preview.md)
* [Guardar y aplicar cambios](save-and-apply-changes.md)
* [Reglas de selección de diseño](layout-selection-rules.md)
* [Solución de problemas](troubleshooting.md)
