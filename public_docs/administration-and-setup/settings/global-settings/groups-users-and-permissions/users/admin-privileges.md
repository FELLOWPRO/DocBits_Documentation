# Rôles Admin et System Admin

DocBits propose deux rôles d'administrateur, définis par utilisateur sur la page [Utilisateurs](README.md) (**Paramètres → Organisation et accès → Utilisateurs**) : **Admin** et **System Admin**. Cette page explique la différence afin que vous attribuiez le bon rôle au bon compte.

## Admin et System Admin

Les noms se ressemblent, mais ils remplissent des fonctions différentes.

### Admin — une personne qui gère votre organisation

Un **Admin** est une personne réelle de votre équipe autorisée à gérer DocBits. Les Admins peuvent :

* Ouvrir toutes les sections des **Paramètres** et modifier le fonctionnement de votre organisation.
* Ajouter de nouveaux utilisateurs, les modifier, les activer ou les désactiver, et décider qui d'autre devient Admin.
* Configurer les groupes, les permissions, les intégrations et les flux de travail.

Vous pouvez avoir **autant d'Admins que nécessaire**, et vous pouvez accorder ou retirer le rôle d'Admin à n'importe quel utilisateur à tout moment. La plupart des administrateurs de votre équipe sont de ce type.

### System Admin — le compte que DocBits utilise pour agir de lui-même

Un **System Admin** est **un compte spécial unique par organisation** que DocBits utilise pour les actions qui se produisent **automatiquement, sans qu'une personne clique sur un bouton** — par exemple lorsque des documents sont importés depuis un e-mail, exportés vers un autre système ou transmis en arrière-plan par un service connecté.

Considérez-le comme le compte « robot » de l'organisation. Lorsque le système fait quelque chose de lui-même, il le fait **en tant que System Admin**, de sorte que cette activité automatique soit facile à reconnaître et ne se confonde pas avec le travail de vos collaborateurs réels.

Un System Admin se distingue de trois manières :

* **C'est toujours aussi un Admin.** Choisir System Admin accorde automatiquement à ce compte l'ensemble des droits d'Admin.
* **Il n'y en a qu'un seul par organisation.** Une fois qu'un System Admin existe, vous ne pouvez désigner aucun autre utilisateur comme System Admin.
* **Vous pouvez le définir à la création de l'utilisateur ou plus tard.** Cochez **System Admin** dans la boîte de dialogue **Add User** ou **Edit User**. Si l'organisation a déjà un System Admin, DocBits refuse un second ; décochez d'abord la case sur le System Admin actuel. Vous ne pouvez pas modifier le statut de System Admin de votre propre compte.

> **Recommandation :** créez un compte dédié à cet usage — par exemple `system@your-company.com` — et désignez-le comme System Admin. Ainsi, toute action effectuée automatiquement par DocBits apparaît clairement comme celle du **System Admin** dans vos journaux et l'historique de vos documents, séparément de vos utilisateurs réels.

### En un coup d'œil

| | Admin | System Admin |
|---|---|---|
| Accès complet à la gestion de l'organisation | Oui | Oui |
| Nombre possible | Autant que nécessaire | Un seul |
| Modifiable après la création de l'utilisateur | Oui, à tout moment | Oui, dans la boîte de dialogue Edit User (pas pour votre propre compte) |
| Utilisé pour les actions automatiques, en arrière-plan | Non | Oui |
| Dispose toujours des droits d'Admin | — | Oui |

## Recommandations

* **Gardez un petit nombre d'Admins.** N'accordez les droits d'Admin qu'aux personnes qui gèrent réellement l'organisation. Les Admins peuvent ouvrir tous les paramètres ; chaque Admin supplémentaire représente donc un risque supplémentaire. Contrôlez de temps en temps la colonne **Administrateur** de la page Utilisateurs.
* **Protégez les comptes Admin avec un second facteur.** Utilisez l'[authentification à deux facteurs](../../company-information/two-factor-authentication.md) afin qu'un mot de passe volé ne suffise pas.
* **Utilisez un compte System Admin dédié** (par exemple `system@your-company.com`) et ne l'utilisez pas pour le travail quotidien.
* **Contrôlez ce que les Admins ont fait.** L'[Audit des accès](../../../log-settings/access-audit.md) enregistre les actions de création, de modification et de suppression dans votre organisation ; l'onglet **Sign-ins** de [Activité et audit](login-analytics.md) indique quand les personnes se sont connectées et quelles tentatives ont échoué.
