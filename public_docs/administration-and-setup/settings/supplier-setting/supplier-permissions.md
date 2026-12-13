# Autorisations fournisseur

Les groupes de fournisseurs et l'association de vos utilisateurs à ces groupes déterminent lesquels de vos employés peuvent accéder à quels fournisseurs et les gérer. Configurez-les avant d'inviter des fournisseurs, afin que chaque fournisseur soit traité dès le départ par les bonnes personnes.

Les deux pages se trouvent dans **Paramètres → Supplier Settings** : **Supplier Group** et **User and Supplier Group Mapping**. Seuls les administrateurs peuvent les modifier.

## Groupe de fournisseurs

<figure><img src="../../../.gitbook/assets/prior-t015-fr.png" alt="Liste des groupes fournisseur avec les noms masqués."><figcaption><p>Liste des groupes fournisseur avec les noms masqués.</p></figcaption></figure>

Les groupes de fournisseurs catégorisent les fournisseurs, par exemple par type, région ou rôle. Un groupe est décrit par deux noms :

| Champ | Signification |
| --- | --- |
| **Group API Name** | Le nom technique utilisé par les intégrations. |
| **Group Name** | Le nom d'affichage montré aux utilisateurs. |

* Cliquez sur **+ Nouveau** pour créer un groupe.
* Utilisez le menu à trois points sur chaque ligne pour modifier ou supprimer un groupe.

{% hint style="warning" %}
Le **Group API Name** est utilisé par les intégrations. Vérifiez où un groupe est utilisé avant de le renommer ou de le supprimer.
{% endhint %}

## Mappage des utilisateurs et des groupes de fournisseurs

<figure><img src="../../../.gitbook/assets/prior-t016-fr.png" alt="Association des utilisateurs aux groupes fournisseur."><figcaption><p>Association des utilisateurs aux groupes fournisseur.</p></figcaption></figure>

Le mappage attribue vos utilisateurs à des groupes de fournisseurs. Il détermine quels employés peuvent accéder à quels ensembles de fournisseurs et les gérer. Par exemple, un responsable des achats peut être associé à tous les groupes de fournisseurs, tandis qu'un chef de projet n'est associé qu'aux groupes de fournisseurs qui relèvent de ses projets.

Chaque groupe est présenté sous la forme d'une section extensible répertoriant ses utilisateurs attribués avec un décompte des membres.

* Cliquez sur **+ Nouveau** dans un groupe pour ajouter un mappage d'utilisateur.
* Utilisez le menu à trois points pour supprimer un mappage.

Si un utilisateur ne voit pas les fournisseurs dont il est responsable, vérifiez qu'il est associé au groupe de fournisseurs correspondant.

**Guides associés** · [Paramètres du Fournisseur](README.md)
