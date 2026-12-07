# Recherche de données de référence

La **Recherche de données de référence** (entrée de la barre latérale : **Lookup Master Data**) vous permet de consulter et de gérer les données de référence que DocBits utilise pour valider les données extraites des documents par rapport à votre système ERP. Elle est essentielle pour un PO matching précis, la validation des fournisseurs et la saisie automatique des champs. Ouvrez-la depuis **Paramètres → Traitement des documents → Lookup Master Data** (groupe **Traitement des documents** de la barre latérale).

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-fr.png" alt="Consultation des données de base : sources et tableau fournisseur. Les valeurs et identifiants de l’organisation sont masqués."><figcaption><p>Consultation des données de base : sources et tableau fournisseur. Les valeurs et identifiants de l’organisation sont masqués.</p></figcaption></figure>

## Sources de données

Le panneau de gauche répertorie quatre catégories de sources de données :

| Source | Description |
|--------|-------------|
| **BOD Input Data** | Données reçues via des messages Infor BOD (Business Object Document). |
| **ERP API Data** | Données récupérées directement depuis votre système ERP via une API. Cliquez sur l'icône en forme d'engrenage pour configurer la connexion API. |
| **Imported** | Données importées manuellement (par exemple via un téléversement CSV). Cliquez sur l'icône **+** pour ajouter de nouvelles données. |
| **DocBits Master Data** | Données de référence internes gérées au sein de DocBits. |

## Tableau de données

La sélection d'une source de données ouvre ses données dans un tableau consultable et triable à droite :

* **Onglets** : chaque onglet correspond à un type de données de référence (par exemple Fournisseur, Bon de commande, Article).
* **Recherche** : filtrez par colonne (**Search by column**) ou recherchez par texte (**Search String**).
* **Actions** : mettre à jour les libellés de colonnes, masquer les colonnes vides, mettre à jour les alias ou télécharger les données au format CSV.
* **Pagination** : parcourez de grands ensembles de données à l'aide des commandes de page.

Les tableaux Fournisseur et Bon de commande comprennent des colonnes telles que ID fournisseur, Nom du fournisseur, Adresse, Bank Id, Numéro de BC, ID article, Description, Quantité, Prix unitaire, Montant total, Devise et Statut, ainsi que les champs personnalisés.

## Paramètres

Cliquez sur **Settings** (icône en forme d'engrenage) en bas à gauche du panneau des sources de données pour ouvrir les paramètres des données de référence.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-fr.png" alt="Paramètres des données de base : synchronisation des comptes fournisseurs et durée de conservation des bons de commande. Les réglages affichés n’ont pas été modifiés."><figcaption><p>Paramètres des données de base : synchronisation des comptes fournisseurs et durée de conservation des bons de commande. Les réglages affichés n’ont pas été modifiés.</p></figcaption></figure>

### BOD fournisseur

**Autoriser la synchronisation de plusieurs comptes fournisseurs**

* **Activé** : un même fournisseur peut avoir plusieurs éléments `<FinancialParty>` dans le BOD (souvent en raison de plusieurs IBAN ou comptes financiers). Toutes les entrées `<FinancialParty>` sont extraites et enregistrées dans la table des fournisseurs, ce qui permet de stocker plusieurs attributs financiers.
* **Désactivé** : seul le dernier élément `<FinancialParty>` trouvé pour le fournisseur est extrait. Les attributs financiers antérieurs (par exemple des IBAN supplémentaires) sont ignorés et seules les données de la dernière occurrence sont enregistrées.

### Assistant de suppression des commandes fournisseur

**Delete Purchase Order After** : choisissez quand les bons de commande clôturés doivent être supprimés. Après la période sélectionnée, les enregistrements sont supprimés automatiquement.

{% hint style="warning" %}
Les bons de commande supprimés ne sont plus disponibles pour le PO matching. Choisissez une période plus longue que celle pendant laquelle des factures pour ces commandes peuvent encore arriver.
{% endhint %}

{% hint style="info" %}
Pour savoir comment charger des données de référence dans DocBits, consultez [Importer des données de référence](../../../infor-integration-and-configuration/importing-customer-master-data/).
{% endhint %}

## Tutoriels vidéo

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/fr.mp4" %}
Sources de données de base, listes de valeurs et paramètres des données de base dans DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
{% endembed %}
