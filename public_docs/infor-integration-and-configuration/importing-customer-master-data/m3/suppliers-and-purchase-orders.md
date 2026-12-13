# Proveedores y órdenes de compra

## **Punto de conexión**

Deberá crear el punto de conexión DocBits API para poder crear el flujo de datos más adelante.

En InforOS, navegue hasta ION Desk → Conectar → Puntos de conexión

![Navegación de ION Desk con el grupo Connect desplegado y las entradas Data Flows, API Flows, Mappings, Connection Points y File Templates](https://lh7-us.googleusercontent.com/ySRjNzMXFzwSOYKx9hnlKLPHPuXpmfTvRADBfV6cpT8ajiEUbS4oXpd9InhXG09mHLakhqBTJMH4yQJNG5z9RXmbAjh8YbuGhxnXSeooIH\_r3RAGOvJE6Ok67ST\_272zFfhB\_TTFYg3b-NwFq0CAv2o)

Una vez aquí, deberás crear un nuevo punto de conexión.

![Página Connection Points de ION Desk con el grupo Connect abierto en la navegación y la ruta Home y Connection Points](https://lh7-us.googleusercontent.com/ZDv-F3iayFqnsvVLlAE1kr0NNncsvuYtzcE\_WQj-0ONoE7McRl-f6\_DDH9ErQ0KLspZFFJ43t5EfnPBJjVg25YISMEQ--X4MmK6SVWzB60-Fq6mtwdhiOBwSnL-8vASXsto9iab0dnve6eeG8yuqNoI)

**Select API**

Asigne al punto de conexión un nombre y una descripción que describa su naturaleza y su entorno. En la pestaña Conexión, importe la cuenta de servicio que creó para el entorno con el que está trabajando.

![Diálogo API Connection Point DocBits-DEV-Demo-Import con las pestañas Usage, Connection y Documents, el nombre DocBits-DEV-Demo-Import, la entrada de autenticación DocBits-DEV-Demo-Import Service Account y el Logical ID infor.api.docbits-dev-demo-import](https://lh7-us.googleusercontent.com/UCuGTwKARn3auhYdDDUbQ78Ok3qBNE1KpGEMealfPvgRju4VRLn2AfKaL5tLDcAh00poLHNQU-Q6koBhG5RdxK4CJrrL6Qeb4D52qnhw3aG1LZniuzHRXwOyzGcJvRnQtLGbp6PIseXvWxHlk-AMlz0)

A continuación, cambie a la pestaña Documentos. Deberá agregar los siguientes BOD al punto de conexión; no todos son necesarios para los datos maestros del proveedor y de la orden de compra, pero serán útiles cuando sea necesario implementar otras funciones como la contabilidad automática.

![Pestaña Documents del punto de conexión con los BOD Acknowledge.SupplierInvoice, Sync.ChartOfAccounts, Sync.PurchaseOrder, Sync.RemitToPartyMaster y Sync.SupplierPartyMaster y una casilla de verificación en cada fila](https://lh7-us.googleusercontent.com/25Hizkx23i1c8-QHSrE7mPAH7zW6ux9iHTcP8\_l6EJJy548CvuNPF1R86Fuqx5iYZP9HF-Z4G6hntkaUtlOMetHIzAVZyBM6VIQ-vsvy6P5YBuAj4yscdJe8ySOHwIRQwFpShRiFGC83v467LLBaXq8)

Por ahora solo nos centraremos en los BOD necesarios, siendo estos: Sync.RemitToPartyMasterData, Sync.SupplierPartyMaster y Sync.PurchaseOrder.

* Sync.RemitToPartyMasterData and Sync.SupplierPartyMaster

La configuración para estos dos BOD debería ser similar a la siguiente (el nombre de la llamada API cambia para cada uno)

![Configuración del BOD con las pestañas Input Document, ION API, Request Parameters, Request Body y Settings y los campos API Call Name Sync.SupplierPartyMaster, Product DocBits-DEV y la operación POST CustomerApi/DocBits-DEV/prod/import/supplier_bod](https://lh7-us.googleusercontent.com/1SeyL73b7K9vxkTzKk-pumRleoY1sx9MVwgEBMZ-oUf6GXG2C7fKIRMbnhWHHhIQhUDBS3oKQidrQIN08FZ\_7eKEt1Yp0cRqnsDlv1R5ShdZdNKmaXmU\_19DAVtiT3U0m2qm4cBOj9FcnT0eyawfJXk)

* Sync.PurchaseOrder

La configuración para este BOD debería ser similar a la siguiente

![Configuración del BOD con las pestañas Input Document, ION API, Request Parameters, Request Body y Settings y los campos API Call Name Sync.PurchaseOrder, Product DocBits-DEV y la operación POST CustomerApi/DocBits-DEV/prod/import/purchase_order_bod](https://lh7-us.googleusercontent.com/ljXpQxwepI3u6kcITZfACV9yYL1ZZZtBbWimkXW6aWFTI-yd7Gajrxw2pwxdcF1Xv3KoGDalq72yXvaipjQ-OmbcTzJ0PUUKnmE0pBa5pASEPg0amqKSbU82ZDOKr5alWXynAd53IM2i9HgZ1CsYIB4)

Una vez configurados estos BOD, puede guardar el punto de conexión presionando el ícono ubicado justo al botón Atrás.

## **Flujo de datos**

El flujo de datos será similar al siguiente

![Flujo de datos en ION Desk con un nodo M3 a la izquierda, varios nodos DocBits con los nombres DocBits-DEV-P, DocBits-DEV-S y DocBits-DEV-D en el centro, un nodo End y una condición con las ramas Yes y No](https://lh7-us.googleusercontent.com/BtszuCXPwv-WYCGtnd\_beU9t0uNntEu6U2iCSstxu1GAziuCfFafQdy2LKZkYw4kbQVfzI5lBYYajOeNwXkn84xy7AXWlCFX4GLo6dukWtfkFPMsXaPga0EkbnrI0bHSKqezXsvYJKymemZYDySIfA8)

(El motivo de la existencia de múltiples API DocBits se debe a que cada conexión representa un entorno diferente, lo que significa que, dependiendo de la cantidad de entornos que tenga, su flujo de datos podría diferir ligeramente)

A los efectos de esta explicación, utilizaremos el ejemplo de tener cuatro entornos separados.

### **M3**

El inicio del flujo de datos consiste en su aplicación M3

### **Filtro**

La configuración del filtro es la siguiente

![Panel Filter Properties con las pestañas Properties, Attributes y Conditions y los campos Name y Description vacíos](https://lh7-us.googleusercontent.com/-rMMaL3ToAoxqMFXybclIcd61H4S25HI90xnHANGl3J7ldZ374\_T2V0q\_\_QSwuNSuXfu829G7kYRCfVslx-l9b1j5LAVKonCQqO3aK2FuWNwmtyvytAF6PaIv8jiEJhhxSwU47eKEo1ozbzyndSW7BY)

![Panel Filter Properties con la pestaña Attributes abierta y las filas AccountingEntityID_3 para ChartOfAccounts, AccountingEntityID para PurchaseOrder, AccountingEntityID_1 para RemitToPartyMaster y AccountingEntityID_2 para SupplierPartyMaster, todas de tipo STRING con la ruta DataArea/*/AccountingEntityID](https://lh7-us.googleusercontent.com/npa9V37wV661zRD-pccafrGqw4hRb-Tk7iZ84UyyjE0gtfAcI1ma6\_QWS3iEcBW35trveCG3CnXiZAnFIQyYM278XYJqIuzQh3SUmbAxLCmyTCHkiOhpDJwSfFDJtc8PlcbrmrBdZLACsK3B8sCSyDA)

![Panel Filter Properties con la pestaña Conditions abierta, el documento ChartOfAccounts, la condición Not Filtered y la fila DIV780AAA con la expresión AccountingEntityID_3 igual a 780_AAA](https://lh7-us.googleusercontent.com/saiZJD9diyo2JC-XV0vYCboPZJP-87zDH7LIGuBNMNzhL5alDZkShpCARfYd21oroC8eYBfYdckJiONty9IuOc7zHkIIlUWNqoxnPfygEc1R1Tnjt1KPZpSTr7-RLaa5lqS3\_2DPj96aV0vLdZk2tzw)

(La entidad contable ID, por supuesto, es exclusiva de su organización)

### **API de DocBits**

Aquí agregará una aplicación y seleccionará los DocBits API que creó anteriormente

### **Archivos**

La configuración debería verse de la siguiente manera.

![Detalle del flujo de datos con el nodo M3 a la izquierda, el nodo de condición y los nodos DocBits, los marcadores Start y End y el panel Documents con Sync.ChartOfAccounts, Sync.PurchaseOrder, Sync.RemitToPartyMaster y Sync.SupplierPartyMaster](https://lh7-us.googleusercontent.com/GLI8kFjQHePMo4ZBWIR1WPNAhkvmtG0BfYADpdlmNqEFMYJclMInVYmKPdaElPLyPR5qtkWOKTnqDFXMDV2pML3igNOFyFj3R9fj2XHRAs6-Rl3KWz4a8-ednk15wyLDJUziAR6ZT4GjuZO2ANw1ymY)

## **Activación de BOD de M3**

Navegue hasta la aplicación Infor M3

Una vez en el menú principal, escriba Comando + R para abrir el cuadro de búsqueda de comandos. Luego escriba evs006 y busque.

![Diálogo Search and Start en Infor M3 con el campo de búsqueda de un comando](https://lh7-us.googleusercontent.com/Vn2WD1-8RuDURsYmzrTARO4mBafwhBUvDImM3z2Nd\_hDnVRWjbHgOoplV8QhBC9QtslnWqZyJNIhudvGFGaEl5S-qgloKn0rpwQsF0EuVnrzVplg1urqvSQ9fNa5Qetx8TwLuxZzL3N7wHz9kX4xr\_o)

Una vez en esta página, deberá agregar SupplierPartyMaster, RemitToPartyMaster y PurchaseOrder a la lista.

BOD noun: SupplierPartyMaster

Table: CIDMAS

BOD noun: RemitToPartyMaster

Table: CIDMAS

BOD noun: PurchaseOrder

Table: MPHEAD

Para cada caso, deberá presionar el ícono más para agregarlos a la lista.

![Encabezado del panel EVS006 con los menús ACTIONS, OPTIONS, RELATED y TOOLS y las columnas BOD noun, BOD variant y BOD description](https://lh7-us.googleusercontent.com/3y5xAtk4nSc5Eqk-vOJLL59jQHc1w-Fmtn0PIjSiBWTeOo974zg4UjjrK890MjfnsU1a4UtiSqtwcNlHmr6el6GRBd8GrSN\_ZlPk3W\_IQIVcppHOYwnAzHEgRF22JmeRRkJSHotXvd3k\_94\_pYjt6Uw)

Después de haber agregado cada uno de los BOD, haga clic derecho en el sustantivo BOD de BOD y seleccione Relacionado → Ejecutar

![Menú Related en Infor M3 con las entradas Drill down, Select, Run, Change, History, Copy, Delete, Display y sus atajos de teclado](https://lh7-us.googleusercontent.com/HjkKvk7khjPgpjXmfyTyOLE2vNeB2qt2oN9ShOmrQiYhhvokRlBaZ0rlPtbwWUld54EhUJZLK0OVNGH\_eIYzFj22XgFHZccEM9g2nVQ\_5BgouHYoMfzfWYQVwluSdcednqrjilSByCdt44ytHgfCNyo)

Se le dirigirá al siguiente menú, donde deberá cambiar el verbo BOD a Sincronizar y luego presionar NEXT para activar los BOD.

![Panel EVS007 Initial Load Job Open con la tabla CIDMAS, el BOD noun SupplierPartyMaster, el número de trabajo 243249962976569068, el estado 1-Pending y el BOD verb establecido en Sync](https://lh7-us.googleusercontent.com/FoJTP89zGI0FwRTyLjkIKfW75MbCrvcvqD\_ka--G1SFdzIhBAp7dq63\_WKMIEC-ouCHWA7sRd25rWfWclZJmWd7SGIZLwnSQ4id3nq82hOuFV9-mzMHAtGlhfCKtYwcQnrLyMSsrTmKNyME7lpYSeNA)

Una vez que active los BOD, recibirá una notificación que lo confirmará.

Si se hace correctamente, las tablas Proveedor y Orden de compra ahora deberían estar disponibles en Configuración → Búsqueda de datos maestros.

**Guías relacionadas** · [M3](README.md) · [Asignación de campos](../field-mappings.md)
