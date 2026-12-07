# Acceso directo a la base de datos (DB Access)

DB Access da a su organización acceso de lectura a sus datos de DocBits mediante una conexión de base de datos, de modo que pueda consultarlos con un cliente de base de datos como DBeaver. Las credenciales se crean por organización; no están vinculadas a un usuario concreto.

## Requisitos previos

* El módulo **AI Document Warehouse** requiere una suscripción a Clickhouse (véase [Módulo](../README.md)). Pregunte a su contacto de DocBits si no está disponible en su organización.
* Necesita acceso a **Settings → Document Processing → Module** (grupo **Document Processing** de la barra lateral).

## Activar DB Access y obtener las credenciales

1. Vaya a **Settings → Document Processing → Module**.
2. Use los interruptores para activar las funciones que necesite:
   * **AI Document Warehouse**: activa las funciones de almacén relacionadas con la IA.
   * **DB Access**: activa el acceso a la base de datos para la organización.
3. La página muestra entonces los datos de conexión:
   * **Username**: un nombre de usuario único.
   * **Password**: guárdela de forma segura. Cópiela de inmediato y manténgala fuera de documentos compartidos.
   * **Database**: el nombre de la base de datos.
   * **Host**: el nombre del host.
   * **Port**: el puerto del servidor de base de datos.
   * **SSL Mode**: la conexión requiere `sslmode=require`.
4. Use el icono de copiar situado junto a cada campo para copiar el valor en su cliente de base de datos.

## Conectar con DBeaver

### Conectar mediante host

1. Elija **PostgreSQL** como tipo de conexión.
2. Rellene el host, el puerto, la base de datos, el nombre de usuario y la contraseña.
3. En la pestaña **SSL**, seleccione **Use SSL** y establezca **SSL mode** en **require**.

### Conectar mediante URL

Rellene los campos de la URL con los valores de la página Módulo:

* Sustituya Host por el host indicado.
* Sustituya Port por el puerto indicado.
* Sustituya Database por el nombre de la base de datos indicado.
* Use el nombre de usuario y la contraseña indicados.

### Probar y explorar

1. Seleccione **Test Connection** para comprobar las credenciales y los datos de conexión. Si la prueba es correcta, conéctese.
2. En su cliente de base de datos, abra la sección de **esquemas** o **tablas** y compruebe las tablas disponibles.

## Permisos y riesgos

* Cualquier persona que tenga las credenciales puede consultar los datos de la organización a través de la conexión de base de datos. Compártalas solo con personas autorizadas a ver estos datos.
* Esta página no describe los derechos de acceso del usuario de la base de datos (por ejemplo, si es de solo lectura). Confírmelos con el soporte de DocBits antes de entregar las credenciales a otras personas.
* No guarde la contraseña en lugares sin protección. Si personas no autorizadas llegan a conocer la contraseña, póngase en contacto con el soporte.
