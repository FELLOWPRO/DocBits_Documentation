---
description: "Identifique la familia, la sintaxis, la versión y el perfil de eDocs configurados antes de probar el procesamiento de documentos."
---

# Formatos, versiones y guías por país de eDocs

Los documentos electrónicos de factura llegan en muchos formatos. Esta página y las guías por país le ayudan a saber si DocBits tiene una configuración para el formato que recibe, qué versiones están disponibles y dónde encontrarlas en los ajustes. Empiece por el documento de origen y la guía del país correspondiente. El nombre de un país por sí solo no identifica un formato de archivo.

{% hint style="info" %}
Las guías describen las reglas y los componentes de configuración disponibles; no certifican todos los archivos, los requisitos legales ni el despliegue en producción. Su organización puede sobrescribir los valores predeterminados.
{% endhint %}

## Cómo interpretar la matriz de compatibilidad

Un formato tiene cuatro propiedades independientes. Ejemplos:

* **Familia:** el formato de documento electrónico, por ejemplo XRechnung, Factur-X, KSeF o CFDI.
* **Sintaxis:** el contenido real, por ejemplo XML CII, XML UBL o un PDF con XML incrustado. Un PDF escaneado, una exportación JSON o una imagen QR no equivalen a ese contenido XML.
* **Versión:** la publicación o versión de esquema declarada, por ejemplo 3.0.2 para XRechnung. Una etiqueta de familia genérica no demuestra la compatibilidad con todas las versiones.
* **Perfil:** un subconjunto de negocio o de datos, por ejemplo BASIC, EN16931, EXTENDED o la autofacturación. Un perfil no es una versión de publicación.

Cada formato de las guías por país se muestra con sus **componentes**. Cada componente es un paso de configuración independiente:

| Componente | Qué hace |
| --- | --- |
| Reconocimiento | DocBits identifica el archivo como este formato y documento de negocio. |
| Transformation | Convierte el XML de origen en un árbol XML estructurado. |
| Preview | Define la vista legible del documento. |
| Extraction Paths | Rellena los campos y las columnas de tabla de DocBits a partir del XML transformado. |

Un perfil configurado no tiene necesariamente su propia regla de reconocimiento. El tipo de documento que figura en una guía por país es el tipo bajo el cual se busca la configuración; una Transformation puede aun así clasificar una nota de crédito mediante un mapeo de Invoice, por lo que debe probar una nota de crédito y comprobar el tipo almacenado. Representar un archivo o extraer sus datos tampoco verifica por sí solo todas las reglas legales, las firmas, la autorización fiscal o la entrega por red.

## Notas importantes

