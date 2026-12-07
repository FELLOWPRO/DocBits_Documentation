# Modelos y etiquetas

### Descripción general

La opción **Models & Labels** desbloquea el área de **AI Models** en DocBits. Cuando está activada, aparece una pestaña adicional **AI Models** en la página de configuración **Classify & Extract**, donde puede gestionar los modelos de IA personalizados que se usan para reconocer y extraer datos de sus documentos.

Un **modelo** es aquí un modelo de IA personalizado que su organización utiliza para reconocer y extraer datos de sus propios tipos de documentos, además de los modelos integrados. Para los demás ajustes de extracción, consulte [Classification and Extraction](../classification-and-extraction/README.md) y [AI Model](../classification-and-extraction/ai-model.md).

Esta opción está **desactivada de forma predeterminada**.

### ¿Qué hace?

* **Activada** — Se muestra una pestaña **AI Models** en la página Classify & Extract (Configuración → Procesamiento de documentos → Classify & Extract). Desde allí puede ver y gestionar los modelos personalizados de su organización.
* **Desactivada** — La pestaña AI Models se oculta y la gestión de modelos personalizados no está disponible.

{% hint style="info" %}
Esta opción controla el acceso a la **gestión de modelos de IA personalizados**. Está pensada para organizaciones que entrenan o mantienen sus propios modelos de extracción.
{% endhint %}

### Cómo usarla

1. Vaya a **Configuración**.
2. Seleccione **Procesamiento de documentos**.
3. Seleccione **Módulo** y abra **Document Integration**.
4. Abra la sección **Tipo de documento**.
5. Busque **Models & Labels** y active el interruptor.
6. La pestaña **AI Models** aparece entonces en la página **Classify & Extract** (**Settings → Document Processing → Classify & Extract**), donde puede gestionar sus modelos personalizados.

Solo los administradores pueden cambiar los ajustes de los módulos.

### Cuándo usar esta función

* **Modelos de IA personalizados**: Cuando su organización usa sus propios modelos entrenados para clasificación o extracción.
* **Configuraciones avanzadas**: Cuando un equipo mantiene y ajusta modelos como parte del procesamiento de documentos.
* **Déjela desactivada** en configuraciones estándar que solo utilizan los modelos integrados.
