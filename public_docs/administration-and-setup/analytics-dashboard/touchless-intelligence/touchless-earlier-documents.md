# Incluir documentos anteriores

DocBits registra un resultado Touchless **mientras un documento avanza por el procesamiento**. Un documento que ya estaba terminado antes de activar Touchless Intelligence todavía no tiene resultado, por lo que no aparece en ninguna cifra del informe. El escaneo que se describe aquí reconstruye esos resultados a partir del historial del documento, de modo que el informe también abarca el período anterior a la activación de la función.

Solo lo necesita una vez. Después del escaneo, cada documento nuevo recibe su resultado en tiempo real.

## Iniciar el escaneo

Un administrador lo inicia en los ajustes, no en el informe:

1. Abra **Settings → Document Processing → Module → Dashboards & Analytics**.
2. Compruebe que **Analytics dashboard** está activado. La tarjeta del escaneo solo aparece mientras está activado.
3. En la tarjeta **Incluir documentos anteriores en el informe Touchless**, seleccione **Escanee documentos anteriores**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-status-es.png" alt="Escaneo de documentos anteriores con el estado Aún no se ha ejecutado"><figcaption><p>El escaneo todavía no se ha iniciado. Si solo ve el estado, pida a un administrador que inicie el escaneo en la configuración del módulo.</p></figcaption></figure>

El escaneo abarca los **últimos 12 meses**. Solo lee el historial de los documentos y añade datos al informe. No modifica ningún documento ni ningún ajuste. Si no tiene permiso para iniciar el escaneo, DocBits responde con el mensaje **No tienes permiso para iniciar el escaneo.**

## Qué ve mientras se ejecuta

| Indicación | Significado |
| --- | --- |
| **Aún no se ha ejecutado** | El escaneo nunca se ha iniciado. |
| **Exploración…** | Se están leyendo documentos. Una barra y un porcentaje muestran el avance, y una línea como **1.200 de 4.000 documentos escaneados** da las cifras. |
| **Escaneado: calculando los resultados** | Ya se han leído todos los documentos. La línea **Los documentos 250 aún se están calculando.** va bajando mientras se derivan las cifras del informe. |
| **Terminado** | Listo. La línea **Los documentos anteriores 1.800 forman parte del informe.** indica cuántos se han añadido. |
| **Cancelado: los documentos ya escaneados se conservan** | Seleccionó **Cancelar escaneo**. No se pierde nada de lo que ya se había escaneado. |
| **Dejó de responder; puedes volver a iniciarlo** | El escaneo se detuvo, por ejemplo porque se reinició un servicio. Seleccione **Continuar escaneando**. |
| **Fallido** | No se pudo completar el escaneo. Seleccione **Continuar escaneando** para intentarlo de nuevo. |

**Cancelar escaneo** está disponible mientras el escaneo se ejecuta. **Continuar escaneando** aparece después de una cancelación, un fallo o una detención, siempre que aún falten documentos, y retoma el trabajo donde terminó el escaneo. Cuando todos los documentos de los 12 meses ya tienen su resultado, no queda nada que iniciar.

Si aparece la línea **No se pudieron escanear los documentos 3**, DocBits no pudo reconstruir el resultado de esos documentos. Se cuentan aparte y no detienen el escaneo. Si la cifra es grande, póngase en contacto con el soporte de DocBits e indique la cifra.

## Cómo se reconstruye un resultado

DocBits reproduce el historial registrado de cada documento con **las mismas reglas que juzgan un documento en tiempo real**. Por tanto, un documento reconstruido y uno en tiempo real se clasifican en los resultados (Totalmente sin contacto, Solo para aprobación, Intervención manual, Excepciones de procesamiento) con un único conjunto de reglas. DocBits guarda un resultado reconstruido marcado como tal, de modo que se distingue de una observación en tiempo real.

### Qué no puede mostrar el historial

* **Una corrección que nunca cambió el estado.** Si una persona corrigió un campo o una tabla y el estado del documento no cambió, el historial no deja ningún rastro. Un documento así puede parecer touchless sin serlo.
* **Documentos sin un historial utilizable.** Para ellos DocBits usa al usuario que guardó el documento por última vez. Un error de suposición aquí solo puede contar un documento como tocado, nunca como touchless.

Trate las cifras del período reconstruido como una **buena estimación, no como un recuento exacto**. Las cifras posteriores al escaneo son exactas, porque se registran en tiempo real. Si compara un período anterior y otro posterior a la activación de la función, indique que la parte anterior está reconstruida.

## Leer el informe después

Después de **Terminado**, seleccione **90D** en el informe. Los documentos anteriores quedan incluidos en las cifras clave y en la tendencia. Un documento que terminó hace mucho tiempo y se cuenta como **Excepciones de procesamiento** con el motivo **Atascado en el proceso** se explica en el apartado «Atascado en el proceso» de [Usar el panel](touchless-dashboard.md).

## Páginas relacionadas

* [Touchless Intelligence](.)
* [Usar el panel](touchless-dashboard.md)
* [Métricas y cálculo](touchless-metrics.md)
