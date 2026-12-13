# Solución de Problemas de Control de Acceso y Problemas de Permisos

Utilice esta página cuando los usuarios informen de restricciones inesperadas, como documentos que faltan, campos que no se pueden editar o acciones denegadas. Repase primero la tabla rápida y después la lista de comprobación.

## Tabla rápida

| Lo que informa el usuario | Qué comprobar primero |
|---|---|
| «No veo ningún documento de un tipo» | Que el tipo de documento esté **Enabled** para uno de los grupos del usuario y que **Listar** y **Ver** no estén en **No Access** ([paso 3](#3-revisar-los-permisos-de-acceso-del-grupo)) |
| «Veo algunos documentos pero otros no» | El ámbito **Owner** o **Assignee** de **Listar**/**Ver** y si el documento está asignado al usuario ([paso 5](#5-comprobar-las-asignaciones-de-documentos)) |
| «No puedo editar un campo» | Que el nivel del campo sea **Read Only** o **Sin acceso** ([paso 4](#4-confirmar-los-permisos-a-nivel-de-campo)) |
| «No puedo aprobar» | Que **Primera/Segunda Aprobación** estén establecidas y que también se concedan **Edit** y **Ver** ([Control de Acceso](access-control.md#la-aprobación-también-requiere-editar)) |
| «Nada está restringido para nadie» | Que el interruptor de Grupos y Permisos esté desactivado o que el usuario sea administrador ([paso 1](#1-verificar-que-grupos-y-permisos-está-activado)) |

## 1. Verificar que Grupos y Permisos está activado

El Control de Acceso solo se aplica mientras el sistema de grupos esté activado.

* Abra **Ajustes → Organización y acceso → Grupos y Permisos**.
* Asegúrese de que el interruptor **Activar/desactivar grupos y permisos** de la parte superior esté activado.
* Si está desactivado, los permisos de grupo no se aplican. Recuerde también que **los administradores de la organización siempre omiten el Control de Acceso**, así que pruebe con un usuario que no sea administrador.

## 2. Verificar las asignaciones de grupo

* En **Ajustes → Organización y acceso → Grupos y Permisos**, seleccione el grupo en el navegador.
* Confirme que el usuario es miembro del grupo esperado.
* Un usuario que no pertenece a ningún grupo queda limitado a los documentos que cargó o que le están asignados. Si el usuario pertenece a varios grupos, se aplica el permiso más alto por acción.

## 3. Revisar los permisos de acceso del grupo

El acceso se concede por tipo de documento y por acción.

* Abra el menú **⋮** del grupo y elija **Gestionar Control de Acceso**.
* Compruebe el tipo de documento (por ejemplo, Invoice u Orden de compra): ¿su insignia **Acceso** es **ENABLED**? Los tipos de documento nuevos empiezan como **Disabled** con **No Access**.
* Compruebe las acciones **Listar**, **Ver**, **Editar**, **Eliminar**, **Actualización Masiva**, **Primera Aprobación** y **Segunda Aprobación**.
* Compruebe el ámbito de cada acción: **No Access**, **Everyone**, **Owner**, **Assignee** u **Owner & Assignee**. Un ámbito **Owner** o **Assignee** solo funciona para los documentos que el usuario cargó o que le están asignados.

## 4. Confirmar los permisos a nivel de campo

* En el Control de Acceso del grupo, haga clic en la fila del tipo de documento y abra el panel **Permisos de Campo**.
* Compruebe si el campo está en **Lectura/Escritura**, **Read Only**, **Aprobación** o **Sin acceso**. Ajústelo según el rol del usuario.

## 5. Comprobar las asignaciones de documentos

Si una acción está establecida en **Owner**, **Assignee** u **Owner & Assignee**, los usuarios solo ven o gestionan los documentos que cargaron o que les están asignados a ellos o a uno de sus grupos. Abra el documento como administrador y compruebe o cambie la asignación en la vista de detalle del documento. Consulte [Activando Permisos](activating-permissions.md#limitar-a-los-usuarios-a-sus-documentos-propios-o-asignados).

## 6. Comparar con un usuario que funciona correctamente

Inicie sesión como un usuario de un grupo con acceso confirmado y compare qué documentos y acciones están disponibles. Así se ve si el problema es específico de un usuario, de un grupo o de toda la organización.

## 7. Cambiar los permisos con cuidado

Si los permisos se cambiaron recientemente o los usuarios se movieron entre grupos, compruebe que los ajustes de Control de Acceso siguen coincidiendo con la nueva configuración de grupos.

{% hint style="warning" %}
No experimente con permisos amplios en un grupo en producción. Cree un grupo de prueba y un usuario de prueba para probar los cambios, o use una organización de prueba, porque un grupo con permisos amplios da a sus miembros acceso a documentos reales.
{% endhint %}

**¿Por qué puedo leer pero no aprobar?** · [Conexiones y acceso](../../../../../practice/50-cases.md#set-4)
