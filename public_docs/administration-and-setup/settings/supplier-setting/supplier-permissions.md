# Permisos de proveedores

Los grupos de proveedores y la asignación de sus usuarios a ellos deciden qué empleados pueden acceder a qué proveedores y gestionarlos. Configúrelos antes de invitar a los proveedores, para que cada proveedor lo gestionen desde el principio las personas adecuadas.

Ambas páginas están en **Ajustes → Configuración del proveedor**: **Grupo de proveedores** y **Asignación de usuarios a grupos de proveedores**. Solo los administradores pueden cambiarlas.

## Grupo de proveedores

<figure><img src="../../../.gitbook/assets/prior-t015-es.png" alt="Lista de grupos de proveedores con los nombres ocultos."><figcaption><p>Lista de grupos de proveedores con los nombres ocultos.</p></figcaption></figure>

Los grupos de proveedores clasifican a los proveedores, por ejemplo por tipo, región o función. Un grupo se describe con dos nombres:

| Campo | Significado |
| --- | --- |
| **Grupo Nombre API** | El nombre técnico que utilizan las integraciones. |
| **Nombre del grupo** | El nombre visible que se muestra a los usuarios. |

* Haga clic en **+ New** para crear un grupo.
* Utilice el menú de tres puntos de cada fila para editar o eliminar un grupo.

{% hint style="warning" %}
El **Grupo Nombre API** lo utilizan las integraciones. Compruebe dónde se usa un grupo antes de renombrarlo o eliminarlo.
{% endhint %}

## Asignación de usuarios a grupos de proveedores

<figure><img src="../../../.gitbook/assets/prior-t016-es.png" alt="Asignación de usuarios a grupos de proveedores."><figcaption><p>Asignación de usuarios a grupos de proveedores.</p></figcaption></figure>

La asignación vincula a sus usuarios con grupos de proveedores. Así se controla qué empleados pueden acceder a qué conjuntos de proveedores y gestionarlos. Por ejemplo, un responsable de compras puede estar asignado a todos los grupos de proveedores, mientras que un jefe de proyecto solo lo está a los grupos de proveedores que pertenecen a sus proyectos.

Cada grupo se muestra como una sección desplegable que enumera a sus usuarios asignados con un recuento de miembros.

* Haga clic en **+ New** dentro de un grupo para añadir una asignación de usuario.
* Utilice el menú de tres puntos para eliminar una asignación.

Si un usuario no ve a los proveedores de los que es responsable, compruebe que está asignado al grupo de proveedores correspondiente.

**Guías relacionadas** · [Configuración del Proveedor](README.md)
