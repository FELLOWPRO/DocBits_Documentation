# Utilisateurs

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/fr.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207-fr.png" alt="Liste des utilisateurs dans les paramètres avec les colonnes Nom, E-mail, Dernière connexion, Administrateur, Administrateur système, Actif et Actions ; les noms et adresses e-mail sont des exemples"><figcaption><p>Paramètres → Organisation et accès → Utilisateurs. Les noms et adresses e-mail sont des exemples.</p></figcaption></figure>

La page Utilisateurs permet aux administrateurs de gérer les personnes qui travaillent dans votre organisation DocBits : ajouter un utilisateur, accorder ou retirer des droits d'administrateur, et désactiver des comptes lorsqu'une personne quitte l'entreprise. Ouvrez-la sous **Paramètres → Organisation et accès → Utilisateurs**. Qui peut voir quels documents ne se décide pas ici, mais avec [Groupes et autorisations](../groups-and-permissions/README.md).

## Liste des utilisateurs

Le tableau des utilisateurs affiche les colonnes suivantes :

| Colonne | Description |
|--------|-------------|
| **Nom** | Le nom complet de l'utilisateur. |
| **E-mail** | L'adresse e-mail de l'utilisateur, qui sert d'identifiant de connexion. |
| **Dernière connexion** | Date et heure de la connexion la plus récente de l'utilisateur. La colonne ne peut pas être triée. |
| **Administrateur** | Case à cocher des privilèges d'administrateur. Les Admins peuvent accéder à tous les paramètres et gérer les autres utilisateurs. Vous pouvez la cocher ou la décocher directement dans la liste ; la modification est enregistrée **immédiatement**, sans question de confirmation (un bref message la confirme). |
| **Administrateur système** | Case à cocher désignant l'unique System Admin de l'organisation — le compte que DocBits utilise pour les actions automatiques, en arrière-plan (comme les imports et exports automatisés). Un System Admin dispose toujours aussi des privilèges d'Admin. En lecture seule dans la liste. Consultez [Privilèges d'administration](admin-privileges.md#admin-vs-system-admin) pour comprendre la différence entre Admin et System Admin. |
| **Actif** | Indique si le compte utilisateur est actuellement actif (en lecture seule dans la liste). Les utilisateurs inactifs ne peuvent pas se connecter. Modifiez-le avec **Account Active** dans la boîte de dialogue de modification. |
| **Actions** | Menu de ligne avec **Éditer** et **Supprimer**. Un clic sur une ligne ouvre la page de détail de l'utilisateur, qui propose aussi **Renvoyer l'e-mail de configuration du mot de passe**. Voir [Modification des détails de l'utilisateur](modifying-user-details.md). |

Utilisez la barre de **Recherche** en haut pour retrouver des utilisateurs par prénom, nom ou adresse e-mail (pas par identifiant). La liste se met à jour après une courte pause dans la saisie, ou immédiatement avec la touche Entrée. Les autres colonnes peuvent être triées en cliquant sur l'en-tête et réordonnées par glisser-déposer ; DocBits mémorise l'ordre dans votre navigateur. La liste n'a pas de pagination.

## Historique des connexions

La page Utilisateurs elle-même n'affiche que la date de la dernière connexion. Pour l'historique complet des connexions réussies et échouées, ouvrez **Paramètres → Système et administration → Activité et audit** et choisissez l'onglet **Connexions**. Voir [Connexions (Activité et audit)](login-analytics.md).

## Ajouter un nouvel utilisateur

1. Cliquez sur le bouton **Ajouter un utilisateur** en haut à droite.
2. Renseignez la boîte de dialogue :
   * **Prénom** et **Nom de famille** : le nom complet de l'utilisateur. Le nom est obligatoire.
   * **E-mail** : utilisé comme identifiant de connexion et pour les notifications. Ce doit être une adresse e-mail valide, qui ne peut pas être modifiée par la suite. Si l'adresse est déjà utilisée, DocBits affiche une erreur.
   * **Administrateur** et **Administrateur système** : cochez **Administrateur** pour accorder des droits d'administrateur. Laissez les deux cases décochées pour un utilisateur standard. Cocher **Administrateur système** accorde aussi les droits d'Admin.
3. Cliquez sur **Enregistrer** pour créer le compte utilisateur. Le nouvel utilisateur reçoit un e-mail contenant un lien pour définir son premier mot de passe sur la page **Définir le mot de passe**. Si l'e-mail n'arrive pas, ouvrez l'utilisateur et utilisez **Renvoyer l'e-mail de configuration du mot de passe**. Voir [Accéder à DocBits et se connecter](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#premier-mot-de-passe-pour-les-comptes-crees-par-un-administrateur).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207-fr.png" alt="Boîte de dialogue Ajouter un utilisateur avec les champs Prénom, Nom de famille et E-mail et les options Administrateur et Administrateur système"><figcaption><p>La boîte de dialogue **Ajouter un utilisateur**.</p></figcaption></figure>

Il n'y a pas de champ pour un nom d'utilisateur ni pour un mot de passe : l'utilisateur se connecte avec son adresse e-mail et définit son mot de passe via le lien de l'e-mail.

> **Remarque :** chaque organisation ne peut avoir qu'un seul System Admin, et le choisir accorde automatiquement aussi les droits d'Admin. Vous pouvez aussi le définir ou le retirer plus tard dans la boîte de dialogue **Edit User**, mais pas pour votre propre compte. Consultez [Privilèges d'administration](admin-privileges.md#admin-vs-system-admin) pour savoir quand l'utiliser.

## Étapes suivantes

* Modifier ou supprimer un utilisateur : [Modification des détails de l'utilisateur](modifying-user-details.md).
* Décider de ce que l'utilisateur peut voir et faire : [Groupes et autorisations](../groups-and-permissions/README.md).
* Comprendre les rôles : [Privilèges d'administration](admin-privileges.md).
