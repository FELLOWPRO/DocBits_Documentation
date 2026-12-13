# Aprobación y rechazo

Use la aprobación cuando un documento deba ser revisado y liberado por una persona responsable antes de exportarse, por ejemplo una factura que necesita el visto bueno del responsable del presupuesto. Con la aprobación activada, un documento validado espera una decisión de aprobación en lugar de pasar directamente a la exportación. Un revisor puede aprobarlo, rechazarlo con un motivo o, con una segunda etapa de aprobación, pasarlo a un segundo revisor independiente.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/es.mp4" %}
Configurar y probar las aprobaciones de facturas
{% endembed %}

[Ver con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/es.html)

## Antes de empezar

* Decida qué tipo de documento necesita aprobación. Todos los ajustes de aprobación se aplican a un tipo de documento cada vez.
* Decida quién aprueba. Un interruptor por sí solo no asigna a ninguna persona: los revisores deben estar en un grupo con el permiso de aprobación de la etapa en la que trabajan, y el documento debe estar asignado a ellos. Consulte [Grupos, usuarios y permisos](../../../groups-users-and-permissions/README.md).
* Decida si necesita una segunda revisión independiente.

## Activar la aprobación

Abra **Ajustes → Procesamiento de Documentos → Tipos de Documento**, seleccione el icono de engranaje de la tarjeta del tipo de documento para abrir **Más ajustes** y despliegue **Aprobación y rechazo**. Los cambios se guardan al cambiar un interruptor; recargue la página para comprobar lo que se almacenó.

| Ajuste | Qué hace |
| --- | --- |
| Aprobar antes de la exportación | Exige una decisión de aprobación antes de que el documento pase a la exportación. |
| Aprobar antes de la exportación V2 | Utiliza la pantalla de aprobación más reciente. Con V2 activado, la pantalla **Ready for approval** muestra un formulario de aprobación rediseñado que puede restringir campos para el aprobador. Déjelo desactivado para conservar la pantalla de aprobación anterior. Consulte [Estado del documento](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md) para saber dónde espera un documento la aprobación. |
| Segunda aprobación | Añade una segunda etapa de aprobación al proceso configurado. |
| [Historial de aprobaciones](approval-history.md) | Muestra quién aprobó o rechazó el documento, cuándo y con qué nota, en la pantalla de aprobación y en la validación de campos. |
| [Sello de aprobación](approval-stamp.md) | Coloca en el documento un sello con el nombre del aprobador y la fecha cuando se aprueba. |

