# Grupos y permisos

Grupos y Permisos decide qué pueden hacer los usuarios en DocBits y qué documentos pueden ver. Reúne a los usuarios en **grupos** (por ejemplo ACCOUNTS_PAYABLE o PROCUREMENT) y da a cada grupo sus propios derechos por tipo de documento y campo. Un usuario hereda los derechos de cada grupo al que pertenece; si varios grupos conceden niveles distintos para la misma acción, se aplica el más alto. Los administradores de la organización nunca están restringidos por los grupos.

Uso típico: el equipo de cuentas a pagar debe ver y editar facturas pero no eliminarlas, y el equipo de compras solo debe ver órdenes de compra. Cree un grupo por equipo, añada los usuarios y establezca los permisos una sola vez, en lugar de configurar a cada persona por separado.

Ábralo en **Ajustes → Organización y acceso → Grupos y Permisos**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Tutorial de grupos y permisos: establezca roles de usuario, derechos de acceso y proteja su espacio de trabajo
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-es.png" alt="Página Grupos y Permisos con el navegador de grupos a la izquierda y los detalles del grupo seleccionado a la derecha"><figcaption><p>El navegador de grupos (izquierda) y los detalles del grupo seleccionado (derecha).</p></figcaption></figure>

## Activar o desactivar el sistema

El interruptor **Activar/desactivar grupos y permisos** de la parte superior de la página activa o desactiva todo el sistema basado en grupos. El interruptor se guarda de inmediato; no hay botón **Guardar**. Mientras está desactivado, no se muestra la lista de grupos, los ajustes de los grupos permanecen guardados pero no se aplican, y todos los usuarios tienen acceso completo. Qué cambia y los riesgos de desactivarlo se describen en [Activando Permisos](activating-permissions.md).

## El navegador de grupos

La página se divide en dos paneles. El panel izquierdo es el navegador de grupos:

| Elemento | Descripción |
|---------|-------------|
| **Grupo de búsqueda** | Filtra la lista de grupos por nombre y descripción a medida que escribe. |
| **+ Nuevo** | Crea un grupo nuevo. Consulte [Crear o editar un grupo](#crear-o-editar-un-grupo). |
| **Entrada de grupo** | Selecciona el grupo y abre sus detalles en el panel derecho. Hasta que se selecciona un grupo, el panel derecho muestra *Select a group to view details*. |

Cada entrada de grupo tiene un menú **⋮** (más acciones). El panel de detalles de la derecha ofrece las mismas acciones como botones de icono (editar, gestionar el control de acceso, eliminar) y un botón de cerrar.

| Acción | Descripción |
|--------|-------------|
| **Editar** | Cambiar el nombre y la descripción del grupo. |
| **Gestionar Control de Acceso** | Abre la matriz de permisos del grupo, donde se establecen los permisos por tipo de documento y por campo. Consulte [Control de Acceso](access-control.md). |
| **Eliminar** | Elimina el grupo tras una confirmación. |

## Crear o editar un grupo

1. Haga clic en **+ Nuevo** en el navegador de grupos. Para cambiar un grupo existente, abra su menú **⋮** y elija **Editar**.
2. Introduzca un **Nombre del grupo** (obligatorio, hasta 80 caracteres) y una **Descripción** opcional. El nombre solo puede contener letras, dígitos y guiones bajos; no se permiten espacios ni caracteres especiales, así que use un nombre como ACCOUNTS_PAYABLE.

   <figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207-es.png" alt="Diálogo Crea un nuevo grupo con un nombre que contiene un espacio y un signo de exclamación y el mensaje No se admiten espacios ni caracteres especiales"><figcaption><p>El nombre del grupo solo admite letras, dígitos y guiones bajos; cualquier otro carácter se rechaza con un mensaje.</p></figcaption></figure>

3. Haga clic en **Guardar**. El grupo nuevo aparece en el navegador.
4. Seleccione el grupo y añada después sus usuarios en la tarjeta **Miembros del grupo**: elija **Agregar usuario**, seleccione el usuario y haga clic en **Guardar**. La opción **Eliminar de otros grupos** saca al usuario de todos los demás grupos al mismo tiempo; déjela desactivada (valor por defecto) si el usuario debe conservar sus otros grupos. La lista de miembros tiene su propia búsqueda. Para quitar a un miembro, use la acción de eliminar de la fila del miembro; surte efecto de inmediato.

   <figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207-es.png" alt="Diálogo Agregar usuario de un grupo con el campo Seleccionar usuario y la opción Eliminar de otros grupos"><figcaption><p>Añadir un usuario a un grupo. La opción **Eliminar de otros grupos** está en **no** por defecto.</p></figcaption></figure>

5. Abra **⋮ → Gestionar Control de Acceso** y establezca qué puede hacer el grupo por tipo de documento y campo (consulte [Control de Acceso](access-control.md)).

Si un usuario no puede ver un documento o una acción que debería, consulte [Solución de problemas](troubleshooting.md).

## Acceso a pestañas de menú

Los administradores ven una sección **Pestañas del menú** en el panel de detalles del grupo. Define, para este grupo, qué pestañas de menú pueden ver los miembros del grupo:

* Marque una pestaña para concederla a este grupo.
* Desmarque una pestaña para retirarla de este grupo.
* Cada clic se guarda de inmediato; un mensaje breve lo confirma.

Cada grupo se configura por separado, de modo que dos grupos pueden ver pestañas de menú distintas. La lista solo contiene las pestañas que un administrador puede entregar a un grupo, actualmente el **Panel de análisis**.

{% hint style="info" %}
**Vacío = solo administradores de la organización.** Si no se marca ninguna pestaña para un grupo, los miembros de ese grupo no ven ninguna de las pestañas restringidas; solo los administradores de la organización conservan el acceso a ellas.
{% endhint %}
