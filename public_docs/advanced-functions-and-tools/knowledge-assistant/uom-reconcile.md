# Faire expliquer les écarts d'unité de mesure dans le chat

Si la quantité, l'unité ou le prix d'une facture ne concorde pas avec la commande, la réception de marchandises ou le connaissement, Company Brain peut vous dire **pourquoi**. Vous posez une question sur une seule facture. L'assistant compare ligne par ligne la facture, la commande, la réception de marchandises et le connaissement, convertit tout dans une unité de base et indique le facteur de conversion et son origine. Sans cette fonction, vous devriez contrôler vous-même deux ou trois endroits.

{% hint style="info" %}
Cette fonction est facultative et **désactivée par défaut**. Un administrateur l'active par organisation (voir [Configurer le rapprochement des unités de mesure](uom-reconcile-setup.md)). Si l'assistant ne compare pas les documents, demandez à votre administrateur si **Unit of measure reconcile** est activé.
{% endhint %}

{% hint style="info" %}
Les exemples de cette page utilisent des **documents de démonstration inventés**. Les valeurs ont été recalculées dans les tests automatisés de la fonction. Le comportement de la fonction avec vos documents et dans votre environnement n'est pas couvert par cette page.
{% endhint %}

## Ce que vous obtenez

Pour une facture, l'assistant compare, pour chaque ligne de facture, la **quantité, l'unité, le prix par unité et le total** dans ces documents :

1. **Facture**
2. **Commande**
3. **Réception de marchandises**
4. **Connaissement**

Il convertit chaque document dans une **unité de base** et indique le **facteur de conversion** avec sa **source**. Il indique aussi la **tolérance** appliquée et les **ID de documents** utilisés comme sources.

L'assistant peut signaler ces types d'écart :

| Écart | Signification |
| --- | --- |
| Unité | Les documents utilisent des unités différentes, par exemple des cartons au lieu de pièces. |
| Taille de conditionnement | La même unité contient une quantité différente, par exemple un carton de 40 lb sur la commande et un carton de 50 lb à la livraison. |
| Quantité | La quantité diffère après conversion, en dehors de la tolérance. |
| Prix par unité | Le prix par unité de base diffère en dehors de la tolérance. Un prix par carton différent avec le même prix par unité de base n'est **pas** un écart de prix. |
| Montant | Le total diffère alors que la quantité et le prix par unité concordent. |
| Conflit de facteur | Le facteur enregistré pour l'article contredit le tableau standard, par exemple un gallon britannique au lieu du gallon américain. Rien n'est comparé avec ce facteur, et l'assistant le dit. |

Lorsque DocBits les possède, la réponse contient aussi :

* le **motif de rapprochement** que DocBits a consigné pour la ligne dans le rapprochement avec la commande, ou « not logged » s'il n'y en a pas,
* l'**historique de livraison** du fournisseur pour l'article, afin qu'un changement de taille de conditionnement devienne visible.

## Comment poser la question

1. Ouvrez **Company Brain** → **Chat**.
2. Choisissez l'agent **Smart Reasoning** sous le champ de saisie. Voir [Choisir le bon agent](choose-the-right-agent.md).
3. Posez une question sur une facture et indiquez le **numéro de facture**, le **nom de fichier** ou l'**ID du document**.

Exemples de questions :

* « Pourquoi les quantités de la facture FB-INV-1001B ne concordent-elles pas ? »
* « Pourquoi la facture FB-INV-1002 ne correspond-elle pas à la réception de marchandises ? »
* « La facture FB-INV-1007B a échoué. Le fournisseur a-t-il modifié la taille des cartons par rapport aux livraisons précédentes ? »
* « Pourquoi le prix de la facture FB-INV-1008 a-t-il été signalé ? »

