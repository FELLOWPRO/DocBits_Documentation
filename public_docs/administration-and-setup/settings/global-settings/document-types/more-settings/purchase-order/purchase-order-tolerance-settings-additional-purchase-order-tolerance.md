# Paramètres de tolérance de commande d'achat / Tolérance de commande d'achat supplémentaire

Les tolérances déterminent de combien une facture peut s'écarter de la commande d'achat avant que DocBits signale un désaccord. De petits écarts, par exemple une différence d'arrondi sur le prix unitaire ou des frais de transport légèrement plus élevés, peuvent ainsi être acceptés sans travail manuel. Cette page couvre les tolérances que vous définissez dans les paramètres du type de document : **Paramètre de tolérance PO** (quantité et prix unitaire) et **Additional PO Tolerance Setting** (fret, frais et taxe).

## Quand ces tolérances s'appliquent

Ces valeurs sont utilisées lorsque l'interrupteur **Paramètre de tolérance PO** est activé. Dans ce cas, les tolérances de prix unitaire et de quantité proviennent des paramètres du type de document de cette page et non du jeu de règles. Sinon, la tolérance des règles de rapprochement s'applique. Voir [Règles de Correspondance des Bons de Commande](purchase-order-matching-rules.md), qui affiche également une note sur le diagramme des règles lorsque les paramètres du type de document sont utilisés.

## **Paramètre pour configurer les tolérances de commande d'achat**

Allez dans **Paramètres → Traitement des documents → Types de documents**, sélectionnez l'icône d'engrenage (**Plus de paramètres**) sur la carte du type de document, ouvrez la section **Purchase Order** et trouvez **Paramètre de tolérance PO**.

### **Comment ça fonctionne**

Lorsqu'il est activé, ce paramètre vous permet de définir des tolérances pour la **Quantity** et/ou le **Unit Price**. Ces tolérances peuvent être définies soit en pourcentage, soit en valeur fixe. Cela signifie qu'une facture peut s'écarter de la commande d'achat (PO) dans la plage de tolérance spécifiée sans être signalée comme un désaccord, ce qui offre de la flexibilité tout en garantissant un traitement fluide.

{% hint style="info" %}
Les tolérances fonctionnent dans les deux sens : la valeur de la facture peut être supérieure ou inférieure à la valeur de la commande d'achat dans la plage autorisée.
{% endhint %}

### **Configuration**

1. **Activer le paramètre :**
   * Activez le PO Tolerance Setting à l'aide du bouton bascule.
2. **Configurer les tolérances :**
   * Deux champs apparaîtront :
     * Un champ pour le **Quantity Tolerance Amount**.
     * Un champ pour l'**Unit Price Tolerance Amount**.
   * Derrière chaque champ, il y a un menu déroulant où vous pouvez sélectionner le type de tolérance :
     * **Percent:** un pourcentage de la valeur de la commande d'achat. La page accepte un pourcentage de 1 à 100 et affiche une erreur en dehors de cette plage.
     * **Value:** un montant fixe dont la valeur peut différer. Pour la quantité, il s'agit d'un nombre d'unités ; pour le prix unitaire, d'un montant dans la devise de la commande d'achat.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-fr.png" alt="Tolérances de commande avec une quantité de 0,5 et un prix unitaire à 1 %"><figcaption><p>La quantité peut varier de 0,5 unité. Pour le prix unitaire, l’écart autorisé est de 1 %.</p></figcaption></figure>

### **Scénario d'exemple :**

* Supposons que l'**Unit Price Tolerance** soit fixée à **5%**.
* La commande d'achat comprend deux lignes :
  * **Line 1 :** Unit Price = **5.00**
  * **Line 2 :** Unit Price = **2.00**
* Sur la facture :
  * **Line 1 :** Le prix unitaire est ajusté à **4.80** (**dans** la tolérance de 5%).
  * **Line 2 :** Le prix unitaire est ajusté à **2.20** (**hors de** la tolérance de 5%).
* **Résultat :**
  * La ligne 1 **n'est pas signalée** comme un désaccord, car 4.80 se situe dans la plage de 5% de 5.00.
  * La ligne 2 **est signalée** comme un désaccord, car 2.20 dépasse la déviation autorisée de 5% par rapport à 2.00. L'utilisateur doit maintenant prendre des mesures pour résoudre le désaccord avant que la facture puisse être traitée davantage.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>La deuxième ligne est mise en évidence, car 2.20 dépasse la tolérance.</p></figcaption></figure>

## Paramètre pour configurer les paramètres de tolérance de commande d'achat supplémentaires

Allez dans **Paramètres → Traitement des documents → Types de documents**, sélectionnez l'icône d'engrenage (**Plus de paramètres**) sur la carte du type de document, ouvrez la section **Purchase Order** et trouvez **Additional PO Tolerance Setting**.

### **Comment ça fonctionne**

Lorsqu'il est activé, ce paramètre vous permet de définir des tolérances pour le **Freight**, les **Charges** et/ou la **Tax**. Ces tolérances peuvent être définies soit en pourcentage, soit en valeur fixe, ce qui permet aux factures de varier légèrement par rapport aux valeurs de la commande d'achat sans être signalées comme des désaccords. Avec une tolérance de fret de 5 %, par exemple, des frais de transport de 10.40 sur la facture sont acceptés par rapport à 10.00 sur la commande d'achat, alors que 10.60 est signalé.

{% hint style="info" %}
Tout comme les paramètres de tolérance standard, ces tolérances s'appliquent dans les deux sens.
{% endhint %}

### **Configuration**

1. **Activer le paramètre :**
   * Activez le Additional PO Tolerance Setting à l'aide du bouton bascule.
2. **Configurer les tolérances :**
   * Trois champs deviendront visibles :
     * Un champ pour chacun des montants de tolérance pour le **Freight**, les **Charges** et la **Tax**.
   * Chaque champ dispose d'un menu déroulant associé où vous pouvez choisir le type de tolérance :
     * **Percent:** La tolérance est définie comme un pourcentage.
     * **Value:** La tolérance est définie comme un montant fixe.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Tolérance de fret, de frais et de taxe, chacune réglée à 5 pour cent.</p></figcaption></figure>
