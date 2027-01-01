# Integraciones con terceros

En **Integraciones con terceros** puede conectar DocBits con sistemas externos como Infor ION y Vertex Tax. Solo los administradores de la organización pueden modificar una conexión.

Abra **Configuración** y seleccione **Integraciones con terceros** en el grupo **Sistema y administración** de la barra lateral. Cada integración tiene su propia tarjeta. Al añadir una integración, verá los tipos disponibles y cuáles están ya conectados.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-es.png" alt="Integraciones con terceros en la barra lateral, entre Integración y SSO y Watchdog" width="242"><figcaption></figcaption></figure>

## Infor ION

Seleccione **Infor ION**. A través de Infor ION API Gateway, DocBits puede consultar datos de Infor M3, LN o CSD y buscar documentos en Infor Document Management (IDM). El campo **Nombre de la conexión** es opcional. Use un nombre como `Infor PROD` para que su equipo identifique la conexión.

### Elegir el tipo de conexión

En **How should DocBits connect to Infor?**, elija cómo se autentica DocBits en Infor.

| Tipo de conexión | Requisito | Inicio de sesión |
|---|---|---|
| **Infor APIs** | Infor API Gateway | Una cuenta de servicio compartida por toda la organización |
| **Infor MCP servers** | Infor Velocity Suite | Cada persona utiliza su propia cuenta de Infor |

La tarjeta indica qué tipo de conexión está en uso. Solo puede estar activo uno a la vez. El cambio se aplica al pulsar **Guardar**. DocBits conserva la configuración anterior por si desea volver a utilizarla.

### Configurar las API de Infor

1. Si lo desea, asigne un nombre a la conexión.
2. En el apartado de credenciales, que aparece como **Cartas credenciales**, arrastre el archivo `.ionapi` de Infor ION API o pulse en el área de carga para seleccionarlo. Solo se admiten archivos con esa extensión. DocBits envía el archivo al servidor y no muestra su contenido. Puede sustituirlo o eliminarlo más adelante.
3. En **Infor systems**, active los sistemas que quiera consultar.
   * **Infor LN** permite consultar pedidos, recepciones, artículos y socios comerciales.
   * **Infor M3** permite consultar pedidos, entregas, artículos y proveedores.
   * **Infor Document Management (IDM)** permite buscar los detalles de los documentos y funciona con ambos sistemas.
4. Indique la empresa de cada sistema activado y, si procede, la división de M3. El identificador de empresa de CSD admite hasta ocho letras o dígitos. Para borrar un valor guardado, vacíe el campo y guarde los cambios.
5. Pulse **Guardar** y, a continuación, **Conexión de prueba**. La prueba utiliza los últimos datos guardados.

Las conexiones existentes con **Infor CSD** (CloudSuite Distribution, antes SX.e) se mantienen. Aún no se pueden activar API individuales de CSD.

La tarjeta **Estado de la conexión** indica si la conexión está establecida, pendiente de prueba, sin configurar o si se ha producido un error. También muestra el identificador del entorno de Infor, el servidor, la fecha de la última prueba y si las credenciales están cifradas. Si el servidor carece de clave de cifrado, DocBits guarda las credenciales sin cifrar. Cuando haya una clave disponible, DocBits las cifrará la próxima vez que guarde la conexión.

### Elegir qué API puede consultar DocBits

Cuando cambie la selección en **Infor systems**, pulse **Guardar** para actualizar la lista **API disponibles**. Al principio, todas las API están desactivadas. Cada una indica si el riesgo es bajo, medio o alto. Active las de alto riesgo solo si necesita consultar datos sensibles, como precios o pagos.

**Cada cambio de un interruptor de API se guarda de inmediato.** No hace falta volver a pulsar **Guardar**. DocBits accede a los datos en modo de solo lectura con la cuenta de servicio de la conexión. Los administradores de la organización pueden consultarlos a través de la interfaz MCP de DocBits.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-es.png" alt="API disponibles de Infor M3 e Infor IDM con los tres niveles de riesgo y el aviso de guardado inmediato" width="800"><figcaption></figcaption></figure>

### Configurar los servidores MCP de Infor

Seleccione **Infor MCP servers** y active los servidores que necesite entre los disponibles en su entorno de Infor.

* **Infor LN** permite consultar pedidos, artículos y socios comerciales.
* **Infor M3** permite consultar datos de M3. Antes debe habilitar las herramientas correspondientes en Infor.
* **Infor IDM** permite buscar documentos.

Pulse **Guardar**. Cada persona inicia sesión con su propia cuenta de Infor, por lo que no se necesita ningún archivo `.ionapi`.

### Eliminar una conexión

Al pulsar **Borrar**, se eliminan las credenciales y la configuración de las API de Infor. Para volver a usar la conexión, deberá configurarla de nuevo. Si su organización utiliza los servidores MCP de Infor, estos seguirán activos.

## Vertex Tax

Abra **Configuración** → **Integraciones con terceros** → **Vertex Tax**. Siga las instrucciones de [Verificación de Vertex Tax](global-settings/document-types/more-settings/vertex-tax-verification.md).
