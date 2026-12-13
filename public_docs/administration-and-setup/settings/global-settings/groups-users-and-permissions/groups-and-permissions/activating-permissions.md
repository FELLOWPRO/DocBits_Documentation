# Activation des autorisations

Le système d'autorisations basé sur les groupes s'active ou se désactive avec un seul commutateur, **Activate/de-activate Groups & Permissions**, en haut de **Paramètres → Organisation et accès → Groupes et autorisations**. Le commutateur agit en une fois sur tous les utilisateurs de l'organisation et est enregistré immédiatement ; décidez donc de le modifier en connaissance de cause.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Tutoriel Groupes et autorisations : définissez les rôles des utilisateurs, les droits d'accès et sécurisez votre espace de travail
{% endembed %}

| | Activé | Désactivé |
|---|---|---|
| Liste des groupes sur la page | Affichée ; vous pouvez créer des groupes et définir des autorisations | Non affichée |
| Accès des utilisateurs | Les utilisateurs non administrateurs n'obtiennent que ce que leurs groupes autorisent ; si un utilisateur appartient à plusieurs groupes, l'autorisation la plus élevée par action s'applique | Les autorisations de groupe ne sont pas appliquées ; tous les utilisateurs ont un accès complet |
| Administrateurs de l'organisation | Jamais restreints | Jamais restreints |

## Activation du système d'autorisations

<figure><img src="../../../../../.gitbook/assets/groups-and-permissions-toggle-on-20261207.png" alt="Page Groupes et autorisations avec le commutateur d'activation activé et la liste des groupes"><figcaption><p>Le commutateur d'activation en haut de la page est activé ; les groupes sont listés en dessous.</p></figcaption></figure>

* Lorsque le système d'autorisations est activé, les autorisations d'accès des utilisateurs et des groupes sont appliquées.
* Les utilisateurs n'ont accès qu'à ce que les autorisations de leurs groupes leur permettent explicitement.
* Les administrateurs gèrent les autorisations par groupe et veillent à ce que seules les personnes autorisées puissent consulter ou modifier les données.

<figure><img src="../../../../../.gitbook/assets/group-permission-matrix-20261207.png" alt="Page Contrôle d'accès d'un groupe avec Access, List, View, Edit, Delete, Mass Update et niveaux d'approbation par type de document"><figcaption><p>La matrice d'autorisations d'un groupe (voir <a href="access-control.md">Contrôle d'accès</a>).</p></figcaption></figure>

{% hint style="warning" %}
Avant d'activer le système dans une organisation en production, configurez d'abord les groupes et leurs autorisations et testez-les avec un utilisateur de test non administrateur. Un type de document qu'aucun groupe n'a activé n'est pas disponible pour les utilisateurs non administrateurs. Un utilisateur qui n'appartient à aucun groupe est limité, sur le tableau de bord, aux documents qu'il a téléversés ou qui lui sont attribués ; vérifiez donc que chaque utilisateur se trouve dans le bon groupe.
{% endhint %}

<a id="limiting-users-to-their-own-or-assigned-documents"></a>

## Limiter les utilisateurs à leurs documents ou aux documents qui leur sont attribués

Il n'existe pas d'interrupteur distinct pour cela. Dans le [Contrôle d'accès](access-control.md) du groupe, définissez le périmètre d'une action telle que **List** ou **View** sur **Owner**, **Assignee** ou **Owner & Assignee**. Les membres ne voient ou ne traitent alors que les documents qu'ils ont téléversés ou qui leur sont attribués, à eux ou à l'un de leurs groupes. Les documents que personne n'a attribués sont invisibles pour ces membres ; vérifiez donc votre processus d'attribution avant d'utiliser ces périmètres.

## Désactivation du système d'autorisations

* Lorsque le système d'autorisations est désactivé, les paramètres des groupes restent enregistrés mais ne sont pas appliqués, et tous les utilisateurs ont un accès complet.
* Cela peut être utile lorsqu'une collaboration ouverte est temporairement nécessaire.
* Le risque de fuite de données ou d'accès non autorisé augmente, car les utilisateurs peuvent ouvrir des informations sensibles qu'ils ne sont pas autorisés à voir.

L'activation ou la désactivation du système d'autorisations est une décision importante, fondée sur vos exigences de sécurité et sur le fonctionnement de votre organisation. Là où la confidentialité et le contrôle d'accès sont essentiels, laissez le système activé. Ne le désactivez que temporairement et avec prudence.

## Pages associées

* [Contrôle d'accès](access-control.md) pour la matrice d'autorisations.
* [Dépannage](troubleshooting.md) si des utilisateurs ne voient pas des documents ou des actions.

**Comment activer les droits de groupe ?** · [Exploitation et transmission](../../../../../practice/50-cases.md#set-9)
