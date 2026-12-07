# Expresiones regulares (Regex)

Una expresión regular (regex) describe un patrón de texto, por ejemplo una palabra como «Gutschrift» o la forma de un número de pedido. DocBits usa expresiones regulares en dos lugares: para clasificar documentos con el Regex Manager y dentro de los scripts para leer o limpiar valores.

## Clasificar documentos con el Regex Manager

El Regex Manager clasifica un documento buscando un patrón en su texto. Si el patrón coincide, el documento recibe el tipo de documento (y, en el caso de un patrón de origen, el origen) al que pertenece el patrón. Un patrón para «Gutschrift» puede, por ejemplo, clasificar un documento como nota de crédito.

Se trabaja con él al crear un tipo de documento personalizado: elija **Regex** en lugar de **Auto** en el paso de creación. No hay una entrada Regex independiente en las tarjetas de tipo de documento. Los pasos se describen en [Regex Manager](../../../../setup/document-types/regex-manager.md).

## Usar expresiones regulares en scripts

Los scripts pueden buscar y sustituir texto con las funciones `re_search`, `re_sub` y `re_findall`, por ejemplo para extraer un número de pedido del texto del documento o para eliminar caracteres no deseados de un número de factura. Consulte [Funciones de utilidad](../script/scripting-in-docbits/utility-functions.md) y [Programación en DocBits](../script/scripting-in-docbits/README.md).

## Escribir y probar un patrón

1. Anote qué debe encontrar el patrón y reúna ejemplos reales, incluidos valores que **no** deben coincidir.
2. Mantenga el patrón lo más sencillo posible. Use `\d` para un dígito, `\w` para una letra, un dígito o un guion bajo, `\s` para un espacio, `.` para cualquier carácter, `?` para cero o uno, `+` para uno o más y `*` para cualquier número de repeticiones. Escape los caracteres especiales como `.` con una barra invertida si se refiere al carácter en sí.
3. Sea lo bastante específico para evitar falsas coincidencias, por ejemplo `Order number:\s*(\d+)` en lugar de `\d+`.
4. Pruebe con documentos de distintos proveedores y diseños antes de confiar en el patrón. En un entorno de cliente, pruebe primero en una organización de prueba.
5. Documente para qué sirve el patrón, de modo que sus compañeros puedan mantenerlo.

Si un patrón coincide con demasiado, revise las partes voraces como `.*` y hágalas más específicas. Si no coincide con nada, revise los espacios, los saltos de línea y los caracteres especiales del texto del documento.
