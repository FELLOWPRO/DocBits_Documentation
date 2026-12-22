# Vérification automatique des mises à jour de CA

Les commandes d'achat évoluent dans votre ERP après leur chargement dans DocBits : des lignes sont ajoutées, des quantités ou des prix sont ajustés, ou d'autres factures consomment une partie de la commande. **Vérification automatique des mises à jour de CA** (**Auto check for PO updates**) garantit que les personnes qui rapprochent une facture travaillent avec les données actuelles de la commande d'achat et non avec une copie obsolète.

## Où le trouver

**Paramètres → Traitement des documents → Types de documents**, sélectionnez l'icône d'engrenage (**Plus de paramètres**) sur la carte du type de document, ouvrez la section **Bon de commande** et activez **Vérification automatique des mises à jour de CA**.

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="Interrupteur Vérification automatique des mises à jour de CA activé, avec une flèche qui le désigne"><figcaption><p>L'interrupteur <strong>Vérification automatique des mises à jour de CA</strong> dans la section Bon de commande.</p></figcaption></figure></div>

## Ce qui se passe lorsqu'il est activé

À chaque ouverture de l'écran **Appariement de commande d'achat** pour un document, DocBits compare les données de commande d'achat enregistrées sur le document avec les données actuelles de la commande. Une commande d'achat est considérée comme **mise à jour** lorsque :

* le nombre de lignes diffère, ou
* une ligne a été modifiée depuis son chargement, ou son prix unitaire calculé est différent.

La quantité consommée des lignes (la part de chaque ligne déjà rapprochée par d'autres documents) est actualisée en silence et ne compte pas comme une mise à jour.

Pour une commande d'achat mise à jour, une **icône d'information** apparaît à côté de l'icône d'actualisation, près du numéro de commande d'achat. L'icône indique à l'utilisateur que la commande d'achat doit être actualisée avant de prendre des décisions.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="Numéro de commande d'achat avec une flèche qui désigne l'icône d'information à côté de l'icône d'actualisation"><figcaption><p>L'icône d'information à côté de l'icône d'actualisation signale une commande d'achat mise à jour.</p></figcaption></figure></div>

Pour charger les données actuelles, cliquez sur l'**icône d'actualisation** à côté du numéro de commande d'achat.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="Numéro de commande d'achat avec une flèche qui désigne l'icône d'actualisation"><figcaption><p>Cliquez sur l'icône d'actualisation pour charger les données actuelles de la commande d'achat.</p></figcaption></figure></div>

## Actualiser automatiquement

Lorsque **Vérification automatique des mises à jour de CA** est activée, un second interrupteur, **Mise à jour automatique des données de CA** (**Auto update PO data**), apparaît en dessous. Avec cet interrupteur activé, DocBits actualise lui-même les commandes d'achat mises à jour et relance l'appariement automatique de la commande d'achat, de sorte que les utilisateurs n'ont pas à cliquer sur l'icône d'actualisation. Tant qu'une commande d'achat attend son actualisation, l'exportation automatique du document est suspendue.

## Quand l'utiliser

* Activez-la si les commandes d'achat de votre ERP changent souvent entre la réception de la facture et le rapprochement.
* Laissez-la désactivée si les commandes d'achat sont stables. La vérification ajoute une recherche des données actuelles de la commande d'achat à chaque ouverture de l'écran de rapprochement.

{% hint style="warning" %}
Une actualisation remplace les données de commande d'achat du document par les données actuelles de l'ERP. Vérifiez le résultat du rapprochement après une actualisation, en particulier lorsque **Mise à jour automatique des données de CA** est activée.
{% endhint %}

**Guides associés** · [Règles de Correspondance des Bons de Commande](purchase-order-matching-rules.md) · [préciser la référence des tolérances et comparaisons PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
