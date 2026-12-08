---
description: Consultez, recherchez, importez et gérez les données de référence que DocBits utilise pour valider les documents, et définissez la durée de conservation des bons de commande clôturés.
---

# Recherche de données de référence

La **Recherche de données de référence** (entrée de la barre latérale : **Consultation des données de base**) est l'endroit où vous consultez et gérez les données de référence auxquelles DocBits compare les valeurs extraites des documents : fournisseurs, bons de commande, réceptions de marchandises et vos propres listes. Des données de référence exactes garantissent la fiabilité du PO matching, de la validation des fournisseurs et de la saisie automatique des champs. Ouvrez-la depuis **Paramètres → Traitement des documents → Consultation des données de base** (groupe **Traitement des documents** de la barre latérale). La page est réservée aux administrateurs.

<figure><img src="../../../.gitbook/assets/master-data-overview-20261207-fr.png" alt="Page Consultation des données de base avec les groupes BOD Données d'entrée, Données de l'API ERP, Importé et DocBits Master Data à gauche et le tableau Fournisseur avec recherche, Actions et pagination à droite"><figcaption><p>La page <strong>Consultation des données de base</strong> : les quatre groupes de données à gauche (<strong>BOD Données d'entrée</strong> développé) et le tableau sélectionné à droite. Les valeurs du tableau sont masquées.</p></figcaption></figure>

Pages associées dans le même menu : [Listes de valeurs](list-of-values.md) et [Gestion des règles](rule-manager/README.md).

## Sources de données

Le panneau de gauche regroupe vos données de référence en quatre catégories. Chaque groupe contient un tableau par type de données de référence.

| Source | Contenu | Ce que vous pouvez faire |
|--------|---------|--------------------------|
| **BOD Données d'entrée** | Données reçues de votre ERP sous forme de messages BOD : Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery et Receive Delivery Lines. | Consulter et rechercher. Le contenu est alimenté par l'importation BOD, voir [Importer des données de référence](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **Données de l'API ERP** | Données issues de vos propres points de terminaison d'API ([Données de base personnalisées](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | L'icône en forme d'engrenage n'apparaît que lorsque le module **Custom Master Data** est actif (**Paramètres → Traitement des documents → Module → Document Integration**). Elle ouvre la boîte de dialogue **Données de base personnalisées** avec **Créer un modèle** et **Créer un point de terminaison**. |
| **Importé** | Tableaux que vous téléversez vous-même sous forme de fichiers CSV. | Cliquez sur **+** pour ouvrir la boîte de dialogue **Télécharger le CSV** (voir ci-dessous). |
| **DocBits Master Data** | Données de référence gérées au sein de DocBits, par exemple Supplier_item_number_mapping_2 et Customer_item_alias. | Consulter et rechercher. |

## Tableau de données

La sélection d'un tableau l'ouvre à droite. Les onglets peuvent être fermés et réorganisés par glisser-déposer.

* **Rechercher par colonne** et **Recherche Chaîne** : choisissez une colonne (la liste contient toutes les colonnes du tableau) et saisissez le texte recherché. Cela vous permet de trouver les noms exacts des colonnes d'un tableau.
* **En-têtes de colonnes** : triez avec les flèches ; le menu de la colonne propose d'autres options.
* **Pagination** : commandes pour la première page, la page précédente, la page suivante et la dernière page.
* **Actions** : menu comportant quatre entrées :
  * **Télécharger en CSV** : exporte le tableau.
  * **Mettre à jour l'alias** : choisissez un tableau (**Select Table**) et saisissez un **Alias**, un nom d'affichage, afin que les utilisateurs reconnaissent le tableau.
  * **Masquer les colonnes vides** : masque les colonnes sans valeur, ce qui facilite la lecture des tableaux larges.
  * **Mettre à jour l'étiquette de colonne personnalisée** : donne aux colonnes génériques (par exemple Custom Field 1 / `custom_field_1`) un intitulé parlant. Cela ne modifie que le libellé affiché, pas les données.

<figure><img src="../../../.gitbook/assets/master-data-actions-menu-20261207-fr.png" alt="Menu Actions d'un tableau de données de base avec Télécharger en CSV, Mettre à jour l'alias, Masquer les colonnes vides et Mettre à jour l'étiquette de colonne personnalisée"><figcaption><p>Le menu <strong>Actions</strong> d'un tableau.</p></figcaption></figure>

## Téléverser un fichier CSV

Utilisez **+** à côté de **Importé** pour charger votre propre tableau.

<figure><img src="../../../.gitbook/assets/master-data-upload-csv-20261207-fr.png" alt="Boîte de dialogue Télécharger le CSV avec Type de données, Fichier, Délimiteur, Sur les conflits, Remplacer tout et Générer l'ID automatiquement"><figcaption><p>La boîte de dialogue <strong>Télécharger le CSV</strong> avec ses valeurs par défaut : délimiteur <code>;</code> et <strong>Sur les conflits</strong> REPLACE.</p></figcaption></figure>

| Champ | Signification | Par défaut |
|-------|---------------|------------|
| **Type de données** | Le tableau dans lequel les données sont chargées. | – |
| **Fichier** | Le fichier CSV à téléverser. | – |
| **Délimiteur** | Caractère qui sépare les colonnes dans le fichier (`;` ou `,`). Choisissez celui que votre fichier utilise, sinon les colonnes ne sont pas séparées correctement. | `;` |
| **Sur les conflits** | Ce qui se passe lorsqu'une ligne avec le même ID existe déjà. **REPLACE** écrase la ligne existante ; **IGNORE** conserve la ligne existante et n'ajoute que les nouvelles. | REPLACE |
| **Remplacer tout** | Supprime les données existantes du tableau avant le téléversement, de sorte que le tableau contienne ensuite exactement le contenu du fichier. À utiliser uniquement pour des actualisations complètes ; les anciennes données ne peuvent pas être restaurées. | Désactivé |
| **Générer l'ID automatiquement** | Laisse DocBits créer les ID de ligne au lieu de les lire dans le fichier. | Désactivé |

## Paramètres

Cliquez sur **Paramètres** (icône en forme d'engrenage) en bas à gauche du panneau des sources de données. Il n'y a pas de bouton d'enregistrement : chaque modification est enregistrée immédiatement.

<figure><img src="../../../.gitbook/assets/master-data-settings-20261207-fr.png" alt="Onglet Paramètres avec l'interrupteur BOD du fournisseur et l'Assistant de suppression des bons de commande avec la liste Supprimer le bon de commande après ouverte"><figcaption><p>L'onglet <strong>Paramètres</strong> avec la liste <strong>Supprimer le bon de commande après</strong> ouverte. Aucune valeur n'a été sélectionnée.</p></figcaption></figure>

### BOD fournisseur

**Autoriser la synchronisation de plusieurs comptes fournisseurs** : détermine ce qui se passe lorsqu'un BOD fournisseur contient plusieurs éléments `<FinancialParty>` (généralement parce que le fournisseur possède plusieurs IBAN ou comptes bancaires).

* **Activé** : toutes les entrées `<FinancialParty>` sont enregistrées, ce qui permet de stocker plusieurs attributs financiers pour le fournisseur.
* **Désactivé** (par défaut) : seul le dernier élément `<FinancialParty>` est enregistré ; les précédents (par exemple des IBAN supplémentaires) sont ignorés.

Le paramètre s'applique aux BOD importés après la modification. Ne l'activez que si vous validez par rapport à plusieurs comptes bancaires par fournisseur.

### Assistant de suppression des commandes fournisseur

**Supprimer le bon de commande après** : maintient la taille de vos données de bons de commande en supprimant automatiquement les anciens bons de commande clôturés.

* **Options** : 3 mois, 6 mois, 1, 2, 3, 4 ou 5 ans (affichés sous la forme 90D et 180D pour les deux premières dans certaines versions).
* **Par défaut** : 6 mois. Cela s'applique aussi aux organisations qui n'ont jamais modifié le paramètre.
* **Ce qui est supprimé** : les bons de commande (et leurs lignes) ayant le statut *clôturé*, une fois que la dernière modification de la commande est plus ancienne que la période sélectionnée. Les commandes ouvertes ne sont jamais supprimées.
* **Quand** : le contrôle s'exécute automatiquement toutes les 12 heures.
* **Effet** : la suppression est définitive ; les commandes supprimées ne peuvent pas être restaurées et ne sont plus disponibles pour le PO matching.

{% hint style="warning" %}
Choisissez une période plus longue que celle pendant laquelle des factures pour une commande peuvent encore arriver. Si une facture arrive après la suppression de sa commande clôturée, DocBits ne peut pas la rapprocher de la commande.
{% endhint %}

## Tutoriels vidéo

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/fr.mp4" %}
Sources de données de base, listes de valeurs et paramètres des données de base dans DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Tutoriel vidéo Recherche de données de référence
{% endembed %}
