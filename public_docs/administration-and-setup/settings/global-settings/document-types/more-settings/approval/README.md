# Approbation et rejet

Utilisez l’approbation lorsqu’un document doit être contrôlé et libéré par une personne responsable avant son exportation, par exemple une facture qui nécessite la validation du responsable budgétaire. Lorsque l’approbation est activée, un document validé attend une décision d’approbation au lieu de passer directement à l’exportation. Un réviseur peut l’approuver, le rejeter en indiquant un motif ou, avec une seconde étape d’approbation, le transmettre à un second réviseur indépendant.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/fr.mp4" %}
Configurer et tester les approbations de factures
{% endembed %}

[Regarder avec sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/fr.html)

## Avant de commencer

* Décidez quel type de document nécessite une approbation. Tous les paramètres d’approbation s’appliquent à un type de document à la fois.
* Décidez qui approuve. Un interrupteur seul n’attribue personne : les réviseurs doivent appartenir à un groupe disposant de l’autorisation d’approbation pour l’étape sur laquelle ils travaillent, et le document doit leur être attribué. Voir [Groupes, utilisateurs et autorisations](../../../groups-users-and-permissions/README.md).
* Décidez si vous avez besoin d’une seconde révision indépendante.

## Activer l’approbation

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez l’icône d’engrenage sur la carte du type de document pour ouvrir **Plus de paramètres**, puis développez **Approbation et rejet**. Les modifications sont enregistrées dès que vous changez un interrupteur ; rechargez la page pour vérifier ce qui a été enregistré.

| Paramètre | Effet |
| --- | --- |
| Approuver avant l’exportation | Exige une décision d’approbation avant que le document passe à l’exportation. |
| Approuver avant l’exportation V2 | Utilise le nouvel écran d’approbation. Avec V2 activé, l’écran **Prêt pour l’approbation** affiche un formulaire d’approbation reconstruit qui peut restreindre les champs pour l’approbateur. Laissez V2 désactivé pour conserver l’ancien écran d’approbation. Voir [Statut du document](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md) pour savoir où un document attend l’approbation. |
| Deuxième approbation | Ajoute une seconde étape d’approbation au processus configuré. |
| [Historique de l’approbation](approval-history.md) | Indique qui a approuvé ou rejeté le document, quand et avec quelle note, dans l’écran d’approbation et dans la validation des champs. |
| [Cachet d’approbation](approval-stamp.md) | Place sur le document, lors de son approbation, un cachet avec le nom de l’approbateur et la date. |

