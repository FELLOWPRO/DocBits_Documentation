# Documenttype Bewerking één van

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_type_is_isnot_list_v2-nl-nl.png" alt="Documenttype Bewerking één van, Versie 2" width="634"><figcaption><p>Versie 2</p></figcaption></figure>

## **Doel:**

Deze kaart is ontworpen om acties op documenten te beheren afhankelijk van hun type, waarbij eenvoudige voorwaardelijke logica (is/is not) wordt gebruikt om specifieke workflows te triggeren of te voorkomen. Dit maakt nauwkeurige controle mogelijk over hoe verschillende soorten documenten binnen het ERP-systeem worden verwerkt.

## **Onderdelen van de kaart:**

1. **Exploitant**
   * **Beschrijving**: Bepaalt de voorwaardelijke logica die op de documenttypen wordt toegepast.
   * **Opties**:
     * **is**: De bewerking wordt getriggerd als het type van het document overeenkomt met een van de opgegeven typen in de lijst.
     * **niet**: De bewerking wordt getriggerd als het type van het document met geen van de vermelde typen overeenkomt.
2. **Lijst met documenttypen**
   * **Beschrijving**: Geeft een lijst op van documenttypen waarop de voorwaarde van toepassing is.
   * **Details**: Dit omvat een verscheidenheid aan documenttypen, zoals "Invoice", "Purchase Order", enz., op basis waarvan de voorwaarde (is/is not) wordt geëvalueerd.

## Functionaliteit:

* **Voorwaarde-evaluatie:** Het systeem controleert of het documenttype overeenkomt met de operatorvoorwaarde (is of is not) ten opzichte van de opgegeven lijst van documenttypen.
* **Actie-uitvoering:**
  * **True-voorwaarde:**\
    Als het documenttype aan de opgegeven voorwaarde voldoet (ofwel is, ofwel is not in de lijst), gaat de workflow verder. Dit kan processen triggeren zoals documentgoedkeuringen, specifieke validaties of routeringsacties.
  * **False-voorwaarde:**\
    Als het documenttype niet aan de voorwaarde voldoet, worden alternatieve acties uitgevoerd, zoals het afkeuren van het document of het stoppen van de workflow.

## Opzet en configuratie:

* Gebruikers configureren de kaart door het documenttypeveld te selecteren en de operator (is of is not) te definiëren. Vervolgens geven ze de lijst van documenttypen op waarmee wordt vergeleken. De opzet is eenvoudig en bestaat uit dropdownmenu's voor de veld- en operatorselectie en een veld voor het invoeren van de lijst van documenttypen.

## Conclusie:

De workflow-kaart **Documenttype Bewerking één van** leidt een document door of blokkeert het op basis van het documenttype. Voeg één kaart toe voor elke lijst met documenttypen die hetzelfde pad moet volgen.

<!-- workflow-card-practical-example-20261021 -->

## Praktisch voorbeeld

**Wanneer gebruiken:** Gebruik dezelfde validatie voor verschillende documenttypen.

**Configuratie:** Selecteer de is-one-of-operator en de typen `Invoice` en `Credit Note`.

**Verwacht resultaat en tegenvoorbeeld:** Een `Invoice` is geslaagd; een `Order` niet.

Dit is een illustratieve configuratie en een verwacht resultaat. Gebruik velden, gebruikers en groepen die in uw testorganisatie zijn geconfigureerd; het is geen bewering dat dit voorbeeld is uitgevoerd.

**Gerelateerde handleidingen** · [Workflowkaarten begrijpen en configureren](../../../workflow-learning-path/card-reference-standard.md) · [Workflowlogboeken](../../../workflow-logs.md)