* Las entradas del catálogo describen la configuración disponible. Compruebe las reglas vigentes en su organización y pruebe archivos de origen representativos antes de confiar en un formato.
* El procesamiento de archivos, la validación legal y la transmisión por red requieren comprobaciones independientes.
* **Chorus Pro** es una plataforma de transmisión. Procesar XML Factur-X o Peppol no establece la conectividad con Chorus Pro ni la autorización fiscal. Confirme por separado el conector, el entorno y el proceso de transmisión necesarios.
* Para un requisito adicional, conserve una muestra original e identifique su formato, sintaxis, versión, perfil y tipo de documento de negocio. Compárelo con la guía del país y pruebe después la extracción y la exportación necesarias en su organización.
* Referencias de versión: [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Guías por país

La tabla enlaza con la guía de cada país o región y con una guía internacional. Cada guía enumera las etiquetas exactas de formato tal como aparecen en DocBits, los tipos de documento y los componentes disponibles.

| País / región | Familias y alcance de versiones |
| --- | --- |
| [Austria](austria.md) | ebInterface 4.3, 5.0, 6.0 y 6.1 tienen entradas independientes. |
| [Dinamarca](denmark.md) | OIOUBL 2.1 es la entrada danesa identificada por nombre. |
| [Finlandia](finland.md) | Finvoice 1.3, 2.0, 2.01 y 3.0 tienen entradas independientes. TEAPPSXML es otra familia. |
| [Francia](france.md) | Factur-X tiene entradas genéricas y específicas de publicación, incluidas 1.0.05, 1.08 y 1.09. VRBL FR CIUS 1.0 es independiente. |
| [Alemania](germany.md) | XRechnung tiene trece etiquetas de versión de 1.0 a 3.0.2, cada una en CII y UBL. ZUGFeRD incluye perfiles antiguos y entradas 2.5 en CII y UBL. |
| [Italia](italy.md) | FatturaPA es la familia italiana configurada. |
| [Países Bajos](netherlands.md) | SI-UBL 2.0 tiene una entrada dedicada. |
| [Noruega](norway.md) | EHF Factura 3.0 figura junto a EHF Pedido, Respuesta de pedido y Aviso de despacho. |
| [Polonia](poland.md) | KSeF tiene entradas genéricas, FA2 y FA3. |
| [Eslovenia](slovenia.md) | e-SLOG 1.6 y 2.0 tienen entradas independientes. |
| [España](spain.md) | Facturae tiene entradas genéricas, 3.2, 3.2.1 y 3.2.2. |
| [Suecia](sweden.md) | Svefaktura 1.0 es la entrada sueca identificada por nombre. |
| [Australia](australia.md) | PINT A-NZ tiene entradas de reglas para facturas y notas de crédito compartidas con Nueva Zelanda. |
| [Nueva Zelanda](new-zealand.md) | PINT A-NZ tiene entradas de reglas para facturas y notas de crédito compartidas con Australia. |
| [India](india.md) | India GST E-Invoice y GST CreditNote tienen entradas independientes. |
| [Indonesia](indonesia.md) | Indonesia E-Faktur es la familia configurada. |
| [China](china.md) | El catálogo incluye Fapiao, E-Fapiao, General VAT Invoice y Special VAT Invoice. |
| [Japón](japan.md) | JP PINT y JP PINT Self-Billing son entradas independientes. |
| [Corea del Sur](korea.md) | Korea E-Tax Invoice y Korea NTS son familias configuradas. |
| [Malasia](malaysia.md) | MyInvois tiene entradas de reglas para facturas y notas de crédito. |
| [Filipinas](philippines.md) | Philippines EIS es la familia configurada. |
| [Singapur](singapore.md) | InvoiceNow tiene entradas para facturas y notas de crédito. InvoiceNow SG es otra etiqueta configurada. |
| [Taiwán](taiwan.md) | Taiwan eGUI es la familia configurada. |
| [Tailandia](thailand.md) | Thailand E-Tax Invoice es la familia configurada. |
| [Vietnam](vietnam.md) | Vietnam E-Invoice es la familia configurada. |
| [Argentina](argentina.md) | Argentina AFIP y Factura Electronica son etiquetas configuradas. |
| [Brasil](brazil.md) | Brasil tiene entradas NF-e, NFC-e, CT-e, NFS-e y SPED NFS-e. NFS-e incluye las versiones 1.00 y de 2.00 a 2.04; SPED incluye 1.00.02 y 1.01. |
| [Chile](chile.md) | Chile DTE tiene entradas de facturas, notas de crédito y guías de despacho. |
| [Colombia](colombia.md) | Colombia Factura Electronica y Documento Soporte tienen entradas independientes. |
| Costa Rica | Actualmente no hay configurada ninguna entrada de formato específica de Costa Rica. El procesamiento integrado actual no está confirmado: pida al soporte que verifique el mapeo desplegado y pruebe un archivo de origen representativo antes de ponerlo en producción. |
| [Ecuador](ecuador.md) | Ecuador SRI tiene entradas genéricas, 1.0.0, 1.1.0, 2.0.0 y 2.1.0. La retención es un tipo de documento independiente. |
| [México](mexico.md) | Mexico CFDI 3.3 y 4.0 tienen entradas independientes. |
| [Paraguay](paraguay.md) | Paraguay DTE, SIFEN y SIFEN 150 son etiquetas configuradas. |
| [Perú](peru.md) | Peru CPE tiene entradas genéricas, UBL 2.0 y UBL 2.1. Factura Electronica es otra etiqueta. |
| [Uruguay](uruguay.md) | Uruguay CFE tiene entradas genéricas, 24 y 25. También figuran E-Factura y E-Nota Credito. |
| [Kazajistán](kazakhstan.md) | Kazakhstan ESF es la familia configurada. |
| [Arabia Saudí](saudi-arabia.md) | ZATCA Fatoorah, Reporting, Simplified y Tax Invoice tienen entradas independientes. |
| [Turquía](turkey.md) | Turkey E-Fatura y E-Arsiv son familias configuradas independientes. |
| [Emiratos Árabes Unidos](united-arab-emirates.md) | UAE VAT Invoice es la etiqueta configurada. |
| [Internacional](international.md) | Las entradas internacionales incluyen Peppol BIS 3.0, UBL 2.1, CII puro, EDI, INVOIC02, cXML, OCI, BOD y SPS Commerce RSX 7.7.4. |

## Factur-X / ZUGFeRD: no deduzca una versión de publicación sin pruebas

Un CII Guideline ID armonizado puede identificar una familia y un perfil aunque varias publicaciones compartan el mismo marcador 1p0. Factur-X XMP Version 1.0 es un marcador de esquema, no una publicación como 1.08 o 1.09. El XMP de ZUGFeRD puede declarar su versión. Si no se dispone de metadatos de una fuente autorizada, mantenga el resultado de familia genérica y confirme el archivo original con el remitente.

MINIMUM y BASIC WL pueden omitir información de líneas de detalle necesaria en procesos posteriores. BASIC, EN16931/COMFORT y EXTENDED ofrecen distintas coberturas de datos. Un perfil más amplio puede incluir campos que su asignación de extracción no utiliza. Compruebe los campos necesarios con ejemplos reales.

## Lea la matriz de componentes de las páginas por país

Cada guía por país enumera las etiquetas exactas de formato, el tipo de documento al que se aplican y qué componentes de configuración existen:

* **C** = clasificación (reconoce el archivo como este formato), **T** = Transformation, **P** = Preview, **E** = Extraction Paths.
* Un guion significa que la comprobación no informó de un componente propio para este formato y tipo de documento exactos. No excluye un mapeo compartido o de reserva. Verifique el mapeo vigente con un archivo representativo antes de confiar en él.
* El tipo de documento es la clave de búsqueda de la regla (por ejemplo `INVOICE` o `CREDIT_NOTE`). No garantiza el tipo de factura almacenado finalmente: una transformación puede clasificar una nota de crédito mediante un mapeo `INVOICE`.

## Compruebe un formato en su organización

1. Conserve el XML original o el PDF con su XML incrustado. Consulte el espacio de nombres, el identificador de esquema o de personalización y la versión y el perfil declarados.

2. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el documento de negocio correspondiente (por ejemplo **Invoice**) y abra **E-Doc**. Busque el formato de documento electrónico exacto que aparece en la guía.

3. Compruebe el origen Default o Custom que se está utilizando y su versión de configuración activa. Revise Transformation, Preview y Extraction Paths. Guardar un borrador no lo activa.

4. Pruebe archivos de origen representativos de cada sintaxis, versión y documento de negocio que necesite. Verifique los campos clave, los importes, los impuestos, la clasificación como factura o nota de crédito y la exportación al ERP.

5. Confirme por separado la política de validación y el transporte. Conserve las asignaciones personalizadas y compruebe las aprobaciones y el historial de exportación antes de reiniciar documentos existentes.

Para las notas de crédito que aparecen como facturas y para la activación segura de un cambio, consulte las [pruebas de aceptación](../credit-note-recognized-as-invoice.md).

Para revisar o cambiar formatos con un asistente de IA, consulte [Configurar DocBits con Claude o Codex](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Cubre la conexión, los prompts, las vistas previas, los cambios con versiones, las comprobaciones y la reversión.
