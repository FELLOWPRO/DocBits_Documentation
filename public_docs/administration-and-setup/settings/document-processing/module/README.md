# Módulo

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-es.png" alt="Módulos de pedidos y finanzas en su estado de configuración existente."><figcaption><p>Módulos de pedidos y finanzas en su estado de configuración existente.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-es.png" alt="Módulos de integración de documentos: scripts, escaneo, extracción de códigos de barras y datos maestros personalizados."><figcaption><p>Módulos de integración de documentos: scripts, escaneo, extracción de códigos de barras y datos maestros personalizados.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="La tarjeta Dashboards de Settings → Document Processing → Module → Dashboards &amp; Analytics: los interruptores Advance Shipment Dashboard, Invoice Dashboard con su Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log y Touchless Intelligence y, debajo del último interruptor, los cuatro campos del informe Touchless."><figcaption><p>La tarjeta Dashboards con los interruptores y los campos del informe Touchless.</p></figcaption></figure>

Los módulos son funciones opcionales que usted activa o desactiva para su organización. Activar un módulo hace que su función esté disponible para los usuarios; algunos módulos necesitan además una configuración adicional o una suscripción adicional, como se indica más abajo.

Ábralos en **Settings → Module** (grupo **Document Processing** de la barra lateral). Los módulos se reparten en tres páginas: **Order & Finance**, **Dashboards & Analytics** y **Document Integration**. Solo los administradores pueden abrir estas páginas. Cuando un módulo tiene su propia guía, se enlaza en las tablas.

{% hint style="info" %}
**Los cambios se guardan al instante.** Cada interruptor y cada lista de estas páginas se guarda en el momento en que lo modifica y aparece una breve confirmación. No hay un botón **Save** de página; las excepciones se indican en las tablas. Los ajustes se aplican a toda la organización, no a un único tipo de documento. Utilice **Search Settings** para encontrar un ajuste: las tarjetas sin coincidencia aparecen atenuadas.
{% endhint %}

Los interruptores que inician una función de pago (**Workflow Builder**, **Document scan**, **DocBits Operator**, **AI Workforce**, **Supplier Portal** y **BOD Connection Stream**) muestran primero un cuadro de confirmación o de plan. El interruptor permanece desactivado hasta que usted confirme. Compruebe el plan y las condiciones de su contrato en el cuadro de diálogo.

## Order & Finance

Esta página controla todo lo relacionado con pedidos de compra, contabilidad y pedidos de clientes. Tiene cuatro tarjetas. **Purchase Order** está abierta al entrar; las demás están plegadas hasta que haga clic en ellas:

