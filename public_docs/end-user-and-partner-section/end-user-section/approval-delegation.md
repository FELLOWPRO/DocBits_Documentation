# Delegación de aprobaciones

> **Vista previa · Pendiente de confirmación para V2612**

Durante su ausencia, otra persona puede aprobar documentos en su nombre. Los documentos siguen asignados a usted y puede seguir aprobándolos personalmente.

## Ejemplo de vacaciones

Seleccione de lunes a viernes. La persona designada podrá aprobar también el viernes. El permiso termina el sábado. Si vuelve el jueves, revoque la delegación en el calendario y consulte las aprobaciones realizadas en el historial.

## Cómo acceder a las delegaciones

Abra **Delegaciones** en la barra lateral para ir directamente a **Mi delegación**. Para los responsables de equipo y los administradores, el grupo **Delegaciones** contiene dos entradas, **Mi delegación** y **Mi equipo**. En la barra lateral contraída, un único icono abre el submenú.

Utilice la búsqueda `/sitemap?q=Vertretung` para encontrar las páginas disponibles para su rol. Si no aparece la entrada, pregunte al administrador de su organización si la función está activada.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-de.png" alt="Delegaciones en la barra lateral contraída con el submenú abierto" width="282"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-cal-dec26-es.png" alt="Mi delegación en diciembre. Las columnas van de lunes a domingo. Seleccione una barra para ver los detalles de la sustitución."><figcaption><p>Mi delegación en diciembre. Las columnas van de lunes a domingo. Seleccione una barra para ver los detalles de la sustitución.</p></figcaption></figure>

## Planificar quién le sustituirá

1. En **Mi delegación**, seleccione el botón **Configurar la delegación**. El campo **Persona representada** tiene el valor fijo **Tú**.
2. Seleccione un único intervalo en **Período**. Abarca días completos en la zona horaria indicada, incluido el último día. Para añadir otro período, vuelva a abrir el diálogo.
3. En **Delegar**, busque por nombre y seleccione a una persona disponible.
4. Revise la vista previa. Solo si el período incluye el día de hoy, **Actualmente abierto: N** indica el número de aprobaciones pendientes en este momento. Si no hay ninguna, se omite la cifra. No se hacen previsiones para períodos futuros.
5. Seleccione **Salven al diputado**. La delegación finaliza automáticamente al terminar el último día.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-de.png" alt="Nueva delegación con el correo electrónico activado" width="800"><figcaption></figcaption></figure>

Solo una persona puede sustituirle cada día. Si los períodos se solapan y la regla existente está disponible, DocBits muestra el nombre de quien le sustituye y el período correspondiente. Seleccione **Abrir la delegación existente** o cambie las fechas.

### Avisos y comentarios

En **Mi delegación** encontrará la tarjeta **Avisos**. Un punto en la barra lateral indica que hay avisos sin leer. No hay una campana específica para las delegaciones.

{% hint style="info" %}
Para avisar a su suplente, active la opción de correo electrónico antes de guardar. Está desactivada de forma predeterminada. El suplente recibirá un aviso al guardar y un recordatorio el primer día. Ambos pueden incluir su comentario. Si la delegación comienza hoy, los dos mensajes pueden llegar hoy.
{% endhint %}

### Modificar o revocar una delegación

Abra la entrada del calendario. Seleccione **Editar adjunto** para ajustar el período. Si vuelve antes de lo previsto, seleccione **Revocar el nombramiento de diputado**. La persona representada, su responsable de equipo actual y los administradores de la organización pueden gestionar la regla. Quien la sustituye no puede modificarla ni revocarla.

## Aprobar en nombre de otras personas

{% hint style="info" %}
Pase el cursor sobre el icono naranja de delegación en el panel para ver a quién sustituye. Haga clic para mostrar solo las aprobaciones pendientes que puede tramitar en nombre de esas personas. Haga clic de nuevo para quitar el filtro. Si todas las delegaciones empiezan más adelante, el icono es gris. Al hacer clic, la lista del panel queda vacía hasta que comience la primera delegación. Para gestionar las delegaciones, use el menú lateral.
{% endhint %}

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-de.png" alt="Panel filtrado por dos personas" width="800"><figcaption></figcaption></figure>

1. Abra el documento con su propia cuenta. Compruebe en el formulario de aprobación a quién representa y en qué etapa interviene.
2. Revise el documento. Al actuar en nombre de otra persona, solo puede utilizar **Aprobar** y **Aprobar y corregir**. Las opciones **Rechazar**, **En espera** y **Rechazar y corregir** quedan excluidas.
3. Consulte el historial de aprobaciones. Indica que usted tomó la decisión y muestra en nombre de quién aprobó el documento.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-history-de.png" alt="Historial de aprobaciones con la persona delegada y la persona representada" width="521"><figcaption></figcaption></figure>

### Cuándo no se aplica la delegación

