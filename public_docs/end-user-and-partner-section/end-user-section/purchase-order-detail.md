# Détail du bon de commande

Combien d’articles reste-t-il à recevoir ? Comparez la quantité commandée et la quantité reçue pour chaque ligne du bon de commande. En cas d’écart, vérifiez les données dans l’aperçu du document original.

## Ouvrir un bon de commande

1. Dans le menu principal, ouvrez le tableau de bord des bons de commande.
2. Recherchez le numéro du bon ou utilisez les filtres pour réduire la liste.
3. Sur la ligne concernée, choisissez l’action qui permet de consulter le bon. Repérez l’icône en forme d’œil ou la colonne des actions.

Vérifiez le numéro du bon dans le titre avant de comparer les lignes.

<figure><img src="../../.gitbook/assets/purchase-order-detail-fr.png" alt="Détail du bon de commande en français avec les huit champs et les colonnes de quantité et de prix"><figcaption><p>Les données du bon figurent au-dessus des en-têtes de colonne. Les valeurs sont masquées. La capture exclut les lignes individuelles et le document original.</p></figcaption></figure>

Dans la version affichée, le champ **Nom de l’expéditeur** correspond en réalité au destinataire de la livraison. La colonne **UNIT PRICE** indique le prix unitaire.

## Données de la commande

| Champ | Signification |
| --- | --- |
| **Statut de la commande** | État actuel de la commande, par exemple OPEN pour une commande ouverte. |
| **Numéro de bon de commande** | Numéro unique qui identifie la commande. |
| **Date de commande** | Date à laquelle la commande a été passée. |
| **Date de livraison demandée** | Date souhaitée pour la livraison des marchandises. |
| **Montant total** | Valeur de la commande entière. |
| **Destinataire de la livraison** | Personne ou entité qui reçoit les marchandises. Dans la capture, le champ porte le libellé Nom de l’expéditeur. |
| **Entrepôt** | Entrepôt auquel les marchandises sont destinées. |
| **Géocode** | Code de localisation de l’entrepôt. |

## Vérifier les lignes de commande

Chaque ligne correspond à un article ou à une prestation. Une coche verte à côté de la quantité reçue indique que la totalité de la quantité commandée pour cette ligne a été reçue.

| Colonne | Signification |
| --- | --- |
| **Statut** | État de la ligne, par exemple OPEN. |
| **Numéro de ligne** | Position de la ligne dans le bon de commande. |
| **Identifiant de l’article** | Référence interne de l’article. |
| **Identifiant de l’article du fournisseur** | Référence utilisée par le fournisseur. |
| **Description** | Désignation de l’article ou de la prestation. |
| **Quantité** | Nombre d’unités commandées. |
| **Quantité reçue** | Nombre d’unités reçues à ce jour. |
| **Prix unitaire** | Prix d’une unité, indiqué dans la colonne UNIT PRICE. |
| **Montant total** | Valeur de la ligne. |

### Frais associés à une ligne

Si des frais supplémentaires, par exemple des frais de transport ou de manutention, sont répartis sur une ligne, une icône apparaît dans la première colonne. Sélectionnez-la pour afficher ou masquer le tableau des frais. Il indique l’identifiant, le montant et le type de frais ainsi que le numéro du bon de commande. Si aucun frais n’est affecté à la ligne, l’icône est absente.

DocBits extrait les frais du bon de commande original. Pour les rapprocher des frais facturés, consultez les [outils de rapprochement des bons de commande](purchase-order-matching/purchase-order-matching-tools.md) et le guide de [comparaison du total des frais](../../administration-and-setup/workflow/cards-overview/and/compare-with-purchase-order/compare-total-charges.md).

## Aperçu du document

Comparez les données extraites au PDF du bon de commande original. Si l’aperçu ne figure pas à côté des informations de la commande, faites défiler la page jusqu’en dessous des lignes.

## Bon de commande introuvable

Si le numéro figurant dans l’adresse de la page ne correspond à aucune commande de votre organisation, DocBits indique qu’aucune donnée n’a été trouvée. Revenez au [tableau de bord des bons de commande](purchase-order-dashboard.md) et ouvrez un bon depuis la liste.

## Guides associés

- [Tableau de bord des bons de commande](purchase-order-dashboard.md) pour rechercher et filtrer les commandes
- [Rapprochement des bons de commande](purchase-order-matching/README.md) pour comparer une facture à une commande