| Tarjeta | Para qué sirve |
|------|----------------|
| **Purchase Order** (*PO Matching & Validation*) | Exportación automática tras el PO matching, los paneles de pedidos y de envíos, el panel de envíos en el PO matching |
| **Auto accounting** | Asignación automática de cuentas para facturas |
| **Vertex Tax Integration** | Solo un aviso: Vertex se configura en **Settings → Third-party integrations** |
| **Order Intake** | Pedidos de clientes por correo electrónico o texto pegado. Solo se muestra si su organización dispone de AI Workforce (DocNet). Consulte [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

### Purchase Order

Utilice esta tarjeta para decidir hasta qué punto el PO matching puede actuar por sí solo y qué paneles de pedidos de compra ven sus usuarios. Todos los interruptores están desactivados hasta que usted los active.

| Ajuste | Valor predeterminado | Qué hace | Quién debería cambiarlo |
|---------|---------|--------------|----------------------|
| **Auto Export if PO matched 100%** | Desactivado | Permite que DocBits exporte una factura por sí mismo justo después de **Auto Match** en la pantalla de PO matching. Cuando un usuario abre la pantalla de matching (desde el botón **PO** de la pantalla de validación o desde el panel), DocBits compara la factura con el pedido de compra y, si la coincidencia es completa y no hay nada pendiente, la exporta sin otro clic. No cambia la forma en que se exportan los documentos durante la importación ni en los flujos de DocFlow. Las facturas se exportan entonces sin que una persona revise la coincidencia, así que actívelo solo cuando sus reglas de matching sean fiables. Consulte [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). | Un administrador de finanzas que confía en las reglas de PO matching |
| **PO dashboard** | Desactivado | Añade el panel **Purchase Order** al menú izquierdo. No modifica ningún dato. | Administradores |
| **PO Date Limit** | Vacío | Aparece junto al interruptor **PO dashboard** mientras este está activado. Los proveedores que abren sus pedidos de compra en el portal de proveedores solo ven los pedidos creados después de esta fecha. Haga clic en el calendario, elija la fecha y haga clic en **Save**; haga clic en **Close** para salir sin guardar. Vacío significa que se muestran todos los pedidos de compra. No filtra su propio panel. | Administradores que trabajan con el portal de proveedores |
| **PO Shipment Order** | Desactivado | Muestra el panel **PO Shipment Order** (cantidad enviada, facturada y pendiente por posición) en la pantalla de PO matching. Necesita datos de entrega de su ERP y no tiene efecto en la exportación. Consulte [PO Shipment Order](po-shipment-order-setting.md). | Administradores cuyo ERP entrega datos de entrada de mercancías |
| **Shipment Order Dashboard** | Desactivado | Añade el panel **Shipment Order** al menú izquierdo. Funciona con independencia de **PO Shipment Order**. | Administradores |

Además de **Auto Export if PO matched 100%**, cada tipo de documento tiene su propio permiso **Auto Match and Export permission** (tipo de documento **More settings → Purchase Order**). Compruebe ambos cuando la exportación automática no se comporte como espera.

### Auto accounting

Auto accounting propone asignaciones de cuentas y dimensiones para las facturas. Actívelo solo cuando los datos maestros de su ERP estén disponibles. El icono de información junto al interruptor le recuerda que funciona únicamente para **facturas**.

| Ajuste | Valor predeterminado | Qué hace |
|---------|---------|--------------|
| **Auto accounting** | Desactivado | Pone a disposición la acción **Auto Accounting** en las facturas. |
| **Type** | LN | Su modelo contable, **LN** o **M3**. Determina qué campos aparecen debajo. Si el tipo nunca se guardó, se muestra **LN**; por ello, compruebe el tipo antes de activar Auto accounting, porque un tipo incorrecto estropea la asignación de cuentas. |
| **Accounts** | Vacío | La lista de datos maestros que contiene sus cuentas, por ejemplo *chartofaccounts*. Aparece cuando Auto accounting está activado. |
| **Dimension Range Dropdown** | Vacío | La lista de datos maestros con los rangos de dimensiones. Se muestra para ambos tipos; se puede vaciar con la x. |
| **Dimension List Name** (solo LN) | Vacío | La lista de datos maestros con las dimensiones. |
| **General Dropdown** (solo M3) | Vacío | La lista de datos maestros con las dimensiones generales. Se puede vaciar. |
| **PO Account List Name** (solo M3) | Vacío | La lista de datos maestros con las cuentas utilizadas para contabilizaciones basadas en pedidos de compra. |
| **Clear accounting lines when tax data is edited** | Desactivado | Activado: si una factura ya tiene líneas contables y un usuario cambia **Net Amount**, **Tax Code** o **Tax Country** de una línea de impuestos, DocBits pide confirmación y a continuación elimina las líneas contables, de modo que no se exporten líneas obsoletas. **Cancel** conserva el valor original. Desactivado: tales cambios dejan las líneas sin modificar. Cambiar el **Invoice Sub Type** siempre borra las líneas. Los usuarios pierden el trabajo contable manual cuando confirman. |

Las listas que puede elegir proceden de los datos maestros que importa en **Settings → Lookup Master Data**. Consulte las guías de [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) y [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md), así como la [guía de pruebas](../../../setup/testing/auto-accounting/README.md).

### Vertex Tax Integration

La tarjeta **Vertex Tax Integration** de esta página ya no contiene ningún campo. Muestra la nota *Vertex Tax is now configured under Third-party integrations* y el botón **Open Vertex Tax**, que le lleva a **Settings → Third-party integrations → Vertex Tax** (grupo **System & Administration** de la barra lateral). Los datos de conexión, la tolerancia y el desencadenante se describen en [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md).

### Order Intake

La tarjeta **Order Intake** controla el agente que convierte los pedidos de clientes en pedidos de venta comprobados: activación, sobre qué discrepancias puede preguntar el agente al cliente, qué puede enviar o exportar por sí solo, datos de pedido obligatorios, umbrales de matching, la comprobación de precios y la exportación al ERP. Cada elemento se explica en [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#como-activarla).

## Dashboards

La página **Dashboards & Analytics** tiene cuatro tarjetas en este orden: **Dashboards**, **AI Dashboard**, **Analytics** y **Database Access**. Solo **Dashboards** está abierta al entrar; haga clic en el encabezado de una tarjeta para abrir las demás (las tarjetas se vuelven a cerrar la próxima vez que abra la página). Utilice **Search Settings** para encontrar un ajuste; las tarjetas sin coincidencia aparecen atenuadas. Cada interruptor de esta página se guarda en cuanto hace clic en él; no hay botón Save. Las secciones siguientes siguen el orden de las tarjetas. Un administrador modifica un ajuste y este se aplica a toda la organización.

La tarjeta **Dashboards** activa los paneles y las funciones de búsqueda que los usuarios ven en la aplicación.

| Ajuste | Valor predeterminado | Qué hace | Conviene saber |
|---------|---------|--------------|--------------|
| **Advance Shipment Dashboard** | Desactivado | Muestra el panel Advance Shipment (ASN) y su entrada de menú. | Actívelo cuando reciba avisos de envío anticipados y quiera supervisarlos. El mismo ajuste aparece también en los ajustes de Shipping & Supplier, de modo que cambiarlo en un lugar lo cambia en ambos. |
| **Invoice Dashboard** | Desactivado | Ofrece a sus proveedores y usuarios el panel de facturas. Mientras está activado, aparecen tres elementos más: **Invoice Date Limit**, **Fact Sheet PDF** e **Invoice Document**. | Al desactivarlo se ocultan el panel y los tres elementos. Actívelo solo cuando los datos de facturas deban ser visibles para quienes utilizan el panel. |
| **Invoice Date Limit** | Vacío (se muestra como «-») | Limita el panel a las facturas creadas después de la fecha que elija. | Haga clic en el icono de calendario, elija una fecha y haga clic en **Save** en la ventana emergente. **Close** deja sin cambios el valor guardado. La fecha se muestra en su propio formato de fecha. El icono (i) junto al campo dice: «If date is set, suppliers will be shown invoices created after this date.» Una fecha demasiado tardía oculta facturas a sus proveedores. |
| **Fact Sheet PDF** | Desactivado | Muestra cada factura como una ficha en PDF generada en la vista previa de la factura. | Solo puede estar activado uno de los dos, **Fact Sheet PDF** o **Invoice Document**. Al activar uno se desactiva el otro y se restablece la vista previa guardada de la factura. |
| **Invoice Document** | Desactivado | Muestra el documento original de la factura como vista previa de la factura. | Consulte **Fact Sheet PDF**. Elija esta opción cuando los proveedores deban ver el documento tal como llegó. |
| **Full text search** | Desactivado | Activa la búsqueda en el contenido de sus documentos. | Al activarlo se abre un cuadro de suscripción; el índice de búsqueda se crea después de que confirme. Al desactivarlo se guarda al instante, **se elimina el índice de búsqueda** y se desactivan también las opciones de búsqueda vectorial de los ajustes de Fulltext Search. Volver a activarlo no vuelve a activar las opciones vectoriales y el índice debe reconstruirse. Planifique la desactivación con sus administradores. Consulte [Fulltext Search](fulltext-search.md). |
| **Analytics dashboard** | Desactivado | Activa el área de análisis y el informe Touchless Intelligence. | Necesita el **AI Document Warehouse** de la tarjeta **AI Dashboard**. Mientras este está desactivado, el interruptor aparece en gris y el icono de información naranja dice «Requires AI Document Warehouse subscription». Los usuarios solo pueden abrir los análisis si son administradores o si su rol tiene concedido el permiso Analytics Dashboard. |
| **Change log** | Desactivado | Activa el Change Log, el historial de cambios de sus objetos. | También necesita el **AI Document Warehouse** y aparece en gris de la misma manera. Si el warehouse se desactiva más adelante, **Analytics dashboard** y **Change log** conservan su último valor pero no se pueden cambiar hasta que se vuelva a activar el warehouse. |
| **Touchless Intelligence** | Desactivado | Muestra las páginas de Touchless Intelligence en la aplicación. | Funciona junto con **Analytics dashboard**: el informe solo se abre cuando **Analytics dashboard** está activado y el usuario tiene acceso. A diferencia de los dos interruptores anteriores, este interruptor no aparece en gris mientras el warehouse está desactivado. |

### Ajustes del informe Touchless

El informe Touchless muestra cuántos documentos pasaron sin intervención de procesamiento y cuánto cuesta una intervención. Necesita dos grupos de valores: el objetivo con el que se mide y la vista de costes. Ambos son ajustes de la organización.

Los cuatro campos situados debajo del interruptor **Touchless Intelligence** se muestran mientras **Analytics dashboard** está activado. Bajo los interruptores, una indicación le recuerda que un campo vacío utiliza el valor predeterminado (70 %, 6 min, 40 por hora, EUR). DocBits guarda un campo en cuanto sale de él y no guarda un valor que no pueda utilizar: un mensaje rojo bajo el campo significa que el valor no se guardó. Se acepta tanto la coma como el punto decimal.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="El interruptor Touchless Intelligence de la tarjeta Dashboards con la indicación «Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)» y los campos Touchless target (pure rate) con un signo de porcentaje, Minutes per AP intervention con el sufijo min, Cost per AP hour y Currency (ISO code)."><figcaption><p>Los campos del informe Touchless aparecen debajo del interruptor Touchless Intelligence.</p></figcaption></figure>

| Ajuste | Valor predeterminado | Valores permitidos | Qué controla |
|---------|---------|---------|------------------|
| **Touchless target (pure rate)** | 70 % | Más de 0 y hasta 100 | La proporción de documentos que deben pasar sin intervención de procesamiento. El informe la utiliza como marca de objetivo en el gráfico de la tasa. Fíjela en el objetivo que su organización haya acordado para la automatización. |
| **Minutes per AP intervention** | 6 min | Más de 0 y hasta 480 | El tiempo que necesita un empleado de AP para corregir y liberar un documento. Se utiliza para la vista de costes; use su propio promedio medido. |
| **Cost per AP hour** | 40 | De 0 a 10.000 | El coste de una hora de trabajo de AP, en la moneda indicada a continuación. Se permite el valor 0. |
| **Currency (ISO code)** | EUR | Un código ISO 4217 de tres letras, como `EUR`, `CHF` o `USD` | La moneda de la vista de costes. DocBits guarda el código en mayúsculas y rechaza un valor que no sea un código de moneda. |

Cambiar estos valores modifica la marca de objetivo y las cifras de coste del informe, no el procesamiento de los documentos. La API vuelve a comprobar los valores guardados y utiliza el valor predeterminado cuando no puede trabajar con uno. El informe y su cálculo se describen en la [guía de Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## AI Dashboard

La tarjeta **AI Dashboard** contiene el warehouse de análisis. Está cerrada al entrar.

| Ajuste | Valor predeterminado | Qué hace | Conviene saber |
|---------|---------|--------------|--------------|
| **AI Document Warehouse** | Desactivado | Copia los datos de sus documentos a un warehouse Clickhouse para análisis. | Necesita una suscripción a Clickhouse: un cuadro de diálogo le pide confirmar antes de que el interruptor se active; hasta que confirme, permanece desactivado. Desbloquea **Analytics dashboard** y **Change log** en la tarjeta Dashboards y los dos ajustes siguientes. Al desactivarlo también se desactiva el reporting engine y se borran sus credenciales. |
| **Reporting Engine** (solo se muestra mientras el warehouse está activado; las capturas más antiguas lo llaman **Clickhouse Direct Access**) | Desactivado | Crea credenciales de lectura para que las herramientas de BI puedan leer el warehouse directamente. | Muestra **Username**, **Password**, **Database**, **Host**, **Port** y la lista **Available tables for report**; haga clic en el icono de copiar junto a un valor para copiarlo. La contraseña se muestra en texto claro: no comparta capturas de pantalla de esta tarjeta y entregue los datos solo a las personas autorizadas a leer los datos de análisis de su organización. Al desactivarlo se borran las credenciales. |
| **Supplier Statistics** (solo se muestra mientras el warehouse está activado) | Desactivado | Activa las estadísticas de proveedores. | DocBits activa también la agrupación de pedidos de compra que utilizan las estadísticas. Consulte la guía de usuario de [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Database Access

La tarjeta **Database Access** está cerrada al entrar.

| Ajuste | Valor predeterminado | Qué hace | Conviene saber |
|---------|---------|--------------|--------------|
| **DB Access** | Desactivado | Proporciona a su organización un usuario de base de datos de solo lectura para herramientas SQL y de BI. | Al activarlo se abre un cuadro de suscripción. Tras confirmar, aparecen **Username**, **Password**, **Database**, **Host**, **Port** y la lista **Available tables for report**, cada uno con un icono de copiar. Al desactivarlo se eliminan las credenciales. Consulte [Acceso directo a la base de datos](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (tarjeta AI Dashboard) y **DB Access** son dos accesos distintos: el primero lee el warehouse de análisis, el segundo lee la base de datos de la aplicación. Trate las credenciales de ambos como información sensible.

## Shipping & Supplier

Esta tarjeta está en la página **Document Integration**. Está cerrada de forma predeterminada; ábrala para ver el interruptor.

| Ajuste | Descripción |
|---------|-------------|
| **Supplier Portal** | Activa el portal de proveedores para la colaboración con proveedores. **Efecto:** el interruptor solo pone el portal a disposición de su organización; no invita ni registra a ningún proveedor. **Dependencias:** al activarlo se abre un cuadro de suscripción y el ajuste solo se guarda después de que confirme; al desactivarlo se guarda directamente. **Valor predeterminado:** desactivado. Consulte la [guía del Supplier Portal](../../../setup/supplier-portal/README.md) para la configuración del portal y las invitaciones. |

## Document Type

Esta tarjeta está en la página **Document Integration** y está abierta de forma predeterminada. Los ajustes aparecen en el orden de la tabla. Salvo que una fila indique otra cosa, un interruptor está **desactivado** hasta que un administrador lo activa y se guarda de inmediato.

| Ajuste | Qué hace y cuándo cambiarlo | Dependencias, efecto y riesgo |
|---------|------------------------------------|-------------------------------|
| **Workflow Builder** | El interruptor principal de DocFlow, el motor de flujos de trabajo para enrutamiento, pasos de aprobación, condiciones y acciones posteriores. Actívelo cuando los documentos deban seguir pasos definidos. Un cuadro de diálogo pide el plan (DocFlow Standard, opcionalmente DocFlow Advanced). | Al activarlo se inicia una suscripción; el ajuste solo se activa después de que confirme. **Al desactivarlo se cancela la suscripción y se detienen todos los flujos de trabajo de la organización.** Acuérdelo antes con los responsables de los flujos de trabajo y con el contrato. Consulte [Workflow Builder](workflow-builder.md). |
| **Annotation Mode** | Los usuarios pueden colocar notas en un documento durante la validación y la aprobación. Las anotaciones se incluyen cuando el documento se exporta a Infor IDM. Actívelo si los revisores necesitan comentar directamente en el documento. | Sin dependencias. Riesgo bajo. Consulte [Annotation Mode](annotation-mode.md). |
| **Show report** | Añade **Report** al menú principal para que los usuarios puedan abrir la página de informes. Desactívelo para quitar la entrada del menú. | Sin dependencias. Riesgo bajo. Consulte [Show Report](show-report.md). |
| **Inbound Emails** | Muestra la sección **Inbound Emails** en **Settings → Document Processing → Import** con la dirección de importación, la lista de remitentes permitidos y la respuesta de error. Actívelo antes de reenviar documentos a la dirección de importación. | El interruptor solo muestra la sección; la dirección de importación y los remitentes permitidos se configuran allí. Riesgo medio: abre un buzón por el que entran documentos en su organización, así que mantenga actualizada la lista de remitentes permitidos. Consulte [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Muestra la pestaña **AI Models** en **Settings → Document Processing → Classify & Extract**, donde se gestionan los modelos personalizados. Actívelo solo si su organización entrena o mantiene modelos propios. | Sin dependencias. Al desactivarlo se oculta la pestaña. Consulte [Models & Labels](models-and-labels.md). |
| **Document script** | Permite scripts de documento personalizados. Cuando está activado, la lista de tipos de documento ofrece un enlace **Scripts** para cada tipo de documento, y las pantallas de validación y aprobación muestran un botón de registro de scripts con el número de errores de script. Actívelo solo si su organización utiliza scripts de documento. | Solo para administradores que conocen el efecto de un script. Al desactivarlo se eliminan estos puntos de acceso. |
| **Document scan** | Añade el botón **Scan Document** al panel para que los usuarios puedan crear documentos con un escáner local. | Al activarlo se abre un cuadro de suscripción; el ajuste se guarda después de que confirme. El software del escáner debe estar instalado en el PC del usuario. Consulte [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code extraction** | Lee códigos de barras y códigos QR mientras se procesa un documento. Tras activarlo aparece el campo **Select**; elija los tipos de código que DocBits debe leer (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 y SQ-CODE). | Elija solo los tipos de código que sus documentos contienen realmente. Los valores extraídos son la base de [Barcode Assignment](barcode-assignment.md). Consulte [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Le permite conectar su propia API como fuente de datos maestros: desbloquea el cuadro de diálogo de datos maestros personalizados en Lookup Master Data (**ERP API Data**). Actívelo cuando sus datos maestros no los entregue una de las conexiones estándar. | Necesita un endpoint de API de su propio sistema. Consulte [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Tasks & Notifications** | Activa la gestión de tareas: los usuarios se asignan documentos entre sí y reciben notificaciones. Mientras el interruptor está activado aparecen cuatro filas más debajo: **Dashboard Tasks Count**, **Allow "All" filter for non-admins**, **Non-admin task deletion** y **Non-admin task completion**. | Al desactivarlo también se desactiva **Dashboard Tasks Count**. Las opciones de eliminación y finalización determinan lo que pueden hacer con las tareas los usuarios que no son administradores; los administradores nunca están restringidos. **Non-admin task completion** también afecta al flujo de aprobación: con una restricción, las tareas abiertas se rechazan automáticamente cuando un documento en aprobación se devuelve a validación. Todas las opciones y sus valores predeterminados se explican en [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Activa DocBits Operator, la automatización del navegador que realiza tareas a partir de instrucciones. Después aparece en la navegación principal. | Al activarlo se abre un cuadro de suscripción; el ajuste se guarda después de que confirme. Consulte [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **AI Workforce** | Activa la aplicación AI Workforce (antes denominada DocNet): un equipo de IA que se ocupa de los casos que sus reglas no cubren. | Al activarlo se abre un cuadro de suscripción; el ajuste se guarda después de que confirme. Mientras está desactivado, las páginas de AI Workforce no se pueden abrir. Consulte [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Activa Company Brain: chat con sus propios documentos, con bases de conocimiento, agentes y automatizaciones. Tras activarlo, Company Brain aparece en el menú izquierdo y el bloque **Functions** aparece debajo del interruptor. | Se guarda directamente, sin cuadro de diálogo. Solo los administradores ven el bloque **Functions**. Company Brain procesa sus documentos con IA, así que involucre a su responsable de protección de datos antes de activarlo. Consulte [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) y las funciones que figuran más abajo. |
| **IDM ACL Updater** | Asigna el estado ACL de los documentos que se exportan a Infor IDM. Tras activarlo puede cargar un **ION-Mapping File** y mantener la tabla con las columnas Infor-Doctype, Old-ACL, New-ACL y Actions. **Add** abre el cuadro de diálogo **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Solo para la exportación a Infor IDM. Riesgo alto: una asignación incorrecta otorga a los documentos exportados derechos de acceso erróneos, así que pida al administrador de Infor que la compruebe. Consulte [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Añade un botón de código de barras a la barra de herramientas de validación para que los validadores puedan asignar un valor de código de barras a un campo. | Funciona mejor junto con **Bar-Code/QR Code extraction**. Riesgo bajo. Consulte [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | En las facturas cuyo tipo de factura es **credit note**, los importes se convierten en negativos; si el tipo se vuelve a cambiar a **invoice**, vuelven a ser positivos. Desactívelo solo si su sistema posterior gestiona el signo por sí mismo. | Depende de que el tipo de factura sea correcto. Riesgo medio: modifica los importes que se contabilizan. Si el ajuste nunca se guardó, el procesamiento lo trata como activado aunque el interruptor pueda aparecer desactivado. Consulte [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Skip Hybrid PDF XML Extraction** | Procesa los PDF ZUGFeRD/Factur-X mediante OCR e ignora la factura XML incrustada. El PDF original con su XML permanece almacenado. Está pensado para organizaciones sin obligación de facturación electrónica, por ejemplo organizaciones de EE. UU. | Déjelo **desactivado** en la UE y en Alemania, donde la factura electrónica estructurada es la factura jurídicamente relevante. Consulte [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |

### Funciones de Company Brain

Debajo de **Company Brain**, el bloque **Functions** (visible para los administradores mientras Company Brain está activado) le permite elegir qué funciones de Company Brain utiliza su organización. Un cambio se aplica después de volver a abrir Company Brain; un mensaje bajo la lista se lo recuerda. Una fila que dice **Not available in this version.** no se puede activar. Una fila que dice **Switch on "..." first.** necesita antes otra función (**Skills** necesita **Code sandbox**). Si la lista no se puede cargar, el bloque muestra un error con un botón **Try again**.

| Función | Qué hace |
|----------|--------------|
| **Web search** | Las respuestas pueden utilizar una búsqueda web cuando la pregunta requiere información actual. |
| **Import from web addresses** | Añada páginas web a una base de conocimiento mediante su dirección. |
| **Data sources** | Conecte fuentes externas y mantenga sincronizadas las bases de conocimiento. |
| **Code sandbox** | Los agentes pueden ejecutar código en un entorno aislado. |
| **Skills** | Los agentes pueden utilizar habilidades reutilizables. Necesita el code sandbox. |
| **Local browser** | Los agentes pueden abrir y leer páginas en un navegador. |
| **Memory** | El asistente recuerda datos de chats anteriores. Compruebe sus normas de protección de datos antes de activarlo. |
| **Speech input** | Haga preguntas por voz. |
| **Own models** | Utilice modelos de lenguaje que su organización conecte por su cuenta. Compruebe a dónde van los datos antes de activarlo. |
| **Channels** | Utilice el asistente desde canales de chat conectados. |
| **MCP services** | Conecte servicios de herramientas externos para los agentes. Compruebe sus normas de seguridad antes de activarlo. |
| **Images and multimodal** | Comprenda imágenes en documentos y chats. |

## BOD Connection Stream

Esta tarjeta está en la página **Document Integration** y está cerrada de forma predeterminada. El icono de información junto al interruptor dice **Cloud only feature**: el stream es el destino del flujo de datos para los clientes cloud de Infor.

| Ajuste | Descripción |
|---------|-------------|
| **BOD Connection Stream** | Activa la integración BOD (Business Object Document). **Efecto:** al activarlo se abre un cuadro de confirmación; tras confirmar, la conexión se crea como suscripción y DocBits genera el **Stream Name**. Al desactivarlo se cancela la suscripción del stream. **Valor predeterminado:** desactivado. |
| **Stream Name** | Aparece mientras el interruptor está activado. El campo es de solo lectura; utilice el icono de copiar para copiar el nombre e introdúzcalo en Infor OS en **ION → Data Flows**. Consulte [Stream for Cloud Customers](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |

## Analytics

La tarjeta **Analytics** tiene un único interruptor, **Use PostgreSQL for Quality Analytics**. Elige de dónde leen sus datos los análisis de calidad. El cambio se guarda al instante y no aparece ningún mensaje de confirmación. Los textos de esta tarjeta se muestran en inglés en todos los idiomas de la interfaz.

| | Prometheus (interruptor desactivado) | PostgreSQL (interruptor activado) |
|---|---|---|
| Persistencia de los datos | Se restablece con cada despliegue | Se conservan durante 90 días |
| Análisis de tendencias | No | Sí |
| Lista de campos con peor rendimiento | No | Sí |
| Indicador de actualidad de los datos | No | Sí |
| Actualizaciones en tiempo real | Inmediatas | Se actualizan cada 15 minutos |

El valor predeterminado es desactivado. Actívelo si desea tendencias y la lista de los campos con peor rendimiento. Déjelo desactivado si solo necesita la vista en directo.

## Tutorial en vídeo: Configuración y Módulos

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/es.mp4" %}
Descripción general de la configuración y Módulos en DocBits
{% endembed %}

El vídeo muestra los cinco grupos de la Descripción general de la configuración, la búsqueda y los accesos rápidos, y lo que controlan las tres páginas de Módulos.
