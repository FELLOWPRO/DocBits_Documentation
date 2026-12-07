# Creación y edición de scripts

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
Scripts de documentos de DocBits explicados: automatice la lógica personalizada en su flujo de trabajo de documentos
{% endembed %}

Cree un script cuando quiera que DocBits aplique su propia regla a cada documento de un tipo de documento. Los scripts se escriben en Python; el editor no tiene selección de lenguaje. Necesita el módulo **Document Script** (de lo contrario falta el enlace **Scripts**) y una cuenta de administrador (de lo contrario el editor muestra una tarjeta **No access**). Esta página explica el editor y muestra un primer ejemplo que funciona. La activación y desactivación de scripts, las versiones y el orden de ejecución se tratan en [Activación y administración de scripts](script-activation-and-management.md).

## Crear un script

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos** y seleccione **Scripts** en la tarjeta del tipo de documento.
2. Haga clic en **Nuevo**. Se abre el editor de scripts.
3. Rellene los campos de la parte superior del editor:

| Campo | Significado |
| --- | --- |
| **Name** | Un nombre significativo que describa la finalidad del script. |
| **Document Type** | El tipo de documento al que se aplica el script. |
| **Sub Document Type** | Opcional. Limita el script a un subtipo de documento. |
| **Trigger On** | Cuándo se ejecuta el script, por ejemplo **After Extraction** o **Before Validation**. Consulte la lista en [Script](README.md). |
| **Execution order** | Un número entero a partir de 0. Entre los scripts con el **mismo disparador**, se ejecutan primero los números más bajos; los scripts con disparadores distintos se ejecutan en el orden de los pasos de procesamiento, y **All** se ejecuta al final. |

4. Escriba el código. Cada script recibe el documento como `document_data`; las funciones disponibles se describen en [Programación en DocBits](scripting-in-docbits/README.md). Un script nuevo comienza con una plantilla. La barra de herramientas del editor ofrece **Format**, **Undo Unsaved Changes**, **Save**, el chat de IA ([Asistente de IA en el editor de scripts](script-ai-assistant.md)) y **Show Version History**.
5. Haga clic en **Save**.

## Un primer ejemplo

Este script convierte símbolos y palabras de moneda en códigos ISO. Establezca **Trigger On** en **After Extraction** y el tipo de documento en **Invoice**.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

Encontrará más ejemplos en los [scripts de ejemplo](scripting-in-docbits/sample-scripts/README.md).

## Antes de confiar en un script

Un script activo se ejecuta en cada documento nuevo del tipo de documento. Tras guardar, compruebe el estado **Activo/Inactivo**, pruebe el script procesando documentos representativos (el editor no tiene un botón **Test**) y manténgalo inactivo hasta que el resultado sea correcto. Consulte [Prueba de scripts](testing-scripts.md).

Para cambiar un script que ya está publicado, cree un borrador desde su historial de versiones; consulte [Activación y administración de scripts](script-activation-and-management.md).
