# Définir le signe négatif pour les avoirs

### Aperçu

Le paramètre **Définir le signe négatif pour les avoirs** (Set Negative Sign for Credit Notes) garantit que les **avoirs** (notes de crédit) sont enregistrés avec des **montants négatifs**. Un avoir annule ou rembourse une partie d'une facture ; en comptabilité, ses valeurs doivent donc réduire les totaux, c'est-à-dire être négatives. Lorsque ce paramètre est activé, DocBits applique automatiquement ce signe négatif.

Si le paramètre n'a jamais été enregistré pour votre organisation, le traitement de DocBits le considère comme **activé**. L'interrupteur de la page peut néanmoins être affiché comme désactivé tant que vous ne l'avez pas réglé vous-même. Si la gestion du signe est importante pour votre comptabilité, réglez l'interrupteur explicitement.

### Que fait ce paramètre ?

Lorsqu'un document est reconnu comme un **avoir**, DocBits convertit automatiquement ses montants en valeurs négatives lors du traitement. Cela concerne les champs monétaires, notamment les montants nets, les montants de taxe et les totaux (par exemple montant net, montant de taxe, montant total de taxe, montant net total et montant total).

* **Activé** — Lorsque le type de facture d'un document est **credit note**, ses montants sont rendus négatifs (par exemple, `150,00` devient `-150,00`). Lorsque le type de facture est remis sur **invoice**, DocBits rétablit les montants positifs, de sorte qu'un document mal classé ne conserve pas de signes moins obsolètes.
* **Désactivé** — Les montants restent exactement tels qu'ils ont été lus dans le document, sans changement de signe.

{% hint style="info" %}
La règle s'applique aux documents du type de document Invoice et dépend de la valeur du champ type de facture (valeur **credit note** ou **invoice**). Les documents sans type de facture reconnu restent inchangés.
{% endhint %}

### Avantages

* **Comptabilité correcte** : Les avoirs réduisent les soldes, donc les valeurs négatives correspondent à ce qu'attendent vos systèmes comptables et ERP.
* **Aucune modification manuelle** : Votre équipe n'a pas à inverser le signe à la main sur chaque avoir.
* **Cohérence** : Chaque avoir est traité de la même manière dans toute votre organisation.

### Utilisation

1. Allez dans **Paramètres**.
2. Sélectionnez **Traitement des documents**.
3. Sélectionnez **Module** et ouvrez **Document Integration**.
4. Ouvrez la section **Document Type**.
5. Repérez **Set Negative Sign for Credit Notes** et activez ou désactivez le commutateur.

### Quand utiliser cette fonction

* **Laissez-le activé** si votre système comptable ou ERP attend que les avoirs arrivent avec des montants négatifs Risque : le paramètre modifie les montants comptabilisés ; vérifiez donc le type de facture de vos documents avant de le modifier.
* **Désactivez-le** uniquement si votre système en aval gère déjà le signe lui-même ou attend que les montants des avoirs restent positifs.

## Type de document incorrect ?

Ce paramètre dépend de la classification correcte des avoirs. Si un eDoc est enregistré comme Invoice, vérifiez d’abord la transformation, Extraction Paths et les scripts suivants. Suivez le [guide de diagnostic de la classification](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md) avant de modifier les signes ou de relancer le traitement de documents existants.
