# Roles de Admin y System Admin

DocBits tiene dos roles de administrador que se establecen por usuario en la página [Usuarios](README.md) (**Ajustes → Organización y acceso → Usuarios**): **Admin** y **System Admin**. Esta página explica la diferencia para que asigne el rol correcto a la cuenta correcta.

## Administrador y administrador del sistema

Suenan parecido, pero cumplen funciones distintas.

### Admin — una persona que gestiona su organización

Un **Admin** es una persona real de su equipo que tiene permiso para gestionar DocBits. Los Admin pueden:

* Abrir todas las áreas de **Ajustes** y cambiar cómo funciona su organización.
* Agregar nuevos usuarios, editarlos, activarlos o desactivarlos y decidir quién más se convierte en Admin.
* Configurar grupos, permisos, integraciones y flujos de trabajo.

Puede tener **tantos Admin como necesite**, y puede otorgar o retirar el rol de Admin a cualquier usuario en cualquier momento. La mayoría de los administradores de su equipo son de este tipo.

### System Admin — la cuenta que DocBits utiliza para trabajar por su cuenta

Un **System Admin** es **una cuenta especial por organización** que DocBits utiliza para acciones que ocurren **de forma automática, sin que nadie haga clic en un botón**, por ejemplo, cuando los documentos se importan desde el correo electrónico, se exportan a otro sistema o los reenvía un servicio conectado en segundo plano.

Piense en ella como la cuenta «robot» de la organización. Cuando el sistema hace algo por su cuenta, lo hace **como el System Admin**, de modo que esa actividad automática sea fácil de reconocer y no se confunda con el trabajo de los miembros reales de su equipo.

Un System Admin es especial en tres aspectos:

* **También es siempre un Admin.** Al elegir System Admin, esa cuenta recibe automáticamente todos los derechos de Admin.
* **Solo hay uno por organización.** Una vez que existe un System Admin, no puede marcar a otro usuario como System Admin.
* **Se puede definir al agregar el usuario o más adelante.** Marque **System Admin** en el diálogo **Agregar usuario** o **Editar usuario**. Si la organización ya tiene un System Admin, DocBits rechaza un segundo; desmarque primero la casilla en el System Admin actual. No puede cambiar el estado de System Admin de su propia cuenta.

> **Recomendación:** Cree una cuenta dedicada para este fin —por ejemplo, `system@your-company.com`— y márquela como System Admin. De esta manera, todo lo que DocBits haga de forma automática aparecerá claramente como **System Admin** en sus registros e historial de documentos, separado de sus usuarios reales.

### De un vistazo

| | Admin | System Admin |
|---|---|---|
| Acceso completo para gestionar la organización | Sí | Sí |
| Cuántos puede tener | Tantos como necesite | Solo uno |
| Se puede cambiar después de crear el usuario | Sí, en cualquier momento | Sí, en el diálogo Editar usuario (no para su propia cuenta) |
| Se usa para acciones automáticas en segundo plano | No | Sí |
| Siempre tiene derechos de Admin | — | Sí |

## Recomendaciones

* **Mantenga reducido el número de Admin.** Conceda derechos de Admin solo a las personas que realmente gestionan la organización. Los Admin pueden abrir todos los ajustes, así que cada Admin adicional supone un riesgo adicional. Revise de vez en cuando la columna **Admin** de la página Usuarios.
* **Proteja las cuentas de Admin con un segundo factor.** Utilice la [autenticación de dos factores](../../company-information/two-factor-authentication.md) para que una contraseña robada no sea suficiente.
* **Use una cuenta de System Admin dedicada** (por ejemplo `system@your-company.com`) y no la utilice para el trabajo diario.
* **Revise lo que hicieron los Admin.** [Access Audit](../../../log-settings/access-audit.md) registra las acciones de crear, actualizar y eliminar de su organización; la pestaña **Sign-ins** de [Activity & Audit](login-analytics.md) muestra cuándo iniciaron sesión las personas y qué intentos fallaron.
