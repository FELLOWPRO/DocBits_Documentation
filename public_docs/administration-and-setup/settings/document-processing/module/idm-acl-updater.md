# IDM ACL Updater

## Descripción general

Una ACL (Access Control List, lista de control de acceso) en Infor IDM define quién puede ver o trabajar con un documento. El módulo IDM ACL Updater gestiona las ACL de los documentos que DocBits exporta a Infor IDM. Mantiene una asignación de un tipo de documento de Infor y su estado de ACL anterior al nuevo estado de ACL, para que el documento exportado reciba los derechos de acceso correctos.

Por ejemplo, una asignación puede indicar que los documentos de un tipo de documento de IDM con el estado de ACL «A» reciben el estado «B» tras la exportación (los valores son ilustrativos; utilice los nombres de ACL definidos en su IDM).

## Instrucciones de activación

Para activar el módulo IDM ACL Updater:

1. Vaya a **Settings → Document Processing → Module → Document Integration** (grupo **Document Processing** de la barra lateral).
2. En la sección **Document Type**, active **IDM ACL Updater**.
3. Seleccione el **ION-Mapping File** que desea usar.

La búsqueda de ajustes encuentra la entrada rápidamente: escriba `IDM ACL`.

<figure><img src="../../../../.gitbook/assets/idm-acl-updater-module-en.png" alt="Ajustes de Document Integration con el interruptor IDM ACL Updater activado, el campo ION-Mapping File y la tabla de asignaciones de ACL"><figcaption><p><em>Imagen · inglés</em> — El módulo está en la sección Document Type de Document Integration. Una vez activado, aparecen el campo ION-Mapping File y la tabla de asignaciones.</p></figcaption></figure>

### Añadir información de ACL

Debajo del interruptor, la tabla lista las asignaciones existentes de la organización. Tiene las columnas **Infor-Doctype**, **Old-ACL** y **New-ACL**, y una acción de eliminar en cada fila.

Para añadir una asignación, seleccione **Add** y rellene el cuadro de diálogo:

* **IDM Document Type**
* **Current IDM ACL status**
* **New IDM ACL status**

Seleccione **Save** para guardar la asignación o **Cancel** para cerrar el cuadro de diálogo sin guardar.

{% hint style="warning" %}
Una asignación incorrecta da a los documentos exportados los derechos de acceso equivocados en Infor IDM. Pruebe primero una asignación con un tipo de documento no crítico.
{% endhint %}

<figure><img src="../../../../.gitbook/assets/idm-acl-mapping-dialog-en.png" alt="Cuadro de diálogo Add IDM ACL Mapping con los campos IDM Document Type, Current IDM ACL status y New IDM ACL status, y los botones Cancel y Save"><figcaption><p><em>Imagen · inglés</em> — Una nueva asignación se introduce en el cuadro de diálogo Add IDM ACL Mapping.</p></figcaption></figure>

**Guías relacionadas** · [Módulo](README.md)
