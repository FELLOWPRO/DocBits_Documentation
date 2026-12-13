# Activando Permisos

El sistema de permisos basado en grupos se activa o desactiva con un único interruptor, **Activar/desactivar grupos y permisos**, situado en la parte superior de **Ajustes → Organización y acceso → Grupos y Permisos**. El interruptor afecta a todos los usuarios de la organización a la vez y se guarda de inmediato, así que decida con criterio cuándo cambiarlo.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Tutorial de grupos y permisos: establezca roles de usuario, derechos de acceso y proteja su espacio de trabajo
{% endembed %}

| | Activado | Desactivado |
|---|---|---|
| Lista de grupos en la página | Se muestra; puede crear grupos y establecer permisos | No se muestra |
| Acceso de los usuarios | Los usuarios que no son administradores solo obtienen lo que permiten sus grupos; si un usuario está en varios grupos, se aplica el permiso más alto por acción | Los permisos de grupo no se aplican; todos los usuarios tienen acceso completo |
| Administradores de la organización | Nunca restringidos | Nunca restringidos |

## Habilitando el sistema de permisos

<figure><img src="../../../../../.gitbook/assets/prior-u007-es.png" alt="Selección de un grupo para consultar sus permisos."><figcaption><p>El interruptor de activación de la parte superior de la página está activado; los grupos se muestran debajo.</p></figcaption></figure>

* Cuando el sistema de permisos está habilitado, se aplican los permisos de acceso de usuarios y grupos.
* Los usuarios solo obtienen acceso a lo que los permisos de sus grupos permiten explícitamente.
* Los administradores gestionan los permisos por grupo y se aseguran de que solo las personas autorizadas puedan ver o editar los datos.

<figure><img src="../../../../../.gitbook/assets/prior-u004-es.png" alt="Matriz de permisos por tipo de documento y acción."><figcaption><p>La matriz de permisos de un grupo (consulte <a href="access-control.md">Control de Acceso</a>).</p></figcaption></figure>

{% hint style="warning" %}
Antes de activar el sistema en una organización en producción, configure primero los grupos y sus permisos y pruébelos con un usuario de prueba sin privilegios de administrador. Un tipo de documento que ningún grupo ha habilitado no está disponible para los usuarios que no son administradores. Un usuario que no pertenece a ningún grupo queda limitado en el panel a los documentos que cargó o que le están asignados, así que compruebe que cada usuario esté en el grupo correcto.
{% endhint %}

## Limitar a los usuarios a sus documentos propios o asignados

Para ello no hay un interruptor aparte. En el [Control de Acceso](access-control.md) del grupo, establezca el ámbito de una acción como **Listar** o **Ver** en **Owner**, **Assignee** u **Owner & Assignee**. Los miembros solo verán o gestionarán entonces los documentos que cargaron o que les están asignados a ellos o a uno de sus grupos. Los documentos que nadie ha asignado son invisibles para esos miembros, así que revise su proceso de asignación antes de usar estos ámbitos.

## Deshabilitando el sistema de permisos

<figure><img src="../../../../../.gitbook/assets/prior-u009-es.png" alt="Control para activar o desactivar la gestión de permisos."><figcaption><p>Control para activar o desactivar la gestión de permisos.</p></figcaption></figure>

* Cuando el sistema de permisos está desactivado, los ajustes de los grupos permanecen guardados pero no se aplican, y todos los usuarios tienen acceso completo.
* Esto puede ser útil cuando se necesita temporalmente una colaboración abierta.
* Aumenta el riesgo de fuga de datos o de acceso no autorizado, ya que los usuarios podrían abrir información sensible a la que no están autorizados.

Habilitar o deshabilitar el sistema de permisos es una decisión importante que depende de los requisitos de seguridad y de la forma de trabajar de la organización. Donde la privacidad y el control de acceso son críticos, deje el sistema habilitado. Desactívelo solo temporalmente y con precaución.

## Páginas relacionadas

* [Control de Acceso](access-control.md) para la matriz de permisos.
* [Solución de problemas](troubleshooting.md) si los usuarios no pueden ver documentos o acciones.

**¿Cómo activo los permisos del grupo?** · [Operación y entrega](../../../../../practice/50-cases.md#set-9)