* Solo se pueden delegar los pasos asignados a una persona. Los pasos de grupo siguen correspondiendo al grupo, aunque también figure una persona.
* La persona representada debe estar autorizada para aprobar el paso. Usted necesita permiso para la misma etapa y el mismo tipo de documento. No puede transferir la delegación a otra persona.
* El servidor aplica la **regla de los cuatro ojos**. Si ya tomó una decisión sobre este documento en la misma ronda, no puede aprobar otro paso en nombre de otra persona. Si aprobó un paso por delegación, tampoco puede tomar otra decisión directamente en esa ronda.
* Si el servidor no puede verificar un límite de importe o una moneda, no permite la aprobación por delegación. Actualmente no lee esos valores al tomar la decisión. Por tanto, las reglas con alguna de estas restricciones no cubren **ningún documento**.

{% hint style="warning" %}
En una vista almacenada en caché, es posible que una nueva delegación solo aparezca cuando caduque la caché. Vuelva a cargar la vista en ese momento. No se ha confirmado un tiempo de espera fijo.
{% endhint %}

## Designar a un sustituto para un miembro del equipo

1. Abra **Delegaciones > Mi equipo > Calendario**. Los responsables de equipo ven su rama de la jerarquía y los administradores de la organización ven toda la organización. El calendario abarca cuatro semanas.
2. Busque por nombre o seleccione un responsable en **Alcance**. El calendario mostrará la rama de ese responsable. Utilice **Estado** para filtrar, por ejemplo, por personas con o sin sustituto.
3. Seleccione el primer día en la fila de la persona. Defina el período y elija quién la sustituirá. Seleccione **Activar ahora** o, para comenzar más adelante, **Horario para …**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-de.png" alt="Calendario de equipo de cuatro semanas con filtros de alcance y estado" width="800"><figcaption></figcaption></figure>

{% hint style="warning" %}
**Sin adjunto** no implica automáticamente **Descubierto hoy**. Solo hay una falta de cobertura si se confirma que la persona está ausente hoy y nadie la sustituye de forma efectiva. Actualmente no hay ninguna fuente de datos de ausencias conectada en producción. Sin esos datos, la vista de faltas de cobertura no muestra ningún caso. Compruebe personalmente las ausencias conocidas en el calendario.
{% endhint %}

## Configurar la delegación para su organización

Solo los administradores de la organización pueden activar y desactivar la función. Está desactivada de forma predeterminada.

1. Abra **Ajustes > Información de la empresa**.
2. Abra la sección **Delegación en el flujo de trabajo de aprobación** y active **Habilitar delegaciones**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-es.png" alt="Interruptor de delegaciones en la información de la empresa" width="800"><figcaption></figcaption></figure>

Al desactivar la función, desaparecen las entradas del menú y las páginas. Las reglas guardadas se conservan. DocBits vuelve a comprobar las aprobaciones como antes de activar la función. Nadie puede aprobar en nombre de otra persona.

### Editar la jerarquía en el organigrama

Como administrador de la organización, abra **Delegaciones > Mi equipo > Organigrama > Tarjetas**. La asignación permite al responsable gestionar las delegaciones de su equipo. No concede acceso a documentos ni permisos de aprobación.

Si su organización ha activado el asistente de configuración, como administrador de la organización puede abrirlo en su vista de suplencias, en Mi equipo y en el organigrama. Pregunte cómo asignar un responsable, usar las sugerencias de grupos o importar un archivo CSV. Usted realiza los cambios en el organigrama.

* **Colocar una tarjeta.** Arrastre a una persona desde **Sin gerente** a un espacio libre del organigrama. Mueva la tarjeta a la posición deseada. El navegador guarda la posición para su cuenta y organización. Para guardar la relación jerárquica del equipo, suelte la tarjeta sobre la del responsable.
* **Crear una conexión.** Trace una línea desde el punto de conexión inferior de la tarjeta del responsable hasta el punto superior de la tarjeta del miembro del equipo. También puede empezar en la parte superior de la tarjeta del miembro del equipo y arrastrar la línea hasta el responsable.
* **Eliminar una conexión.** Haga clic en la línea y luego en **×**. Para restablecer la conexión, seleccione **Deshacer**.
* **Asignar personas.** Arrastre a una persona desde **Sin gerente** hasta la tarjeta del responsable. Para asignar a varias personas, marque sus nombres, seleccione **Asignar selección** y busque al responsable.

DocBits rechaza las asignaciones que crean un ciclo, superan la profundidad máxima de la jerarquía o dan a una persona varios superiores directos. Las opciones **Importar CSV** y **Sugerir desde grupos** de **Establecer organización** sirven como punto de partida. Revise las asignaciones antes de aplicarlas.

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-org-dec26-es.png" alt="El organigrama de mi equipo muestra quién depende de quién. A la izquierda aparecen las personas sin responsable asignado."><figcaption><p>El organigrama de mi equipo muestra quién depende de quién. A la izquierda aparecen las personas sin responsable asignado.</p></figcaption></figure>

## Páginas relacionadas

* [Aprobar o rechazar una factura](approve-or-reject-invoices.md)
* [Configurar y probar aprobaciones de facturas](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Opciones de Configuración del Usuario](user-configuration-options.md)