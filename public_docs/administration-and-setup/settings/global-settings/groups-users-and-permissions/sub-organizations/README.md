# Sous-organisations

Les sous-organisations vous permettent de diviser une organisation DocBits en parties, par exemple par service, site ou unité opérationnelle, afin de séparer les utilisateurs et les documents. Utilisez-les pour des configurations multi-entités dans lesquelles chaque unité ne doit travailler qu'avec ses propres documents. Ouvrez-les sous **Paramètres → Organisation et accès → Sous-organisations**. La page est réservée aux administrateurs.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/fr.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Liste des sous-organisations avec les colonnes Nom, Description et Actions et le bouton Nouveau"><figcaption><p>Paramètres → Organisation et accès → Sous-organisations.</p></figcaption></figure>

## Sous-organisations ou groupes ?

| Utilisez… | Lorsque vous voulez… |
|---|---|
| **Sous-organisations** | Séparer les personnes et les documents par unité de l'entreprise. Un utilisateur travaille à la fois dans une seule sous-organisation et voit les documents de cette unité. |
| **[Groupes et autorisations](../groups-and-permissions/README.md)** | Contrôler ce que les utilisateurs peuvent faire (consulter, modifier, approuver, supprimer) et à quels documents ils peuvent accéder au sein de l'organisation. |

Les deux peuvent être combinés. Ne créez pas une sous-organisation uniquement pour restreindre ce qu'un rôle peut faire ; utilisez un groupe pour cela.

## Principaux avantages

* **Organisation structurée** : regroupez les utilisateurs et les documents par service, site ou unité opérationnelle.
* **Attribution claire** : un utilisateur voit les documents de la sous-organisation à laquelle il est affecté. Les sous-organisations n'ont pas de droits propres ; ce qu'un utilisateur peut faire se définit avec [Groupes et autorisations](../groups-and-permissions/README.md).

## Liste des sous-organisations

| Colonne | Description |
|--------|-------------|
| **Nom** | Le nom de la sous-organisation. |
| **Description** | Une brève description de l'objectif de la sous-organisation ; affichée sous la forme « - » si elle est vide. |
| **Actions** | Menu de ligne avec **Gérer les utilisateurs**, **Modifier** et **Supprimer**. |

<figure><img src="../../../../../.gitbook/assets/sub-organizations-row-menu-20261207-fr.png" alt="Liste des sous-organisations avec le menu Actions de la ligne ouvert, avec Gérer les utilisateurs, Éditer et Supprimer"><figcaption><p>Le menu **Actions** de la ligne avec **Gérer les utilisateurs**, **Éditer** et **Supprimer**. Certains noms et descriptions sont des exemples.</p></figcaption></figure>

Utilisez la barre **Sous-organisation de recherche** pour trouver des sous-organisations par leur nom ; la liste se filtre pendant la saisie. Les colonnes peuvent être triées et réordonnées par glisser-déposer ; DocBits mémorise votre ordre de tri.

## Créer une sous-organisation

1. Cliquez sur le bouton **+ Nouveau** dans le coin supérieur droit.
2. Saisissez le **Nom du champ** (le nom de la sous-organisation, obligatoire) et, éventuellement, une **Description**.
3. Cliquez sur **Enregistrer**.

Règles pour le nom :

* DocBits enregistre le nom en **majuscules**, quelle que soit la saisie (« north » devient NORTH).
* Le formulaire accepte les lettres, les chiffres, les tirets bas et les espaces ; les autres caractères, comme le trait d'union, sont refusés.
* Le nom doit être unique dans votre organisation ; sinon, DocBits signale qu'une autre sous-organisation porte déjà ce nom.
* Le nom peut comporter jusqu'à 80 caractères et la description jusqu'à 255.

La création d'une sous-organisation n'ajoute que le nom et la description ; elle ne copie ni paramètres ni documents d'une autre unité.