Los formularios que ven los revisores se diseñan en la misma tarjeta; consulte [Diseñar los formularios de aprobación](#diseñar-los-formularios-de-aprobación) más abajo.

{% hint style="warning" %}
Activar la aprobación cambia la ruta de cada documento nuevo de este tipo. Los documentos esperan una decisión hasta que un revisor autorizado actúe, así que confirme antes los revisores y los permisos. El historial de aprobaciones por sí solo no demuestra que un documento haya llegado al ERP.
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/admin-options-en-2322c0ba802b.png" alt="Ajustes de aprobación guardados en la tarjeta Aprobación y rechazo de un tipo de documento"><figcaption><p>Ajustes de aprobación de un tipo de documento.</p></figcaption></figure>

## Comprobar el proceso con documentos de prueba

Antes de usar el proceso con documentos reales, pase un documento de prueba por todas las etapas:

1. Dé al primer y al segundo revisor grupos separados con el permiso de su etapa y asígnales el documento.
2. Como primer revisor, compruebe el documento, añada una nota y apruébelo. El documento debe seguir esperando la segunda aprobación, y esta cuenta no debe poder realizar la segunda etapa.
3. Asigne el documento en espera al segundo revisor, compruébelo y apruébelo con una nota aparte.
4. Abra el historial de aprobaciones y verifique ambos revisores, las horas y las notas.
5. Rechace con un motivo otro documento de prueba y verifique esa decisión tras recargar. La primera aprobación, la segunda aprobación pendiente y el rechazo son resultados distintos, y los valores de la factura deben permanecer sin cambios tras cada decisión.

<figure><img src="../../../../../../.gitbook/assets/admin-second-en-2322c0ba802b.png" alt="Historial de aprobaciones con dos revisores distintos y sus notas de revisión"><figcaption><p>Dos revisores distintos y sus notas de revisión guardadas.</p></figcaption></figure>

## Diseñar los formularios de aprobación

Cada etapa de aprobación muestra su propio formulario al revisor. Diseñe el formulario antes de activar la etapa, para que el revisor vea los campos correctos en el orden correcto.

Con **Aprobar antes de la exportación** activado, el panel muestra un enlace junto a cada etapa de aprobación. Seleccione el enlace para abrir el creador de formularios de ese formulario:

| Enlace del panel | Junto a | Formulario que ve el revisor |
| --- | --- | --- |
| **Formulario de aprobación de diseño** | **Aprobar antes de la exportación** | El formulario de aprobación estándar de un documento que espera aprobación. |
| **Design Approval Form V2** | **Aprobar antes de la exportación V2** | El formulario de aprobación de la pantalla de aprobación más reciente. |
| **Design Second Approval Form** | **Segunda aprobación** | El formulario de la segunda etapa de aprobación. |
| **Formulario de diseño en revisión** | su propia fila, visible mientras **Aprobar antes de la exportación** está activado | El formulario que usa un revisor mientras comprueba un documento en revisión. |
| **Diseñar el formulario de rechazo** | su propia fila | El formulario que usa un revisor para rechazar un documento, de modo que pueda registrar un motivo. |

Un enlace aparece solo cuando la etapa correspondiente está activada. La fila **Formulario de diseño en revisión** se muestra mientras **Aprobar antes de la exportación** esté activado; la fila **Diseñar el formulario de rechazo** está siempre disponible en el panel. El panel del ejemplo anterior tiene **Aprobar antes de la exportación** activado, por lo que ya muestra el enlace **Formulario de aprobación de diseño** más las filas **Formulario de diseño en revisión** y **Diseñar el formulario de rechazo**:

<figure><img src="../../../../../../.gitbook/assets/approval-design-form-buttons-en-20261012.png" alt="Panel Aprobación y rechazo con el enlace Design Approval Form y las filas Design In Review Form y Design Reject Form"><figcaption><em>Imagen · inglés</em> — Las etapas de aprobación y sus enlaces de diseño. Cada enlace abre el creador de formularios de esa etapa.</figcaption></figure>

Al seleccionar un enlace se abre el **creador de formularios** de ese formulario. Es el mismo creador que se usa para los diseños de documentos: la barra superior empieza con el selector de origen de idioma (aquí **DEFAULT**) seguido de una insignia de color que nombra el formulario que está editando: **Approval**, **Review** o **Reject**. El panel izquierdo tiene tres pestañas:

- **Configuración** (icono de engranaje): controla el comportamiento del formulario: **Show Tab Index** y **Auto generate tab index** para el orden de tabulación, **Disable Extraction** y el **Validation time spent counter**.
- **Elementos**: despliegue **GRUPOS**, **CAMPOS** y **ELEMENTOS DE FORMULARIO** y arrastre lo que necesite al lienzo. **Campos** contiene los campos del documento; **Elementos de formulario** contiene los controles que se colocan en el formulario, como **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** y **Button**, junto con los controles de aprobador **Document Approver** y **Second Approver**.
- **Propiedades**: seleccione algo en el lienzo para cambiar su etiqueta, tamaño, color y otros ajustes.

La barra superior también ofrece **Use default template** para descartar sus cambios, **Edit JSON** para trabajar directamente con la definición del formulario y **Guardar**. Al guardar, el formulario se almacena solo para esa etapa y ese tipo de documento, de modo que el formulario de aprobación, el de revisión y el de rechazo se mantienen separados y ninguno cambia el diseño del documento.

Consulte [Navegando el Administrador de Diseño](../../layout-manager/navigating-the-layout-manager.md) para un recorrido por los paneles y [Guardar y aplicar cambios](../../layout-manager/save-and-apply-changes.md) para saber qué hace el guardado.

## Páginas relacionadas

- [Grupos, usuarios y permisos](../../../groups-users-and-permissions/README.md)
- [Historial de aprobaciones](approval-history.md)
- [Sello de aprobación](approval-stamp.md)

**¿Quién da la segunda aprobación?** · [Aprobación y flujo](../../../../../../practice/50-cases.md#set-5)
