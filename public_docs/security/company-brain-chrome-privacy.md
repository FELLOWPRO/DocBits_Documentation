# Política de privacidad de DocBits Company Brain para Chrome

En vigor desde el 17 de diciembre de 2026 · Versión 1.2.1

DocBits Company Brain le permite buscar en la base de conocimientos de su organización, hacer preguntas y guardar recortes web o notas desde el panel lateral de Chrome. **Al abrir el panel, la página que está viendo no se envía a DocBits.** Usted decide qué capturar. Antes de guardar, revise la vista previa y el espacio de trabajo seleccionado.

## Qué sucede cuando utiliza la extensión

- **Inicio de sesión.** Elija Sandbox (Test), Prod (EU) o Prod (US). Inicie sesión en el sitio web de DocBits. La extensión no recibe su contraseña. Chrome devuelve un código de autorización que la extensión canjea por un token de acceso mediante OAuth con PKCE. Para mostrarle el contenido disponible, DocBits trata los datos de su perfil de cuenta, las organizaciones a las que pertenece, sus permisos y los nombres e identificadores de los espacios de trabajo y las bases de conocimientos.
- **Búsqueda y chat.** Al enviar una consulta, la extensión la envía a DocBits junto con el espacio de trabajo y la base de conocimientos que ha seleccionado. Si hace una pregunta, también envía el identificador de la conversación y el modo de respuesta. DocBits puede utilizar mensajes anteriores y pasajes relevantes para generar una respuesta con fuentes. Las conversaciones pueden almacenarse en el servidor.
- **Recortes web.** Cuando solicita una captura, la extensión lee temporalmente el título y la URL de la pestaña activa y, según su elección, el texto seleccionado, una zona de la página o el texto del artículo. Elimina los parámetros de consulta y los fragmentos de las URL capturadas. Los títulos, las rutas y el texto aún pueden contener datos personales. Al guardar, se envían a DocBits el texto de la vista previa, el título y el enlace de origen que se muestre, o bien la URL seleccionada. Cuando se importa una URL, el servidor de DocBits solicita la página al sitio web de destino. El operador de ese sitio recibe la ruta solicitada y la dirección de red del servidor.
- **Notas.** Al guardar una nota, se envían su título y el texto en Markdown a la base de conocimientos seleccionada. Quienes tengan acceso a esa base pueden encontrar y leer los recortes y las notas guardados.
- **Atajos de teclado.** Chrome transmite a la extensión el comando activado para abrir el panel, iniciar una pregunta o preparar un recorte. La extensión no supervisa el historial de navegación ni registra las pulsaciones de teclas en las páginas web.

## Dónde se tratan los datos

El filtro opcional de IA de Chrome selecciona párrafos de la vista previa en su dispositivo. No envía ese texto a un servicio remoto de IA. DocBits procesa las búsquedas, la indexación y el chat en sus servidores. Según la configuración de su organización, los proveedores contratados de alojamiento, indexación e IA pueden tratar el contenido necesario para esas funciones, incluidas las preguntas, los extractos y el contexto de la conversación.

La extensión se conecta mediante HTTPS a los servicios de autenticación y de API de DocBits del entorno seleccionado. Estos servicios reciben datos de conexión, como su dirección IP y la hora de la solicitud, para prestar el servicio y protegerlo. DocBits utiliza infraestructura de DigitalOcean en Fráncfort para el entorno de producción de la UE y en San Francisco para el de EE. UU. Utilice únicamente una región autorizada por su organización y datos de ejemplo en Sandbox. Consulte con su administrador los proveedores, los lugares de tratamiento y las garantías previstas en el acuerdo de su organización para las posibles transferencias fuera del Espacio Económico Europeo.

## Almacenamiento y eliminación

Chrome guarda localmente el entorno seleccionado y el identificador público del cliente OAuth hasta que se borren los datos de la extensión o se desinstale. En el caso de los atajos pendientes, el almacenamiento temporal de la sesión conserva el comando, los identificadores de la pestaña y la ventana y la hora. La extensión mantiene en memoria los tokens de acceso y los borradores sin guardar. Al cerrar el panel, finaliza la sesión local. Al cerrar sesión, también se solicita la revocación del token.

Cerrar sesión o desinstalar la extensión no elimina del servidor los chats, las notas, los recortes ni los índices de búsqueda. Su organización determina su conservación conforme al acuerdo con DocBits y a las obligaciones legales aplicables. Solicite al administrador de su espacio de trabajo que elimine los contenidos guardados o las conversaciones. Las copias de seguridad caducan según el calendario aplicable. Consulte [Almacenamiento, conservación y eliminación de datos](data-storage-and-retention.md) para obtener información sobre el alojamiento, los registros y las copias de seguridad.

## Uso limitado

El uso y la transferencia de datos de los usuarios por parte de FELLOWPRO AG, incluida la información recibida a través de las API de Google, cumplen la [Política de datos de usuario de Chrome Web Store y sus requisitos de uso limitado](https://developer.chrome.com/docs/webstore/program-policies/limited-use). Solo utilizamos los datos para ofrecer, proteger y mejorar las funciones descritas aquí. No los vendemos ni los utilizamos para publicidad, evaluaciones de solvencia o concesión de préstamos. Solo los compartimos en la medida en que la política lo permita. El personal y los proveedores de servicios solo pueden leer el contenido con su consentimiento específico, por motivos de seguridad o legales, o en forma agregada y anonimizada para operaciones internas permitidas.

## Responsabilidad, derechos y contacto

FELLOWPRO AG, Anzinger Straße 21a, 85586 Poing, Alemania, proporciona la extensión. Su organización determina la finalidad y la base jurídica del tratamiento del contenido de su espacio de trabajo. Cuando FELLOWPRO trata dicho contenido por cuenta de su organización, actuamos como encargados del tratamiento conforme al acuerdo de tratamiento de datos aplicable. Para nuestras propias operaciones de gestión de cuentas y seguridad, nos basamos, cuando procede, en la ejecución de un contrato con usted y en nuestro interés legítimo en prevenir usos indebidos y proteger el acceso (artículo 6, apartado 1, letras b y f del RGPD).

Según la legislación aplicable, puede solicitar el acceso a sus datos, su rectificación, supresión o portabilidad y la limitación del tratamiento, oponerse al tratamiento, retirar su consentimiento con efectos futuros y presentar una reclamación ante una autoridad de protección de datos. Para cuestiones relativas a los datos del espacio de trabajo, diríjase a su organización. Si necesita ayuda, contacte con [FELLOWPRO Compliance](mailto:compliance@fellowpro.com) o con nuestro [delegado de protección de datos](mailto:info@datenbeschuetzerin.de). No envíe contraseñas ni tokens de acceso.
