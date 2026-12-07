# Export automatique en cas de rapprochement PO à 100%

## Présentation

L’option **Auto Export if PO matched 100%**, dans le module des commandes d’achat (PO), permet à un rapprochement complet avec la commande d’autoriser la poursuite du traitement de la facture ou du document courant vers l’export automatique. La commande sert de référence de comparaison ; cette option n’exporte pas la commande elle-même.

## Fonctionnement

Lorsque l’option est activée, le résultat du rapprochement du document courant avec le PO est contrôlé. Un rapprochement à 100% satisfait cette condition, sans garantir un export immédiat. La validation du document, le processus d’export configuré, les approbations requises et les tâches en attente peuvent encore bloquer ou retarder l’export. Un rapprochement incomplet bloque normalement l’export automatique au titre de cette condition. Un attribut distinct du type de document, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, peut autoriser le statut `NO_MATCHABLE_PO_LINES` ; il ne fait pas partie de la page Module et n’autorise pas globalement les autres rapprochements incomplets.

{% hint style="warning" %}
Lorsque cette option est activée, les factures qui remplissent les conditions sont exportées sans nouveau contrôle manuel du rapprochement PO. Assurez-vous que vos critères de rapprochement PO sont fiables avant de l’activer. L’option est désactivée tant que vous ne l’activez pas.
{% endhint %}

## Avantages

Moins d’étapes manuelles pour les factures entièrement rapprochées de leur PO et qui satisfont les autres exigences de traitement. Le délai dépend des autres conditions du processus.

## Utilisation

1. **Activer la fonction :**
   * Accédez à **Paramètres** → **Traitement des documents** → **Module** → **Commande d’achat** (groupe **Traitement des documents** de la barre latérale).
   * Activez le curseur **Auto Export if PO matched 100%**.

<figure><img src="../../../../.gitbook/assets/po-match-100.png" alt=""><figcaption></figcaption></figure>

2. **Surveiller le traitement :**
   * Vérifiez les états de rapprochement, de validation et d’export de la facture courante.
   * Si elle n’est pas exportée malgré un rapprochement à 100%, vérifiez la configuration d’export, les approbations et les tâches en attente.
3. **Vérifier la configuration :**
   * Assurez-vous que les critères de rapprochement et les paramètres d’export correspondent au processus prévu.
   * Examinez régulièrement les factures exportées et les exceptions.

## Quand utiliser cette fonction ?

À utiliser pour des volumes élevés d’achats récurrents dont les quantités et les prix sont stables, par exemple des livraisons régulières des mêmes fournisseurs, et lorsque les factures admissibles doivent avancer automatiquement une fois toutes les conditions remplies.
