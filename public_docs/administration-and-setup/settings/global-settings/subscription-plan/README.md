# Plan d'abonnement

<figure><img src="../../../../.gitbook/assets/subscriptions_overview.png" alt="Plan d'abonnement"><figcaption><p>Page Plan d'abonnement</p></figcaption></figure>

La page **Plan d'abonnement** offre aux administrateurs une vue d'ensemble complète de l'abonnement DocBits en un seul endroit : le plan lui-même, les abonnements aux applications et fonctionnalités activés pour votre organisation, ainsi que votre consommation de jetons. Ouvrez-la depuis **Paramètres → Organisation et accès → Plan d'abonnement**.

> **Accès :** la page est réservée aux administrateurs.

La page comporte quatre sections repliables. **Feature Subscriptions** et **Usage analytics** sont ouvertes à votre arrivée ; **Subscription Plan** et **Subscription Usage** sont repliées au départ. Deux sections montrent la consommation : **Usage analytics** compare votre consommation avec le volume inclus et vous avertit avant qu'il soit épuisé, et **Subscription Usage** détaille la consommation par période.

## Subscription Plan

Cette section est repliée au départ. Elle affiche une carte par abonnement principal. L'en-tête de la carte est le nom du plan de l'abonnement (par exemple **DocBits**), avec le nombre de jours restants ainsi que les dates de début et de fin. Sans abonnement, la carte indique **No Subscription**. En dessous se trouvent trois cartes avec des chiffres en temps réel pour votre organisation, chacune avec une ligne **Count** :

| Carte                | Description                                                                 |
| -------------------- | --------------------------------------------------------------------------- |
| **Users**            | Le nombre d'utilisateurs de votre organisation.                             |
| **Sub Organization** | Le nombre de sous-organisations.                                            |
| **Suppliers**        | Le nombre de fournisseurs (organisations de fournisseurs qui vous sont libérées). |

## Feature Subscriptions

<figure><img src="../../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Abonnements aux fonctionnalités"><figcaption></figcaption></figure>

Cette section est ouverte par défaut. Elle répertorie un ensemble fixe de 11 applications et fonctionnalités DocBits et indique si chacune est souscrite pour votre organisation : AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector et DocScan.

| Colonne                   | Description                                                                                                    |
| ------------------------- | -------------------------------------------------------------------------------------------------------------- |
| **App**                   | L'application ou la fonctionnalité DocBits.                                                                    |
| **Subscription**          | Le plan souscrit pour cette application, ou **Not subscribed**.                                                |
| **Status**                | Voir le tableau des statuts ci-dessous.                                                                        |
| **Start Date / End Date** | La période d'abonnement (deux colonnes).                                                                       |
| **Days Left**             | Jours restants jusqu'à la date de fin.                                                                         |
| **Actions**               | Menu de ligne (trois points). Les entrées dépendent du statut de l'application, voir ci-dessous.               |

| Statut         | Signification                                                                                |
| -------------- | -------------------------------------------------------------------------------------------- |
| **Active**     | L'abonnement est en cours et se renouvelle automatiquement.                                  |
| **Cancelling** | L'abonnement est encore actif, mais le renouvellement automatique est désactivé ; il prend donc fin à la date de fin. |
| **Expired**    | L'abonnement n'est plus actif.                                                               |
| **None**       | L'application n'a jamais été souscrite.                                                      |

### Actions par application

| Action | Affichée lorsque | Fonction |
|---|---|---|
| **Subscribe** | Le statut est **None** ou **Expired** | Ouvre la boîte de dialogue **Choose your plan**. |
| **Gérer** | Le statut est **Active** | Ouvre la même boîte de dialogue pour modifier le plan de cette application. |
| **Resume subscription** | Le statut est **Cancelling** | Réactive immédiatement l'abonnement, afin qu'il se poursuive au lieu de prendre fin. |
| **Change contract start** | L'application a un abonnement, et uniquement pour les administrateurs globaux de DocBits | Modifie la date à partir de laquelle les jetons restants sont comptés par année de contrat. |

La boîte de dialogue **Choose your plan** affiche une carte par plan disponible avec son nom et sa durée en jours. Un badge signale le plan actuellement **Active** et le plan **Recommended**. Utilisez **Cancel** pour quitter sans modification.

> **Avertissement :** **Confirm** dans cette boîte de dialogue crée ou modifie un véritable abonnement pour votre organisation. Ne l'utilisez pas pour explorer la page.