Les formulaires que voient les réviseurs se conçoivent dans la même carte ; voir [Concevoir les formulaires d’approbation](#concevoir-les-formulaires-dapprobation) ci-dessous.

{% hint style="warning" %}
L’activation de l’approbation modifie le parcours de chaque nouveau document de ce type. Les documents attendent une décision jusqu’à ce qu’un réviseur autorisé agisse ; vérifiez donc d’abord les réviseurs et les autorisations. L’historique d’approbation seul ne prouve pas qu’un document est arrivé dans l’ERP.
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/dbdc562-569-approval-panel-native-fr-20261103.png" alt="Paramètres d’approbation enregistrés dans la carte Approbation et rejet d’un type de document"><figcaption><p>Paramètres d’approbation d’un type de document.</p></figcaption></figure>

## Vérifier le processus avec des documents de test

Avant d’utiliser le processus sur des documents réels, faites passer un document de test par chaque étape :

1. Donnez au premier et au second réviseur des groupes distincts avec l’autorisation de leur étape, et attribuez-leur le document.
2. En tant que premier réviseur, contrôlez le document, ajoutez une note et approuvez. Le document doit encore attendre la seconde approbation, et ce compte ne doit pas pouvoir effectuer la seconde étape.
3. Attribuez le document en attente au second réviseur, contrôlez-le et approuvez-le avec une note distincte.
4. Ouvrez l’historique d’approbation et vérifiez les deux réviseurs, les heures et les notes.
5. Rejetez un autre document de test en indiquant un motif et vérifiez cette décision après rechargement. Première approbation, seconde approbation en attente et rejet sont des résultats différents, et les valeurs de la facture doivent rester inchangées après chaque décision.

## Concevoir les formulaires d’approbation

Chaque étape d’approbation affiche son propre formulaire au réviseur. Concevez le formulaire avant d’activer l’étape, afin que le réviseur voie les bons champs dans le bon ordre.

Lorsque **Approuver avant l’exportation** est activé, le panneau affiche un lien à côté de chaque étape d’approbation. Sélectionnez le lien pour ouvrir le générateur de formulaire correspondant :

| Lien dans le panneau | À côté de | Formulaire que voit le réviseur |
| --- | --- | --- |
| **DESIGN APPROVAL FORM** | **Approuver avant l’exportation** | Le formulaire d’approbation standard d’un document en attente d’approbation. |
| **DESIGN APPROVAL FORM V2** | **Approuver avant l’exportation V2** | Le formulaire d’approbation du nouvel écran d’approbation. |
| **DESIGN SECOND APPROVAL FORM** | **Deuxième approbation** | Le formulaire de la seconde étape d’approbation. |
| **DESIGN IN REVIEW FORM** | sa propre ligne, affichée tant que **Approuver avant l’exportation** est activé | Le formulaire qu’un réviseur utilise pendant le contrôle d’un document en révision. |
| **DESIGN REJECT FORM** | sa propre ligne | Le formulaire qu’un réviseur utilise pour rejeter un document et consigner un motif. |

Un lien n’apparaît que lorsque l’étape correspondante est activée. La ligne **Design In Review Form** est affichée tant que **Approuver avant l’exportation** est activé ; la ligne **Design Reject Form** est toujours disponible dans le panneau.

La sélection d’un lien ouvre le **générateur de formulaire** pour ce formulaire. C’est le même générateur que celui des mises en page de documents : la barre supérieure commence par le sélecteur de langue-origine (ici **DEFAULT**), suivi d’un badge coloré qui nomme le formulaire modifié — **Approval**, **Review** ou **Reject**. Le panneau de gauche comporte trois onglets :

- **Settings** (icône d’engrenage) — contrôle le comportement du formulaire : **Show Tab Index** et **Auto generate tab index** pour l’ordre de tabulation, **Disable Extraction** et le **Validation time spent counter**.
- **Elements** — développez **GROUPS**, **FIELDS** et **FORM ELEMENTS** et faites glisser ce dont vous avez besoin sur le canevas. **Fields** contient les champs du document ; **Form Elements** contient les contrôles que vous placez sur le formulaire, tels que **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** et **Button**, ainsi que les contrôles d’approbateur **Document Approver** et **Second Approver**.
- **Properties** — sélectionnez un élément sur le canevas pour modifier son libellé, sa taille, sa couleur et d’autres paramètres.

La barre supérieure propose aussi **Use default template** pour annuler vos modifications, **Edit JSON** pour travailler directement sur la définition du formulaire, et **Save**. L’enregistrement stocke le formulaire pour cette étape et ce type de document uniquement ; le formulaire d’approbation, le formulaire de révision et le formulaire de rejet sont donc séparés, et aucun ne modifie la mise en page du document.

Voir [Naviguer dans le Layout Builder](../../layout-manager/navigating-the-layout-manager.md) pour une présentation des panneaux et [Enregistrer et appliquer les modifications](../../layout-manager/save-and-apply-changes.md) pour ce que fait l’enregistrement.

## Pages associées

- [Groupes, utilisateurs et autorisations](../../../groups-users-and-permissions/README.md)
- [Historique de l’approbation](approval-history.md)
- [Cachet d’approbation](approval-stamp.md)

**Qui donne la deuxième approbation ?** · [Approbation et workflow](../../../../../../practice/50-cases.md#set-5)
