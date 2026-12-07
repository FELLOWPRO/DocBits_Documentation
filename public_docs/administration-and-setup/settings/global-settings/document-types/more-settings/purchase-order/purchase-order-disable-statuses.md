# Statuts de commande exclus du rapprochement

## **Présentation**

Le réglage **PO désactiver statuts** exclut certains statuts de lignes de bon de commande (BC) du rapprochement. Une ligne dont le statut est désactivé apparaît barrée dans l'écran de rapprochement et ne peut pas être glissée dans une correspondance. Utilisez-le pour éviter que des factures soient rapprochées de lignes que votre processus considère comme closes, par exemple des lignes annulées ou supprimées.

La sélection se fait par type de document. Par défaut, aucun statut n'est sélectionné : toutes les lignes peuvent donc être rapprochées.

Cette exclusion ne constitue pas, à elle seule, une interdiction universelle de traiter une facture, de l'exporter ou de la payer. Ces étapes dépendent d'autres règles et contrôles du flux.

## **Étapes d'activation**

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Trouvez le type de document que vous voulez configurer. L'exemple ci-dessous utilise **Facture**. Ouvrez son engrenage (**Plus de paramètres**).

<figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-fr.png" alt="Exemple de la liste des types de documents et de leurs engrenages de configuration"><figcaption><p>La liste des types de documents et leurs engrenages de configuration.</p></figcaption></figure>

3. Dépliez **Bon de commande** et repérez **PO désactiver statuts**.

<figure><img src="../../../../../../.gitbook/assets/site-complete-invoice-disabled-po-statuses-fr.png" alt="Sélecteur PO désactiver statuts dans Bon de commande"><figcaption><p>Le champ PO désactiver statuts et son bouton Appliquer. Aucun statut n'est sélectionné par défaut.</p></figcaption></figure>

### **Comment reconnaître une commande d'achat désactivée**

Dans l'[écran de rapprochement des commandes d'achat](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md), une ligne dont le statut est désactivé est barrée et ne peut pas être glissée dans une correspondance. Si une ligne ne peut pas être rapprochée, comparez son statut avec la liste des statuts désactivés du type de document.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Ligne de commande d'achat annulée affichée barrée"><figcaption><p>Une ligne de commande d'achat avec le statut Canceled est barrée et ne peut pas être rapprochée. Les identifiants et les nombres sont masqués.</p></figcaption></figure>

### **Comment le configurer**

1. Cliquez sur le champ **PO désactiver statuts** pour ouvrir les statuts disponibles.
2. Cochez les cases des statuts que votre processus exclut du rapprochement. Décochez une case pour retirer ce statut de la sélection.
3. Cliquez sur **Appliquer** pour enregistrer la sélection pour ce type de document. L'ouverture de la liste déroulante seule n'enregistre aucune modification.

**Statuts disponibles**

Ce sont les statuts de la ligne de commande d'achat tels que fournis par votre ERP. En règle générale, on désactive les statuts qui signifient que la commande ne peut plus être facturée, comme Canceled, Deleted ou Closed. Les statuts tels que Open ou Partially Received restent normalement activés, car les factures sont rapprochées de ces lignes. Les valeurs du sélecteur restent en anglais ; conservez les valeurs attendues par votre intégration et votre flux.

* Canceled
* Deleted
* Invoiced
* Open
* Partially Invoiced
* Partially Received
* Received
* Rejected
* Unapproved
* Hold
* Closed

Testez séparément une commande admissible et une commande portant un statut exclu, puis examinez le résultat du rapprochement.