<figure><img src="../../../../.gitbook/assets/subscriptions-actions-menu-20261207-fr.png" alt="Abonnements aux fonctionnalités avec le menu Actions d'une application ouvert"><figcaption><p>Le menu Actions d'une application. N'utilisez pas Confirm dans la boîte de dialogue du plan pour explorer.</p></figcaption></figure>

Un abonnement en cours d'annulation reste actif jusqu'à sa date de fin. Vérifiez la date de fin avant d'annuler une application dont vos processus dépendent.

## Usage analytics

<figure><img src="../../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Usage analytics"><figcaption><p>Carte Usage analytics</p></figcaption></figure>

Cette section est ouverte par défaut. Elle montre quelle part du volume de jetons inclus vos applications souscrites a utilisée pendant la période de facturation en cours. La ligne d'en-tête nomme cette période, par exemple `Current billing period: Jan 1, 2026 – Dec 31, 2026`. La période est votre année de contrat : elle court d'un anniversaire du début de l'abonnement au suivant ; ce n'est donc une année civile que si le contrat commence le 1er janvier. Seuls les abonnements propres à votre organisation qui ne sont pas expirés sont pris en compte.

Chaque application disposant d'un volume de jetons a une ligne :

| Élément                | Description                                                                                                       |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **App** et plan        | L'application et l'abonnement auquel le volume appartient (par ex. AI Workforce, DocNet).                         |
| Barre de progression   | Part des jetons inclus déjà utilisée.                                                                             |
| Texte d'utilisation    | Jetons utilisés sur le volume inclus, avec le pourcentage, par ex. `5,040,000 of 12,000,000 tokens used (42%)`.   |
| Statut                 | **Within limit**, **Approaching limit** à partir de 80 % du volume inclus, ou **Over limit** à partir de 100 %.   |

Lorsqu'une ligne dépasse la limite, elle ajoute la ligne **Over the included amount by N tokens**. Si l'utilisation n'a pas encore été calculée pour un abonnement, la ligne indique **Usage is not available yet for this subscription**, et si le chargement échoue, la carte affiche **Usage data could not be loaded. Please try again later.** La note de bas de la carte indique les seuils : avertissement à partir de 80 % du volume inclus, dépassement à partir de 100 %.

La page ne signale que le statut. Cette documentation ne fait aucune déclaration sur ce qui se passe pour le traitement lorsqu'une limite est dépassée ; demandez à votre interlocuteur DocBits si le contrat prévoit des conséquences.

### Utilisation sur les six derniers mois

Le graphique sous les lignes montre la consommation mensuelle de jetons d'une seule application, pour le mois en cours et les cinq mois précédents. Choisissez l'application dans la liste **App** au-dessus du graphique.

Si aucun abonnement ne comporte de volume de jetons, la carte affiche **No active subscription with a token allowance** et le graphique affiche **No usage recorded in the last six months**.

## Subscription Usage

La section **Utilisation de l'abonnement** (sous-titre : Surveillez l'utilisation de vos jetons et de votre flux de travail) est repliée au départ. Ouvrez-la pour voir ce que votre organisation a consommé sur une période.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-20261207-fr.png" alt="Section Utilisation de l'abonnement ouverte avec le tableau d'utilisation par type, période et jetons"><figcaption><p>La section Utilisation de l'abonnement ouverte.</p></figcaption></figure>

| Colonne | Description |
| --- | --- |
| **Type** | La catégorie d'utilisation. **Document** est toujours listée. **Workflow**, **Advanced Workflow** et **DocNet** ne sont listées que lorsque la fonction correspondante est activée pour votre organisation. |
| **De / À** | La période pour laquelle l'utilisation est indiquée. |
| **Tokens Utilisé** | Jetons consommés pendant la période. |
| **Jetons Restants** | Le crédit restant de votre abonnement actif. Cette valeur ne dépend pas de la période sélectionnée et peut être négative lorsque plus de jetons ont été utilisés que ceux inclus. |

Par défaut, le tableau couvre le mois civil en cours. Utilisez **Sélectionner** pour ouvrir un calendrier et choisir une autre plage, puis confirmez avec **OK** (ou quittez avec **Fermer**). La sélection d'un seul jour ne rapporte que ce jour. Pour trier, cliquez sur la petite flèche vers le haut ou vers le bas à côté du libellé de **Type**, **From**, **To** ou **Remaining tokens** ; un clic sur le libellé lui-même ne trie pas.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-calendar-20261207-fr.png" alt="Tableau Utilisation de l'abonnement avec le calendrier Sélectionner ouvert"><figcaption><p>Le calendrier Sélectionner pour choisir une autre période.</p></figcaption></figure>

**Guides associés** · [Paramètres globaux](../README.md)