L'assistant a besoin d'**une seule facture**. Si plusieurs factures correspondent à votre indication, il les liste et demande laquelle vous voulez dire. Cette fonction ne répond pas à une question portant sur de nombreuses factures à la fois. Voir [Limites](#limites).

## Comment lire la réponse

Une réponse comporte toujours les mêmes éléments. La formulation varie d'un cas à l'autre.

* **Documents par ligne.** Quantité, unité, prix par unité et total de chaque document, avec l'ID du document.
* **Unité de base et facteur.** Chaque quantité est affichée convertie dans l'unité de base. L'assistant indique le facteur et sa source (voir [D'où vient le facteur](#dou-vient-le-facteur)).
* **Type d'écart.** Un ou plusieurs des types du tableau ci-dessus, ou aucun écart.
* **Tolérance.** La valeur, qu'il s'agisse d'un pourcentage ou d'une valeur absolue, et son origine.
* **Verdict.** Pour chaque ligne : aucun écart, dans la tolérance (seules les unités diffèrent, ou le reste est un arrondi), écart, ou non vérifiable.
* **Sources.** Les ID des documents que l'assistant a utilisés.

### D'où vient le facteur

| Source | Signification |
| --- | --- |
| Fiche article | L'unité de base et le facteur enregistrés pour l'article sur la ligne de commande. |
| Connaissement | Déduit du connaissement, par exemple la quantité nette par pièce. L'assistant le marque comme **déduit**. |
| Réception de marchandises | Déduit de la réception de marchandises. L'assistant le marque comme **déduit**. |
| Conversion standard | Un tableau fixe pour le poids (lb, kg, oz, g) et le volume (gal, l, ml). |

L'ordre dans lequel l'assistant fait confiance aux sources :

* Pour la **ligne de commande** : fiche article, puis tableau standard, puis livraison.
* Pour la **facture, la réception de marchandises et le connaissement** : connaissement, puis fiche article, puis tableau standard.

Un facteur déduit **uniquement de la réception de marchandises** ne peut pas confirmer cette même réception. L'assistant indique alors **« not verifiable »** pour cette comparaison et ne la déclare pas correcte. Si aucun facteur n'est connu, vous voyez **« factor not determinable »**. L'assistant ne devine jamais un facteur.

### Tolérance

L'assistant lit les tolérances dans DocBits, de la même manière que le rapprochement avec la commande :

* **Quantité et prix unitaire :** la tolérance de l'article, sinon le paramètre du type de document **INVOICE**. Le paramètre du type de document ne compte que si la tolérance y est activée.
* **Total :** la tolérance sur le total du type de document INVOICE, sinon les paramètres d'arrondi de l'organisation.

Si votre organisation n'a configuré aucun de ces éléments, l'assistant applique une **valeur standard** de 0,1 pour cent pour la quantité et le prix unitaire et de 2,00 pour le total, et la marque comme **« Standard »** dans la réponse. La réponse indique la valeur, son unité et sa source.

## Exemples

Les valeurs proviennent de documents de démonstration inventés. Tous les montants sont en USD.

### Exemple 1 : taille de conditionnement, carton de 40 lb contre carton de 50 lb

Facture FB-INV-1001B : 80 cartons (CS) à 97,50. Commande FB-PO-1001B : 100 CS à 78,00. La fiche article indique 1 CS = 40 lb. Le fournisseur a expédié des cartons de 50 lb.

| Document | Quantité | Prix par unité | Total | Facteur | Quantité de base |
| --- | ---: | ---: | ---: | --- | ---: |
| Facture FB-INV-1001B | 80 CS | 97,50 | 7 800,00 | 50 lb par CS, connaissement (déduit) | 4 000 lb |
| Commande FB-PO-1001B | 100 CS | 78,00 | 7 800,00 | 40 lb par CS, fiche article | 4 000 lb |
| Réception de marchandises FB-GR-1001B | 4 000 lb | | | unité de base | 4 000 lb |
| Connaissement FB-BOL-1001B | 80 cartons, net 4 000 lb | | | | 4 000 lb |

* Types d'écart : **Unité** et **Taille de conditionnement** (« 40 lb dans la fiche article, 50 lb selon le connaissement »).
* Le prix par lb est de 1,95 sur la facture et sur la commande. Ce n'est **pas un écart de prix**.
* L'assistant montre aussi ce que donnerait le facteur de la fiche article : 80 x 40 lb = 3 200 lb.
* Verdict : **écart** (taille de conditionnement).

### Exemple 2 : cartons contre pièces, facteur uniquement issu de la réception de marchandises

Facture FB-INV-1002 : 50 CS à 42,00, total 2 100,00. La réception de marchandises FB-GR-1002 enregistre 300 pièces (EA). Le connaissement indique 50 cartons. Aucun facteur n'est enregistré dans la fiche article.

* L'assistant déduit 1 CS = 6 EA de la livraison et le marque comme **déduit** : 50 CS = 300 EA, 42,00 par CS = 7,00 par EA.
* Type d'écart : **Unité**.
* Comme le facteur provient uniquement de la réception de marchandises, il ne peut pas la confirmer. Le verdict est **non vérifiable**.
* Un administrateur peut renseigner l'unité de base et le facteur dans la fiche article, afin que le facteur n'ait pas à être déduit de la livraison. Voir [Configurer le rapprochement des unités de mesure](uom-reconcile-setup.md).

### Exemple 3 : kilogramme contre livre, arrondi

Facture FB-INV-1003 : 1 200 kg à 5,80, total 6 960,00. Commande FB-PO-1003 : 2 646 lb à 2,63, total 6 958,98. Réception de marchandises FB-GR-1003 : 2 645 lb.

* Source du facteur : **conversion standard** (non déduit). 1 200 kg = 2 645,55 lb.
* Prix par lb : 2,63 sur la facture (5,80 par kg) et 2,63 sur la commande.
* Le total diffère de 1,02. Avec la tolérance standard de 2,00, cela reste dans la tolérance.
* Type d'écart : **Unité**. Verdict : **dans la tolérance**. Les comparaisons de quantité sont elles aussi toutes dans la tolérance.

### Exemple 4 : le fournisseur a changé la taille de conditionnement

Facture FB-INV-1007B : 120 cartons (CTN) à 60,00. Commande : 100 CTN à 72,00, fiche article 1 CTN = 30 lb. Réception de marchandises FB-GR-1007B : 3 000 lb. Une livraison antérieure du même fournisseur, FB-GR-1007A, comportait des cartons de 30 lb.

* Le prix par lb est de 2,40 sur la facture et sur la commande.
* Types d'écart : **Unité** et **Taille de conditionnement**.
* À partir de l'historique de livraison, l'assistant ajoute : « livraison antérieure FB-GR-1007A : 1 CTN = 30 lb, maintenant 25 lb ».
* Verdict : **écart** (taille de conditionnement). Le poids et le prix par lb sont identiques ; seule la taille du carton a changé.

## Ce que signifient « not logged » et « not verifiable »

* **not logged :** DocBits n'a aucune entrée pour le motif du rapprochement avec la commande pour cette ligne. L'assistant ne devine pas de motif.
* **not verifiable :** un document n'a pas pu être converti ou comparé, par exemple parce que le facteur provient uniquement de la même réception de marchandises, que la devise diffère ou qu'un facteur manque. Cela ne signifie **pas** que la ligne est correcte.

## Pourquoi « no invoice found » apparaît

Vous ne voyez que les factures de **votre propre vue**. Si votre utilisateur travaille dans une sous-organisation, les factures des autres sous-organisations ne sont **pas trouvées**. L'assistant répond alors qu'il n'a trouvé aucune facture et n'indique pas si la facture existe ailleurs. Si vous pensez que la facture existe, vérifiez le numéro de facture et demandez à votre administrateur dans quelle organisation vous travaillez.

## Limites

* **Lecture, pas modification.** L'assistant explique. Il ne modifie ni facteurs de conversion, ni unités, ni documents. Une proposition de correction ne fait pas partie de cette fonction.
* **Une facture par question.** La fonction s'applique aux factures. Pour d'autres types de documents, elle ne trouve pas de point de départ.
* **Au maximum 50 lignes de facture et 5 commandes par question.** Si une facture en contient davantage, la réponse l'indique (« gaps ») et ne compare que les premières.
* **Les livraisons partielles, les factures partielles et les avoirs ne sont pas évalués comme un écart.** Une quantité inférieure à la commande ou à la livraison n'est pas signalée comme un écart. Les lignes à quantité ou montant négatif (avoir, annulation) ne sont pas comparées.
* **Devise.** La devise de la facture est comparée à celle de la commande. Si elle diffère ou est inconnue, le prix et le total ne sont **pas comparables**.
* **Aucun chiffre n'est deviné.** Un nombre qui peut être lu de deux manières, comme « 12,500 », n'est pas comparé.
* **Les données doivent exister dans DocBits.** La commande, la réception de marchandises et le connaissement doivent être disponibles dans DocBits, par exemple par la synchronisation ERP. Si un document manque, la réponse le signale comme une lacune.

## Messages que vous pouvez voir

| Message | Signification | Que faire |
| --- | --- | --- |
| no invoice found | Aucune facture portant ce numéro, ce nom de fichier ou cet ID n'existe dans votre vue, ou elle appartient à une autre sous-organisation. | Vérifiez le numéro ou l'ID. Demandez à votre administrateur dans quelle organisation vous travaillez. |
| several invoices match | Plus d'une facture correspond à votre indication. | Indiquez laquelle vous voulez dire, par exemple avec l'ID du document. |
| factor not determinable | Aucun facteur de conversion n'est connu pour une unité. | Demandez à votre administrateur de renseigner l'unité de base et le facteur dans la fiche article. |
| not verifiable | La comparaison ne peut pas être faite de manière fiable. | Lisez le motif dans la réponse, par exemple « facteur déduit de la même réception de marchandises ». |
| not logged | DocBits n'a aucun motif de rapprochement consigné pour cette ligne. | Rien à faire. |
| Standard (tolérance) | Aucune tolérance de votre organisation n'a été trouvée ; les valeurs standard s'appliquent. | Demandez à votre administrateur si une tolérance doit être configurée. |

Voir aussi : [Tâches et où les trouver](tasks-and-where-to-find-them.md), [Choisir le bon agent](choose-the-right-agent.md), [Faire expliquer les délais de traitement des factures dans le chat](invoice-processing-times.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).
