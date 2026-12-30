# Écran de Correspondance des Bons de Commande

[Vérifier une facture en 5 minutes](../../../practice/invoice-check.md) · [Diagnostic par symptôme](../../../practice/diagnosis.md) · [Statut des documents](../dashboard/document-status.md)

**Écart sur la commande** · Vérifiez numéro, fournisseur et unité. Sur 118 EUR, si 50 EUR sont rapprochés, il reste 68 EUR. [Consultant senior · écart sur un bon de commande](../../../practice/50-cases.md#chat-4)

Utilisez **PO Matching** pour comparer les lignes de bon de commande chargées pour un document avec les lignes de facture extraites. Les données du bon de commande peuvent provenir d’une intégration ERP ou d’un autre import configuré. L’écran affiche le document à côté des deux tableaux afin que vous puissiez vérifier les montants, les quantités, les prix et les écarts avant d’enregistrer ou d’exporter.

## Rapprocher les lignes de facture d’un bon de commande

Le parcours commence par un numéro de bon de commande reconnu et trois lignes de facture rapprochées. Il présente ensuite la recherche manuelle comme exception, une connexion volontairement erronée, un rapprochement partiel, le rapprochement automatique et l’enregistrement. Vérifiez le résultat après rechargement ; enregistrer un rapprochement n’approuve ni n’exporte la facture en soi.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/fr.mp4" %}

[Regarder la vidéo avec les sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/fr.html)

{% hint style="info" %}
La vidéo utilise des données de test synthétiques avec trois lignes de facture extraites et leur bon de commande. Le papier, les boîtes d’archives et la livraison totalisent 118 EUR net. Le rapprochement complet affiche 118 EUR rapprochés et aucun montant en suspens.
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-fr.png" alt="Rapprochement complet : les trois lignes de facture sont liées, avec 118 EUR rapprochés et 0 EUR en suspens."><figcaption><p>Rapprochement complet : les trois lignes de facture sont liées, avec 118 EUR rapprochés et 0 EUR en suspens.</p></figcaption></figure>

## Rechercher et inspecter un bon de commande

1. Ouvrez la facture dans **PO Matching**. Lorsque son numéro de bon de commande est reconnu, DocBits charge la commande correspondante. Utilisez la recherche manuelle lorsque le numéro est absent ou que vous devez examiner une autre commande.
2. Sélectionnez l’icône de filtre à côté de la zone de recherche pour **Keyword**, **Supplier**, **Status**, **Order Status**, les dates, la plage de montants, le tri et le nombre d’enregistrements affichés. Sélectionnez **More** pour des critères supplémentaires. Sélectionnez **Apply** pour lancer la recherche ou **Clear** pour réinitialiser les filtres.
3. Sélectionnez un numéro de bon de commande au-dessus du tableau pour inspecter ses lignes. L’icône de rafraîchissement à côté du numéro recharge les données de cette commande. Un rechargement peut dépendre de l’intégration configurée.
4. Comparez chaque ligne de bon de commande avec la facture et son tableau extrait. Le **+** ouvre les détails de rapprochement existants ; il ne lie pas lui-même la ligne à la facture.

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-fr.png" alt="La recherche manuelle affiche les trois lignes du bon de commande de test. Utilisez les filtres si nécessaire ; un numéro de commande reconnu ne nécessite pas une seconde recherche."><figcaption><p>La recherche manuelle affiche les trois lignes du bon de commande de test. Utilisez les filtres si nécessaire ; un numéro de commande reconnu ne nécessite pas une seconde recherche.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-fr.png" alt="Rapprochement partiel : le papier représente 50 EUR rapprochés ; 68 EUR restent en suspens. Un rapprochement partiel ne signifie pas un seuil fixe de cinquante pour cent."><figcaption><p>Rapprochement partiel : le papier représente 50 EUR rapprochés ; 68 EUR restent en suspens. Un rapprochement partiel ne signifie pas un seuil fixe de cinquante pour cent.</p></figcaption></figure>

## Rapprocher les lignes et vérifier le résultat

Lorsque les deux tableaux contiennent des lignes, connectez une ligne de facture à la ligne de bon de commande correspondante en la faisant glisser, ou utilisez les actions de rapprochement du menu contextuel de la ligne. **Auto Match** tente de connecter les lignes éligibles selon les règles de votre organisation. Vérifiez le résultat avant d’enregistrer : un numéro d’article identique ne prouve pas à lui seul que la quantité, le prix ou les conditions de livraison concordent. Voir [Outils de Correspondance des Bons de Commande](purchase-order-matching-tools.md) pour la barre d’outils, les contrôles de colonne et les actions manuelles, et [Raccourcis clavier](keyboard-shortcuts.md) pour les actions au clavier.

Si un document n’est pas rapproché, lisez la raison affichée au-dessus de la zone du bon de commande. Il peut indiquer que le numéro de bon de commande est absent, que la commande est introuvable, que ses lignes sont indisponibles ou que la facture ne comporte aucune ligne extraite. Corrigez le document ou la configuration indiqués par cette raison. Un administrateur peut examiner les [règles de rapprochement](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) et l’[extraction de tableaux](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) lorsqu’aucune ligne de facture n’apparaît.

Messages courants et étapes suivantes :

| Ce que vous voyez | Ce qu’il faut vérifier |
| --- | --- |
| Aucun numéro de bon de commande | Saisissez ou corrigez le numéro de bon de commande sur le document, puis enregistrez. |
| Aucun bon de commande trouvé | Vérifiez le numéro et si la commande a été importée dans cette organisation. |
| La commande a été trouvée mais n’est pas connectée | Essayez **Auto Match**, ou connectez les lignes manuellement après avoir vérifié les deux tableaux. |
| Aucune ligne de commande ne correspond | Comparez les valeurs de la facture avec la commande et consultez l’historique de rapprochement. |
| Aucune ligne de facture | Vérifiez l’[extraction de tableaux](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) avant de tenter le rapprochement. |
| Aucune ligne de commande ouverte | Vérifiez les [statuts des lignes consommées](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) et les statuts exclus. |

{% hint style="warning" %}
L’enregistrement peut relancer le rapprochement après un numéro de bon de commande modifié ou nouvellement détecté. Vérifiez le résultat affiché après l’enregistrement. Si un rapprochement ne peut pas être enregistré, lisez l’erreur affichée à l’écran et demandez à un administrateur de vérifier les [règles de transformation](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md) et les [règles de rapprochement](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md).
{% endhint %}

Utilisez **Matching history** (icône horloge, là où vos autorisations le permettent) pour examiner comment un rapprochement précédent a été décidé. Il s’agit d’une vue en lecture seule. Vous pouvez consulter les règles exécutées et la raison pour laquelle un candidat n’a pas été rapproché ; ouvrir l’historique n’exporte pas le document.

### Plusieurs lignes pour un même rapprochement

Une même ligne de facture peut correspondre à plusieurs lignes de commande, ou l’inverse, lorsque vos règles de rapprochement le permettent. Ouvrez les détails **+** d’une ligne pour examiner un éventuel rapprochement multiple. Vérifiez la quantité et le prix combinés, pas une seule ligne. Un panneau de détails vide signifie qu’il n’y a pas de rapprochement multiple à examiner. Voir [Outils de Correspondance des Bons de Commande](purchase-order-matching-tools.md) pour modifier les connexions.

### Quantités, écarts et remises

Selon la configuration, le rapprochement peut comparer la quantité commandée, reçue ou restant à livrer, ainsi que le prix unitaire, le numéro d’article et d’autres champs mappés. Un écart peut être accepté si le type de document dispose d’une tolérance configurée. Vérifiez l’écart affiché avant de l’accepter. Les [paramètres de tolérance](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) et le [guide des remises](../review-quote-details/discounts.md) expliquent ces cas.

La zone des totaux, lorsqu’elle est disponible, aide à rapprocher le montant net de la facture avec les lignes rapprochées et les frais. S’il reste un **Unsettled amount**, examinez les valeurs individuelles des lignes et tout [élément de coût](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md) avant l’export.

## Vérifier les totaux et enregistrer

Contrôlez l’aperçu de la facture à droite et comparez les totaux des lignes et les éventuels frais. Pour une explication complète des actions de la barre d’outils supérieure, voir [Outils de Correspondance des Bons de Commande](purchase-order-matching-tools.md). Sélectionnez **Save** après avoir modifié les rapprochements. Ne sélectionnez **Export** qu’après avoir vérifié le document et le résultat du rapprochement ; la flèche à côté de Export affiche d’autres choix d’export configurés. Votre organisation peut proposer des actions d’export différentes.

La barre d’outils de l’aperçu vous permet de passer d’une page à l’autre du document, de zoomer, de télécharger l’original et d’ouvrir une vue agrandie. Utilisez-la pour vérifier que le numéro de bon de commande et les valeurs des lignes figurent réellement sur la facture. Si vous quittez la page avec des modifications de rapprochement non enregistrées, elles peuvent être perdues.

Les comparaisons et les valeurs de tolérance disponibles dépendent des paramètres de votre type de document. Consultez [Règles de rapprochement PO Matching](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md), [Paramètres de tolérance](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md), [Statuts désactivés](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) et [Statut des lignes de bon de commande consommées](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) pour les paramètres administrateur. Pour les lignes plusieurs-à-un, voir [Remises](../review-quote-details/discounts.md) et les [Outils de rapprochement](purchase-order-matching-tools.md).