<figure><img src="../../../../../.gitbook/assets/sub-organization-create-error-20261207-fr.png" alt="Boîte de dialogue Créer une nouvelle sous-organisation avec un trait d'union dans le nom et le message de validation Le champ ne peut contenir que des caractères"><figcaption><p>Un nom contenant un caractère non autorisé, ici un trait d'union, est refusé avec un message sous le champ.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization-fr.png" alt="Fenêtre de création d’une sous-organisation avec les champs de nom et de description"><figcaption><p>Saisissez le nom de la sous-organisation et sa description, puis sélectionnez « Enregistrer ».</p></figcaption></figure>

## Gérer les utilisateurs d'une sous-organisation

Choisissez **Gérer les utilisateurs** dans le menu **Actions** de la ligne pour voir les utilisateurs de la sous-organisation. La boîte de dialogue comporte un champ de recherche du nom d'utilisateur et un bouton **Ajouter un utilisateur**.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization-20261207.png" alt="Liste des utilisateurs d'une sous-organisation"><figcaption><p>Les utilisateurs d'une sous-organisation.</p></figcaption></figure>

Pour ajouter un utilisateur, sélectionnez-le dans la boîte de dialogue **Ajouter un utilisateur**. L'option **Retirer des autres sous-organisations** détermine si l'utilisateur est retiré en même temps de ses autres sous-organisations ; laissez-la désactivée si l'utilisateur doit travailler dans plusieurs unités.

<figure><img src="../../../../../.gitbook/assets/sub-organization-add-user-20261207-fr.png" alt="Boîte de dialogue Ajouter un utilisateur au-dessus de la liste des utilisateurs d'une sous-organisation, avec le champ Sélectionner l'utilisateur et la case Retirer des autres sous-organisations"><figcaption><p>Ajout d'un utilisateur à une sous-organisation. Les noms de la liste en arrière-plan sont des exemples.</p></figcaption></figure>

Pour retirer un utilisateur de la sous-organisation, ouvrez le menu de ligne de l'utilisateur dans la boîte de dialogue et choisissez **Supprimer**. Cela ne supprime que l'affectation ; le compte utilisateur reste. Les comptes utilisateurs eux-mêmes (nom, droits, état actif) se modifient sur la page [Utilisateurs](../users/README.md).

## Modifier ou supprimer une sous-organisation

* **Modifier** dans le menu **Actions** de la ligne change le **Nom** et la **Description**.
* **Supprimer** demande une confirmation avant de retirer la sous-organisation. La sous-organisation est marquée comme supprimée et disparaît de la liste, mais rien n'est déplacé ni supprimé avec elle : les affectations d'utilisateurs, les documents et la configuration ne sont pas migrés. Un utilisateur qui travaille actuellement dans la sous-organisation supprimée repasse à l'organisation principale. Vous ne pouvez pas annuler la suppression sur cette page ; vérifiez donc quels utilisateurs et documents appartiennent à l'unité avant de la supprimer.

## Option « Afficher l'organisation transversale » (Cross)

Ce paramètre est un commutateur en haut de la page Sous-organisations. Il s'applique à l'ensemble de l'organisation et est enregistré immédiatement. Lorsqu'il est activé, **CROSS** peut être sélectionné dans le sélecteur d'organisation (affiché dès que des sous-organisations existent), et le tableau de bord affiche alors les documents de toutes les sous-organisations dans une seule vue combinée, au lieu d'une seule.

### Comment utiliser Cross

1. Accédez au **tableau de bord (Dashboard)**.
2. Dans le coin supérieur droit, là où l'on bascule entre les sous-organisations, sélectionnez **CROSS**.
3. La page se recharge et affiche les documents de toutes les sous-organisations.
4. Pour revenir à la vue d'une seule sous-organisation, sélectionnez une sous-organisation dans le sélecteur.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Sélecteur de sous-organisations transversales"><figcaption><p>Sélection de Cross dans le sélecteur d'organisation en haut à droite</p></figcaption></figure>

Cela est utile pour les administrateurs qui ont besoin d'une vue d'ensemble centralisée de tous les documents de l'organisation.
