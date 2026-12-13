# Résolution des problèmes de contrôle d'accès et de permissions

Utilisez cette page lorsque des utilisateurs signalent des restrictions inattendues, telles que des documents manquants, des champs impossibles à modifier ou des actions refusées. Parcourez d'abord le tableau rapide, puis la liste de contrôle.

## Tableau rapide

| Ce que signale l'utilisateur | À vérifier en premier |
|---|---|
| « Je ne vois aucun document d'un type » | Le type de document est **Enabled** pour l'un des groupes de l'utilisateur et **List** et **View** ne sont pas sur **No Access** ([étape 3](#3-review-the-groups-access-permissions)) |
| « Je vois certains documents, mais pas d'autres » | Le périmètre **Owner** ou **Assignee** de **List**/**View**, et si le document est attribué à l'utilisateur ([étape 5](#5-check-document-assignments)) |
| « Je ne peux pas modifier un champ » | Le niveau du champ est **Read Only** ou **No Access** ([étape 4](#4-confirm-field-level-permissions)) |
| « Je ne peux pas approuver » | **First/Second Approval** est défini, et **Edit** et **View** sont également accordés ([Contrôle d'accès](access-control.md#approval-also-needs-edit)) |
| « Rien n'est restreint pour personne » | Le commutateur Groups & Permissions est désactivé, ou l'utilisateur est administrateur ([étape 1](#1-verify-that-groups-and-permissions-is-on)) |

<a id="1-verify-that-groups-and-permissions-is-on"></a>

## 1. Vérifier que Groups & Permissions est activé

Le Contrôle d'accès n'est appliqué que tant que le système de groupes est activé.

* Ouvrez **Paramètres → Organisation et accès → Groupes et autorisations**.
* Assurez-vous que le commutateur **Activate/de-activate Groups & Permissions** en haut est activé.
* S'il est désactivé, les autorisations de groupe ne sont pas appliquées. N'oubliez pas non plus que **les administrateurs de l'organisation contournent toujours le Contrôle d'accès** ; testez donc avec un utilisateur non administrateur.

## 2. Vérifier les affectations de groupe

* Sur **Paramètres → Organisation et accès → Groupes et autorisations**, sélectionnez le groupe dans le navigateur.
* Confirmez que l'utilisateur est membre du groupe attendu.
* Un utilisateur qui n'appartient à aucun groupe est limité aux documents qu'il a téléversés ou qui lui sont attribués. Si l'utilisateur appartient à plusieurs groupes, l'autorisation la plus élevée par action s'applique.

<a id="3-review-the-groups-access-permissions"></a>

## 3. Examiner les autorisations d'accès du groupe

L'accès est accordé par type de document et par action.

* Ouvrez le menu **⋮** du groupe et choisissez **Manage Access Control**.
* Vérifiez le type de document (par exemple Invoice ou Purchase Order) : son badge **Access** est-il sur **ENABLED** ? Les nouveaux types de documents démarrent à **Disabled** avec **No Access**.
* Vérifiez les actions **List**, **View**, **Edit**, **Delete**, **Mass Update**, **First Approval** et **Second Approval**.
* Vérifiez le périmètre de chaque action : **No Access**, **Everyone**, **Owner**, **Assignee** ou **Owner & Assignee**. Un périmètre **Owner** ou **Assignee** ne fonctionne que pour les documents que l'utilisateur a téléversés ou qui lui sont attribués.

<a id="4-confirm-field-level-permissions"></a>

## 4. Confirmer les autorisations au niveau des champs

* Dans le Contrôle d'accès du groupe, cliquez sur la ligne du type de document et ouvrez le panneau **Field Permissions**.
* Vérifiez si le champ est en **Read/Write**, **Read Only**, **Approval** ou **No Access**. Ajustez-le en fonction du rôle de l'utilisateur.

<a id="5-check-document-assignments"></a>

## 5. Vérifier les attributions de documents

Si une action est définie sur **Owner**, **Assignee** ou **Owner & Assignee**, les utilisateurs ne voient ou ne traitent que les documents qu'ils ont téléversés ou qui leur sont attribués, à eux ou à l'un de leurs groupes. Ouvrez le document en tant qu'administrateur et vérifiez ou modifiez l'attribution dans la vue détaillée du document. Voir [Activation des autorisations](activating-permissions.md#limiting-users-to-their-own-or-assigned-documents).

## 6. Comparer avec un utilisateur dont le fonctionnement est connu

Connectez-vous avec un utilisateur d'un groupe dont l'accès est confirmé et comparez les documents et les actions disponibles. Cela montre si le problème est propre à un utilisateur, à un groupe ou à toute l'organisation.

## 7. Modifier les autorisations avec prudence

Si des autorisations ont été modifiées récemment ou si des utilisateurs ont changé de groupe, vérifiez que les paramètres du Contrôle d'accès correspondent toujours à la nouvelle configuration des groupes.

{% hint style="warning" %}
N'expérimentez pas avec des autorisations étendues sur un groupe en production. Créez un groupe de test et un utilisateur de test pour essayer les modifications, ou utilisez une organisation de test, car un groupe aux autorisations étendues donne à ses membres l'accès à de vrais documents.
{% endhint %}

**Pourquoi puis-je lire sans pouvoir approuver ?** · [Connexions et accès](../../../../../practice/50-cases.md#set-4)
