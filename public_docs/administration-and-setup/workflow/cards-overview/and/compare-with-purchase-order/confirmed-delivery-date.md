# Date de livraison confirmée

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

## **Objet**

Cette carte compare les dates de livraison confirmées figurant sur les factures ou les documents d'expédition avec les dates de livraison acceptées d'une table de recherche des données de base.

## **Composants de la carte**

1. **Operator**
   * **Description:** Définit la condition de comparaison entre la date de livraison confirmée et la date de livraison acceptée.
   * **Options:**
     * **Is:** Confirme que la date de livraison correspond à la date de livraison acceptée dans les données de base.
     * **Is Not:** Vérifie que la date de livraison ne correspond pas à la date de livraison acceptée dans les données de base.
2. **Master Data Table Lookup**
   * **Description:** Indique la table de référence contenant les dates de livraison acceptées utilisées pour la comparaison.
   * **Detail:** La table est définie par le paramètre **Master Data Table** et peut contenir des métadonnées supplémentaires, comme des numéros de commande ou des régions de livraison.

## **Fonctionnement**

* **Comparaison des dates :** Le système compare la date de livraison confirmée de la facture ou du document d'expédition avec la date de livraison acceptée dans la table de recherche des données de base indiquée.
* **Exécution de l'action :** Selon le résultat de la comparaison, la carte peut déclencher des actions suivantes, comme des notifications.

## **Configuration**

* Pour configurer cette carte, les utilisateurs sélectionnent le champ qui représente la date de livraison confirmée dans le document et indiquent la table de recherche des données de base contenant les dates de livraison acceptées. Un opérateur est ensuite choisi pour définir la façon dont les deux dates doivent être comparées (par exemple, **Is** ou **Is Not**).

## **Scénario d'exemple**

* Une facture indique une date de livraison confirmée au 10 juin, tandis que la table de recherche des données de base spécifie une date de livraison acceptée au 15 juin. Avec l'opérateur **Is Not**, la carte signale l'écart pour examen, ce qui permet à l'équipe logistique d'en identifier la cause et d'ajuster les plannings en conséquence.

**Guides associés** · [Rendre la tolérance et le sens de référence PO explicites](../../../workflow-learning-path/tolerances-and-po.md) · [Cartes de PO Matching : guide complet](../../po-matching-complete-guide.md)
