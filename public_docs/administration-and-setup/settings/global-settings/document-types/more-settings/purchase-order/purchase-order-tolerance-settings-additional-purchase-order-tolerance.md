# Paramètres de tolérance de commande d'achat / Tolérance de commande d'achat supplémentaire

Les tolérances déterminent de combien une facture peut s'écarter de la commande d'achat avant que DocBits signale un désaccord. De petits écarts, par exemple une différence d'arrondi sur le prix unitaire ou des frais de transport légèrement plus élevés, peuvent ainsi être acceptés sans travail manuel. Cette page couvre les tolérances définies dans les paramètres du type de document : **Réglage de la tolérance PO** (quantité et prix unitaire) et **Réglage de la tolérance additionnelle de la commande** (fret, frais et taxe).

## Quand ces tolérances s'appliquent

Ces valeurs sont utilisées lorsque l'interrupteur **Réglage de la tolérance PO** est activé. Dans ce cas, les tolérances de prix unitaire et de quantité proviennent des paramètres du type de document de cette page et non du jeu de règles. Sinon, la tolérance des règles de rapprochement s'applique. Voir [Règles de Correspondance des Bons de Commande](purchase-order-matching-rules.md), qui affiche aussi une note sur le diagramme des règles lorsque les paramètres du type de document sont utilisés.

### **Paramètre pour configurer les tolérances de commande d'achat**

Allez à **Paramètres → Traitement des documents → Types de documents**, sélectionnez l'icône d'engrenage (**Plus de paramètres**) sur la carte du type de document, ouvrez la section **Bon de commande** et repérez **Réglage de la tolérance PO**.

#### **Comment ça fonctionne**

Lorsqu'il est activé, ce paramètre vous permet de définir des tolérances pour la **Quantité** et/ou le **Prix unitaire**. Ces tolérances peuvent être définies soit en pourcentage, soit en valeur fixe. Cela signifie qu'une facture peut s'écarter de la commande d'achat (CA) dans la plage de tolérance spécifiée sans être signalée comme un désaccord, offrant ainsi de la flexibilité tout en garantissant un traitement fluide.

{% hint style="info" %}
Les tolérances fonctionnent dans les deux sens : la valeur de la facture peut être supérieure ou inférieure à la valeur de la CA dans la plage autorisée.
{% endhint %}

#### **Configuration**

* **Activer le paramètre :**
  * Activez le paramètre de tolérance de CA à l'aide du bouton bascule.
* **Configurer les tolérances :**
  * Deux champs apparaîtront :
    * Un champ pour le **Montant de tolérance de quantité**.
    * Un champ pour le **Montant de tolérance de prix unitaire**.
  * Derrière chaque champ, il y a un menu déroulant où vous pouvez sélectionner le type de tolérance :
    * **Pourcentage :** un pourcentage de la valeur de la commande d'achat. La page accepte un pourcentage de 1 à 100 et affiche une erreur en dehors de cette plage.
    * **Valeur :** un montant fixe dont la valeur peut différer. Pour la quantité, il s'agit d'un nombre d'unités ; pour le prix unitaire, d'un montant dans la devise de la commande d'achat.

<figure><img src="../../../../../../.gitbook/assets/docbits_po_tolerance_value_fixed_fr.jpg" alt="Le bloc Réglage de la tolérance PO avec la tolérance de quantité et de prix unitaire"><figcaption><p>Tolérance de quantité et de prix unitaire, chacune avec un montant et un type (Pourcentage ou Valeur).</p></figcaption></figure>

**Scénario d'exemple :**

* Supposons que la **Tolérance de prix unitaire** soit fixée à **5 %**.
* La commande d'achat comprend deux lignes :
  * **Ligne 1 :** Prix unitaire = **5,00**
  * **Ligne 2 :** Prix unitaire = **2,00**
* Sur la facture :
  * **Ligne 1 :** Le prix unitaire est ajusté à **4,80** (**dans** la tolérance de 5 %).
  * **Ligne 2 :** Le prix unitaire est ajusté à **2,20** (**hors** de la tolérance de 5 %).
* **Résultat :**
  * La ligne 1 **n'est pas signalée** comme un désaccord car 4,80 est dans les 5 % de 5,00.
  * La ligne 2 **est signalée** comme un désaccord car 2,20 dépasse la déviation autorisée de 5 % par rapport à 2,00. L'utilisateur doit maintenant prendre des mesures pour résoudre le désaccord avant que la facture puisse être traitée davantage.

<div align="center"><figure><img src="../../../../../../.gitbook/assets/docbits_po_tolerance_mismatch_example_fr.jpg" alt="Tableau des lignes comparant les quantités et prix unitaires de la commande et de la facture, avec la deuxième ligne (2,00 contre 2,20) mise en évidence"><figcaption><p>La deuxième ligne est mise en évidence, car 2,20 dépasse la tolérance.</p></figcaption></figure></div>

### Paramètre pour configurer les paramètres de tolérance de commande d'achat supplémentaires

Allez à **Paramètres → Traitement des documents → Types de documents**, sélectionnez l'icône d'engrenage (**Plus de paramètres**) sur la carte du type de document, ouvrez la section **Bon de commande** et repérez **Réglage de la tolérance additionnelle de la commande**.

#### **Comment ça fonctionne**

Lorsqu'il est activé, ce paramètre vous permet de définir des tolérances pour le **Fret**, les **Frais**, et/ou la **Taxe**. Ces tolérances peuvent être définies soit en pourcentage, soit en valeur fixe, permettant aux factures de varier légèrement par rapport aux valeurs de la CA sans être signalées comme des désaccords. Avec une tolérance de fret de 5 %, par exemple, des frais de transport de 10,40 sur la facture sont acceptés par rapport à 10,00 sur la commande d'achat, alors que 10,60 est signalé.

{% hint style="info" %}
Tout comme les paramètres de tolérance standard, ces tolérances s'appliquent dans les deux sens.
{% endhint %}

#### **Configuration**

* **Activer le paramètre :**
  * Activez le paramètre de tolérance de CA supplémentaire à l'aide du bouton bascule.
* **Configurer les tolérances :**
  * Trois champs deviendront visibles :
    * Un champ pour chaque montant de tolérance pour le **Fret**, les **Frais**, et la **Taxe**.
  * Chaque champ a un menu déroulant associé où vous pouvez choisir le type de tolérance :
    * **Pourcentage :** La tolérance est définie comme un pourcentage.
    * **Valeur :** La tolérance est définie comme un montant fixe.

<figure><img src="../../../../../../.gitbook/assets/docbits_purchase_order_table.png" alt="Réglage de la tolérance additionnelle de la commande activé, avec les tolérances de fret, de frais et de taxe réglées chacune à 5 pour cent"><figcaption><p>Tolérance de fret, de frais et de taxe, chacune réglée à 5 pour cent.</p></figcaption></figure>
