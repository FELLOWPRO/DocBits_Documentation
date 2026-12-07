# Modification des détails de l'utilisateur

Utilisez cette page pour modifier les données ou les droits d'un utilisateur, désactiver un compte lorsqu'une personne quitte l'entreprise, ou supprimer définitivement un utilisateur. Vous avez besoin de droits d'administrateur. Ouvrez **Paramètres → Organisation et accès → Utilisateurs**.

<figure><img src="../../../../../.gitbook/assets/prior-u001-fr.png" alt="Liste des utilisateurs dans les paramètres avec les colonnes Nom, E-mail, Dernière connexion, Administrateur, Administrateur système et Actif"><figcaption><p>Paramètres → Organisation et accès → Utilisateurs. Cliquez sur une ligne pour ouvrir l'utilisateur, ou utilisez le menu Actions de la ligne.</p></figcaption></figure>

## Modifier un utilisateur

1. Ouvrez **Paramètres → Organisation et accès → Utilisateurs**.
2. Trouvez l'utilisateur (utilisez la barre de **Recherche**, qui recherche le nom et l'adresse e-mail, si la liste est longue) et choisissez **Modifier** dans le menu de la ligne, ou cliquez sur la ligne et utilisez **Modifier** sur la page de détail.
3. Modifiez les champs dans la boîte de dialogue **Edit User** :

   | Champ | Fonction |
   |---|---|
   | **Prénom**, **Nom** | Le nom de l'utilisateur tel qu'il apparaît dans DocBits. Le nom est obligatoire. |
   | **E-mail** | En lecture seule. L'adresse e-mail ne peut pas être modifiée. |
   | **Mot de passe** et **Confirmer le mot de passe** | Facultatifs. Ne les remplissez que si vous souhaitez définir un nouveau mot de passe pour l'utilisateur. Le mot de passe doit comporter au moins 8 caractères avec une minuscule, une majuscule, un chiffre et un caractère spécial ; la boîte de dialogue indique quelles règles sont respectées et avertit si les deux saisies ne correspondent pas. Un nouveau mot de passe défini ici met fin aux sessions en cours de l'utilisateur. |
   | **Account Active** | Désactivez-le pour empêcher l'utilisateur de se connecter sans supprimer le compte. |
   | **Administrateur** | Accorde des droits d'administrateur : accès à tous les paramètres et à la gestion des utilisateurs. Cocher **Administrateur système** le définit automatiquement. |
   | **Administrateur système** | L'unique compte que DocBits utilise pour les actions automatiques. Si l'organisation en a déjà un, DocBits refuse un second. Vous ne pouvez pas modifier cela pour votre propre compte. Voir [Privilèges d'administration](admin-privileges.md#admin-vs-system-admin). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-fr.png" alt="Boîte de dialogue Edit User avec nom, e-mail, mot de passe, Account Active et champs de rôle"><figcaption><p>La boîte de dialogue Edit User.</p></figcaption></figure>

4. Cliquez sur **Enregistrer**.

Un changement de rôle prend effet pour ce que l'utilisateur peut faire dans les paramètres. Si vous accordez ou retirez des droits d'**Administrateur**, vérifiez ensuite que l'utilisateur peut toujours effectuer son travail. Les documents que l'utilisateur voit sont contrôlés séparément par [Groupes et autorisations](../groups-and-permissions/README.md).

## La page de détail de l'utilisateur

Cliquez sur une ligne pour ouvrir la page de détail. Elle affiche le nom, un badge **Actif** ou **Inactif**, l'adresse e-mail et la dernière connexion, et propose les boutons **Resend set-password email**, **Modifier** et **Delete User**. En dessous, des cartes présentent les informations du compte (date de création, société, rôle, si l'utilisateur est Admin ou System Admin), les groupes et sous-organisations auxquels l'utilisateur appartient, et l'activité récente (dernière connexion, auteur de la dernière modification du compte, historique des connexions).

**Resend set-password email** envoie un nouveau lien après confirmation. Le lien est valable 24 heures ; un lien précédent reste valable. DocBits autorise un e-mail par utilisateur et par minute, et n'en envoie pas pour les comptes désactivés.

## Désactiver un utilisateur plutôt que le supprimer

Lorsqu'une personne quitte l'entreprise ou est absente pour une longue durée, désactivez **Account Active**. L'utilisateur ne peut plus se connecter, et le compte reste dans la liste (affiché avec la case **Actif** décochée), de sorte que vous pouvez le réactiver plus tard. Les appartenances aux sous-organisations sont conservées. Privilégiez cette option à la suppression.

## Supprimer un utilisateur

La suppression est définitive et retire l'utilisateur de votre organisation et de toutes ses sous-organisations. Vous ne pouvez pas supprimer votre propre compte. DocBits vous avertit : *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Avant de supprimer, vérifiez quelles tâches ou quels documents sont attribués à l'utilisateur et transférez-les à un collègue, afin que rien ne reste inachevé.
2. Choisissez **Supprimer** dans le menu de la ligne de l'utilisateur (ou **Delete User** sur la page de détail).
3. Confirmez avec **Delete User**.
