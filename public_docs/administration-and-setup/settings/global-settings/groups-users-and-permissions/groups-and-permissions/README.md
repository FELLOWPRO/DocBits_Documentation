# Groupes et autorisations

Les groupes et les autorisations déterminent ce que les utilisateurs peuvent faire dans DocBits et quels documents ils peuvent voir. Vous rassemblez les utilisateurs en **groupes** (par exemple ACCOUNTS_PAYABLE ou PROCUREMENT) et accordez à chaque groupe ses propres droits par type de document et par champ. Un utilisateur hérite des droits de chaque groupe auquel il appartient ; si plusieurs groupes accordent des niveaux différents pour la même action, le niveau le plus élevé s'applique. Les administrateurs de l'organisation ne sont jamais limités par les groupes.

Cas d'usage typique : l'équipe comptabilité fournisseurs doit voir et modifier les factures sans pouvoir les supprimer, et l'équipe achats ne doit voir que les commandes d'achat. Vous créez un groupe par équipe, ajoutez les utilisateurs et définissez les autorisations une seule fois, au lieu de configurer chaque personne séparément.

Ouvrez la page sous **Paramètres → Organisation et accès → Groupes et autorisations**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Tutoriel Groupes et autorisations : définissez les rôles des utilisateurs, les droits d'accès et sécurisez votre espace de travail
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-fr.png" alt="Page Groupes et autorisations avec le navigateur de groupes à gauche et les détails du groupe sélectionné à droite"><figcaption><p>Le navigateur de groupes (à gauche) et les détails du groupe sélectionné (à droite).</p></figcaption></figure>

## Activer ou désactiver le système

Le commutateur **Activate/de-activate Groups & Permissions** en haut de la page active ou désactive l'ensemble du système basé sur les groupes. Le commutateur enregistre immédiatement ; il n'y a pas de bouton **Enregistrer**. Tant qu'il est désactivé, la liste des groupes n'est pas affichée, les paramètres des groupes restent enregistrés mais ne sont pas appliqués, et tous les utilisateurs disposent d'un accès complet. Ce qui change, ainsi que les risques d'une désactivation, sont décrits dans [Activation des autorisations](activating-permissions.md).

## Le navigateur de groupes

La page est divisée en deux volets. Le volet de gauche est le navigateur de groupes :

| Élément | Description |
|---------|-------------|
| **Search Group** | Filtre la liste des groupes par nom et description pendant la saisie. |
| **+ New** | Crée un nouveau groupe. Voir [Créer ou modifier un groupe](#create-or-edit-a-group). |
| **Entrée de groupe** | Sélectionne le groupe et ouvre ses détails dans le volet de droite. Tant qu'aucun groupe n'est sélectionné, le volet de droite affiche *Select a group to view details*. |

Chaque entrée de groupe possède un menu **⋮** (autres actions). Le volet de détails à droite propose les mêmes actions sous forme de boutons-icônes (modifier, gérer le contrôle d'accès, supprimer) et un bouton de fermeture.


| Action | Description |
|--------|-------------|
| **Edit** | Modifie le nom et la description du groupe. |
| **Manage Access Control** | Ouvre la matrice d'autorisations du groupe, où se définissent les autorisations par type de document et par champ. Voir [Contrôle d'accès](access-control.md). |
| **Delete** | Supprime le groupe après confirmation. |

<a id="create-or-edit-a-group"></a>

## Créer ou modifier un groupe

1. Cliquez sur **+ New** dans le navigateur de groupes. Pour modifier un groupe existant, ouvrez son menu **⋮** et choisissez **Edit**.
2. Saisissez un **Group Name** (obligatoire, 80 caractères au maximum) et, facultativement, une **Description**. Le nom ne peut contenir que des lettres, des chiffres et des tirets bas ; les espaces et les caractères spéciaux ne sont pas autorisés, utilisez donc un nom tel que ACCOUNTS_PAYABLE.
3. Cliquez sur **Save**. Le nouveau groupe apparaît dans le navigateur.
4. Sélectionnez le groupe, puis ajoutez ses utilisateurs dans la carte **Group Members** : choisissez **Add User**, sélectionnez l'utilisateur et cliquez sur **Save**. L'option **Supprimer des autres groupes** retire en même temps l'utilisateur de tous les autres groupes ; laissez-la désactivée (par défaut) si l'utilisateur doit conserver ses autres groupes. La liste des membres dispose de sa propre recherche. Pour retirer un membre, utilisez l'action de suppression dans la ligne du membre ; elle prend effet immédiatement.
5. Ouvrez **⋮ → Manage Access Control** et définissez ce que le groupe peut faire par type de document et par champ (voir [Contrôle d'accès](access-control.md)).

<figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207-fr.png" alt="Boîte de dialogue Créer un nouveau groupe avec un nom de groupe contenant un espace et un point d'exclamation et le message indiquant que les espaces et les caractères spéciaux ne sont pas autorisés"><figcaption><p>Le nom du groupe n'accepte que des lettres, des chiffres et des tirets bas. Tout autre caractère est refusé avec un message.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207-fr.png" alt="Boîte de dialogue Ajouter un utilisateur d'un groupe avec le champ Sélectionner l'utilisateur et l'option Supprimer des autres groupes"><figcaption><p>Ajout d'un utilisateur à un groupe. L'option **Supprimer des autres groupes** est réglée sur **non** par défaut.</p></figcaption></figure>

Si un utilisateur ne voit pas un document ou une action qu'il devrait voir, consultez [Dépannage](troubleshooting.md).

## Accès aux onglets de menu

Les administrateurs voient une section **Menu tabs** dans le volet de détails du groupe. Elle définit, pour ce groupe, quels onglets de menu les membres du groupe peuvent voir :

* Cochez un onglet pour l'accorder à ce groupe.
* Décochez un onglet pour le retirer à ce groupe.
* Chaque clic est enregistré immédiatement ; un bref message le confirme.

Chaque groupe est configuré séparément ; deux groupes peuvent donc voir des onglets de menu différents. La liste ne contient que les onglets qu'un administrateur peut attribuer à un groupe, actuellement le **Analytics dashboard**.

{% hint style="info" %}
**Vide = administrateurs de l'organisation uniquement.** Si aucun onglet n'est coché pour un groupe, les membres de ce groupe ne voient aucun des onglets protégés ; seuls les administrateurs de l'organisation y conservent l'accès.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/settings-roles-menu-tabs-en-20261010.png" alt="Détails du groupe avec la section Menu tabs"><figcaption><p><em>Illustration · anglais</em> — La sélection d'un groupe ouvre ses détails, y compris la section <strong>Menu tabs</strong>.</p></figcaption></figure>
