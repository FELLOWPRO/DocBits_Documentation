# Gestor de diseños

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>El Gestor de diseños para el tipo de documento Invoice.</figcaption></figure>

El **Gestor de diseños** decide cómo ve un tipo de documento quien valida, aprueba, rechaza y revisa documentos: qué campos y grupos aparecen en la pantalla, en qué orden y cómo se comporta cada campo. Cada tipo de documento tiene sus propios diseños.

La página se abre como **Layouts & Selection Rules**: los diseños son disposiciones de campos reutilizables, independientes del origen del documento, y las reglas deciden qué diseño recibe un documento.

#### Pantallas y tipos de diseño

La validación, la aprobación, el rechazo y la revisión son pantallas distintas, y cada una tiene sus propios diseños, sus propias reglas y su propio diseño predeterminado: una regla de aprobación nunca cambia la pantalla de validación. Cambie de pantalla con las pestañas **Field Validation**, **Approval**, **Reject** y **Review**.

#### Tarjetas de diseño

En la pestaña **Layouts**, cada diseño de la pantalla seleccionada es una tarjeta. La tarjeta muestra el nombre del diseño, si pertenece a su organización (**Custom**) o es el **System default**, cuándo se editó por última vez y si alguna regla de selección lo tiene como destino. **Edit** abre el diseño en el Layout Builder, **Clone** lo copia con el nombre que usted elija y **Delete** lo elimina: el diseño predeterminado del sistema solo puede consultarse, no modificarse ni eliminarse. **New layout** pide un nombre y abre el Layout Builder con el diseño nuevo y vacío. El filtro situado sobre las tarjetas alterna entre **All**, **My layouts** y los diseños **System**.

#### El Layout Builder

**Edit** abre el [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** y **Elements** a la izquierda: el diseño como árbol, cada campo del tipo de documento con un contador de los campos ya colocados, y los grupos y elementos de formulario que puede arrastrar al lienzo.
* El **lienzo** central muestra el diseño tal como lo ve el usuario. **Main layout** y **Table** alternan entre la página y una tabla de líneas, y **Document** abre el documento de ejemplo junto a él.
* El panel **Properties** de la derecha sigue al elemento seleccionado, con sus ajustes agrupados en **Display**, **Behaviour**, **Values & lists** y **Automation**. Los grupos y los separadores horizontales también tienen **Borders & spacing**.

**Save** en la cabecera almacena el diseño. Consulte [Guardar y aplicar cambios](save-and-apply-changes.md) para el resto de acciones de la cabecera.

#### Qué diseño recibe un documento

La pestaña **Selection rules** de cada pantalla contiene las reglas que eligen el diseño, y la fila **FALLBACK** es el diseño predeterminado que se usa cuando ninguna regla coincide. Consulte [Reglas de selección de diseño](layout-selection-rules.md).

#### Páginas relacionadas

* [Propósito y uso](purpose-and-use.md)
* [Navegación por el Layout Builder](navigating-the-layout-manager.md)
* [Configurar propiedades de campo](configuring-field-properties.md)
* [Uso de la vista previa de la plantilla](using-the-template-preview.md)
* [Guardar y aplicar cambios](save-and-apply-changes.md)
* [Reglas de selección de diseño](layout-selection-rules.md)
* [Prácticas recomendadas](best-practices.md)
* [Solución de problemas](troubleshooting.md)
