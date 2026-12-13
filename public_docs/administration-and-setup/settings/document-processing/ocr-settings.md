# Configuración de OCR

## Descripción general

OCR (reconocimiento óptico de caracteres) convierte las páginas escaneadas en texto. Estos ajustes controlan con qué rigor comprueba DocBits la calidad del escaneo, si lee el texto ya incrustado en un PDF, qué versión de OCR utiliza y cómo se extraen los campos de cabecera y las tablas. Se aplican a toda la organización y los usan los administradores cuando los documentos se leen mal o los resultados de extracción cambian tras una actualización de OCR. Los cambios afectan a los documentos que se procesen después.

## ¿Qué ajuste para qué problema?

| Problema que ve | Ajuste que debe revisar | Qué cambia | Riesgo o efecto secundario |
| --- | --- | --- | --- |
| Se procesan escaneos de mala calidad y producen valores erróneos | Umbral de **Calidad de OCR** y gestión de la baja calidad | Los documentos por debajo del umbral se procesan igualmente, esperan su confirmación o se detienen con un error | Un umbral alto con **Detenerlo con un error** detiene por completo los documentos afectados; no se procesan más |
| Los escaneos inclinados se leen mal | **Utilizar DESKEW si está disponible** | Endereza las páginas escaneadas antes de leerlas | Cambia cómo se leen los escaneos, por lo que los resultados de documentos reescaneados o reprocesados pueden diferir ligeramente |
| Los PDF digitales son lentos o se leen de forma distinta a la esperada | **Utilice E-Text si está disponible** | Las páginas con texto incrustado usan ese texto; las demás se leen con OCR | Desactivarlo envía todas las páginas por OCR, lo que es más lento y puede cambiar los valores |
| Las columnas o los importes de las tablas son erróneos | **Utilizar los datos de la IA para las tablas si están disponibles** | Las celdas de tabla de los documentos leídos con OCR se rellenan con el texto reconocido por la IA | El contenido de las tablas puede cambiar en documentos leídos con OCR; no se aplica a documentos leídos a partir de texto incrustado |
| Faltan campos de cabecera o son erróneos | **Utilizar la extracción de reglas** y **Usar extracción AI** | Qué métodos encuentran los campos de cabecera, en el orden reglas primero, después IA | Desactivar uno elimina ese método de la extracción de cabecera |
| Las reglas de extracción existentes dejaron de coincidir tras una actualización de OCR, o configura una organización nueva | **Versión AI OCR** (**Nexus** o **Nexus Classic**) | Cómo se divide un texto como `D-64372` en elementos; véase la explicación en [Configuración general de OCR](#configuracion-general-de-ocr) | Cambiar de versión puede modificar los valores de los documentos que se procesen después |

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR y texto electrónico explicados: configuración, calidad y extracción de encabezados
{% endembed %}

## Cómo acceder a la configuración de OCR

Navegue a: **Configuración → Procesamiento de documentos → Configuración de OCR**.

<figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207-es.png" alt="Barra lateral de Configuración con el grupo Procesamiento de documentos desplegado y Configuración de OCR resaltada"><figcaption><p>Configuración de OCR en el grupo Procesamiento de documentos de la barra lateral de Configuración.</p></figcaption></figure>

## Calidad de OCR

En esta sección, puede establecer la calidad mínima del documento requerida para el procesamiento OCR ajustando el control deslizante de calidad. Mueva el control deslizante hacia la izquierda o hacia la derecha para disminuir o aumentar el umbral de calidad, respectivamente.

Si un documento no cumple con el nivel de calidad definido, puede elegir cómo continuar:

* **Procesarlo de todos modos**: el documento se procesa independientemente de su calidad. Los escaneos de mala calidad pueden producir entonces valores erróneos.
* **Ejecutar de nuevo después de la confirmación**: DocBits hace una pausa y solicita confirmación para continuar con el procesamiento. Esta es la opción seleccionada en el ejemplo.
* **Detenerlo con un error**: el procesamiento se detiene por completo (úselo con cuidado: los documentos afectados no se procesan más) y se muestra un error porque el documento no cumple el umbral de calidad requerido.

El umbral mostrado es un ejemplo; compruebe los resultados de extracción con documentos representativos de su proceso.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-es.png" alt="Calidad de OCR: umbral mínimo y opción de volver a ejecutar después de la confirmación. El valor mostrado es un ejemplo de configuración."><figcaption><p>Calidad de OCR: umbral mínimo y opción de volver a ejecutar después de la confirmación. El valor mostrado es un ejemplo de configuración.</p></figcaption></figure>

## Configuración general de OCR

<figure><img src="../../../.gitbook/assets/ocr-general-20261207-es.png" alt="Configuración general del OCR con los interruptores Utilice E-Text si está disponible y Utilizar DESKEW si está disponible y la lista de la versión AI OCR"><figcaption><p>La configuración general del OCR: E-Text, DESKEW y versión AI OCR.</p></figcaption></figure>

* **Utilice E-Text si está disponible**: el texto electrónico (E-Text) es el texto ya incrustado en los PDF creados digitalmente («born-digital»). Si esta opción está activada, DocBits comprueba cada página: las páginas con texto incrustado usan ese texto en lugar de OCR, mientras que las páginas escaneadas o basadas en imágenes se siguen leyendo con OCR. Suele ser más rápido, porque el texto digital no necesita reconocerse. Si el texto incrustado de un PDF no es utilizable (por ejemplo, caracteres ilegibles), DocBits lee el documento con OCR. Este ajuste está activado de forma predeterminada. Desactivarlo envía todas las páginas por OCR.
* **Utilizar DESKEW si está disponible**: corrige la inclinación de los documentos escaneados. Enderezar las imágenes inclinadas puede mejorar la precisión del OCR. Solo afecta a las páginas escaneadas y puede cambiar ligeramente cómo se leen.
*   **Versión AI OCR**\
    Define qué versión del reconocimiento de texto con IA de DocBits lee sus documentos. Además de las versiones numeradas (**1\_2**, **2\_0**, **2\_1**), puede elegir **Nexus** o **Nexus Classic**.

    * **Nexus** es la nueva versión de OCR. Lee el texto tal como está impreso. Un número de documento como `D-64372` se reconoce como un único elemento.
    * **Nexus Classic** lee los mismos documentos, pero trata los signos de puntuación, como los guiones, como elementos independientes, de modo que `D-64372` pasa a ser `D - 64372`.

    **¿Cuál debo elegir?** Utilice **Nexus** para las configuraciones nuevas. Si ya tiene reglas de extracción creadas con una versión anterior de OCR, seleccione **Nexus Classic**. Así, sus reglas existentes siguen funcionando exactamente como antes y no tiene que volver a crearlas.

    También puede cambiar de versión si no obtiene los resultados esperados o mientras investiga la calidad del OCR. Pase el cursor por el icono de ayuda situado junto a **Versión AI OCR** para ver una breve explicación en la aplicación. Cambiar de versión se aplica a los documentos que se procesen después y puede cambiar los valores que encuentran las reglas de extracción.

<figure><img src="../../../.gitbook/assets/ocr-version-nexus-es.png" alt="Configuración general del OCR con la lista de la versión AI OCR abierta: 1_2, 2_0, 2_1, Nexus y Nexus Classic"><figcaption><p>Configuración general del OCR con la lista de la versión AI OCR abierta: 1_2, 2_0, 2_1, Nexus y Nexus Classic</p></figcaption></figure>

## Configuración de OCR para tablas

* **Utilizar los datos de la IA para las tablas si están disponibles**: si esta opción está activada, el contenido de las celdas de tabla (columnas e importes) se toma del reconocimiento de texto con IA del documento en lugar del texto encontrado por la detección de tablas. Se aplica a los documentos que DocBits leyó con OCR, como los escaneos. En los documentos cuyo texto se leyó a partir de E-Text incrustado, DocBits sigue usando el texto incrustado para las tablas. El ajuste está activado de forma predeterminada. Si los valores de las tablas parecen erróneos en escaneos, compare el resultado con el ajuste activado y desactivado en algunos documentos típicos.

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-es.png" alt="Configuración del OCR para tablas: opción de utilizar los datos de la IA cuando están disponibles. El estado mostrado es un ejemplo de configuración."><figcaption><p>Configuración del OCR para tablas: opción de utilizar los datos de la IA cuando están disponibles. El estado mostrado es un ejemplo de configuración.</p></figcaption></figure>

## Configuración de OCR para campos de cabecera

* **Utilizar la extracción de reglas**: DocBits aplica las reglas de extracción configuradas para identificar los campos de cabecera. Desactívela solo si no quiere que las reglas entrenadas decidan los valores.
* **Usar extracción AI**: DocBits utiliza IA para detectar y extraer los campos de cabecera. Desactívela solo si los valores de la IA no deben usarse para los campos de cabecera.

Si ambas opciones están activadas, DocBits realiza la extracción en este orden: **extracción por reglas → extracción con IA**.

{% hint style="info" %}
Para obtener los mejores resultados y un comportamiento coherente, active ambas opciones. DocBits utiliza entonces los métodos basados en reglas y en IA de forma combinada en la extracción de cabecera.
{% endhint %}

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-es.png" alt="Configuración del OCR para los campos de cabecera: extracción por reglas y extracción con IA. Los estados mostrados son ejemplos de configuración."><figcaption><p>Configuración del OCR para los campos de cabecera: extracción por reglas y extracción con IA. Los estados mostrados son ejemplos de configuración.</p></figcaption></figure>

**Guías relacionadas** · [Procesamiento de documentos](README.md)
