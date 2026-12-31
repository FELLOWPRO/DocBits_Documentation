# Diagnosticar la conexión WebSocket

¿Los documentos nuevos solo aparecen al volver a cargar el [panel](dashboard/README.md)? Si la lista o los contadores dejan de actualizarse, los administradores pueden usar **WebSocket Debug Console** para comprobar la conexión en tiempo real antes de enviar una incidencia o cuando lo solicite soporte.

## Abrir la consola

Inicie sesión como administrador. Busque **WebSocket Debug Console** en la búsqueda rápida o abra `/debug-websocket` en su entorno, por ejemplo `https://sandbox.docbits.com/debug-websocket`. Para investigar otros problemas de conexión, el [recopilador de depuración](debug-collector.md) registra las solicitudes de red, los errores y los datos del entorno de la sesión.

<figure><img src="../../.gitbook/assets/diagnostic-socket-es-20261231.png" alt="WebSocket Diagnostics con estado de conexión, autenticación, origen de datos y pruebas manuales"><figcaption><p>El perfil en español muestra los controles en inglés. Se han ocultado detalles de la conexión y de la sesión.</p></figcaption></figure>

## Comparar la conexión con el flujo de datos

Lea juntos estos tres indicadores de **WebSocket Diagnostics**.

1. **Connection Status** muestra la dirección y el estado. **Connecting...** indica que se intenta abrir la conexión, **Connected** que está abierta y **Error** que hubo un fallo.
2. **Authentication** indica si se ha autenticado la sesión y muestra la longitud del token. Si ve **Connected** y **Not authenticated** a la vez, la conexión está abierta pero la sesión sigue sin autenticar. Esto puede explicar la falta de actualizaciones.
3. **Dashboard Data Flow** muestra la fuente de datos, la última actualización, el número de documentos y el indicador interno de datos. **HTTPS API** significa que el panel usa solicitudes individuales. **WebSocket** indica que utiliza la conexión en tiempo real.

**Real-time Logs (Last 10)** presenta hasta diez mensajes, del más reciente al más antiguo. El azul identifica información, el verde indica éxito, el naranja señala advertencias y el rojo indica errores. Guarde los mensajes útiles antes de vaciar la lista con **Clear Logs** para reproducir el problema.

## Hacer pruebas manuales

| Opción de Manual Testing | Resultado |
| --- | --- |
| **Test WebSocket Connection** | Vuelve a establecer la conexión y registra el resultado. Compruebe otra vez la autenticación. |
| **Request Dashboard Data** | Solicita datos del panel por la conexión en tiempo real. Compare la respuesta con los documentos esperados. |
| **Export Diagnostics** | Descarga un archivo JSON con el estado de conexión, los mensajes recientes y el flujo de datos. |

En **Live Testing** puede aislar cada paso.

- **WebSocket Endpoint** muestra la dirección. **Test Endpoint Accessibility** envía una solicitud web normal. Que el servidor responda no garantiza que lleguen las actualizaciones.
- En **Dashboard Data Request** puede indicar filtros en formato JSON. Use `{}` para probar sin filtros adicionales. Si recibe cero documentos, compruebe la organización, los permisos y los filtros.
- En **Channel Subscription**, **Subscribe** activa la suscripción al canal y **Unsubscribe** la cancela. El canal predeterminado es `dashboard`. Sin suscripción no recibirá sus actualizaciones.
- **Last Response** muestra la última respuesta en JSON, con las horas y los posibles errores.

## Enviar el resultado a soporte

Después de probar la conexión y solicitar datos, revise los mensajes más recientes. Retire los datos confidenciales del archivo exportado y de las respuestas copiadas. Al [crear un ticket](technical-support-in-docbits/create-a-ticket.md), indique la hora, qué esperaba ver y qué ocurrió. Adjunte la información necesaria.
