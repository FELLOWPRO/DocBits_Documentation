# Export automatique en cas de rapprochement PO à 100%

## Présentation

L'interrupteur **Correspondance et exportation automatiques des bons de commande 100%** (*Auto Export if PO matched 100%*) détermine si l'action **Auto Match** de l'écran de rapprochement des bons de commande peut aussi exporter la facture. C'est un interrupteur valable pour toute l'organisation, désactivé tant que vous ne l'activez pas. Le bon de commande ne sert que de référence de comparaison ; ce paramètre n'exporte pas le bon de commande lui-même.

## Fonctionnement

Lorsque l'interrupteur est **activé**, l'ouverture de l'écran de rapprochement des bons de commande pour une facture (via le bouton **PO** de l'écran de validation ou depuis le tableau de bord) lance automatiquement le rapprochement. Lorsque le résultat est un rapprochement complet (ou le statut « aucune ligne de commande rapprochable ») et qu'aucun montant n'est en attente, DocBits exporte immédiatement la facture, sans clic supplémentaire. Lorsque l'interrupteur est **désactivé**, cette action n'exporte rien ; l'utilisateur vérifie le rapprochement et exporte manuellement. Le contrôle est aussi appliqué côté serveur : une demande d'export qui s'appuie sur l'Auto Match est refusée tant que l'interrupteur est désactivé.

L'interrupteur ne modifie **pas** l'export automatique pendant l'import ou dans un workflow DocFlow. Dans ces cas, ce sont le résultat du rapprochement PO et les paramètres du type de document qui décident. Pour un type de document, l'autorisation **Auto Match and Export permission** (type de document **More settings → Purchase Order**) est un second contrôle pour cette action ; vérifiez donc les deux lorsqu'une facture n'est pas exportée comme prévu.

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-fr.png" alt="La page Commande et financement avec la carte Bon de commande ouverte ; Correspondance et exportation automatiques des bons de commande 100% est le premier interrupteur."><figcaption><p>**Correspondance et exportation automatiques des bons de commande 100%** est le premier interrupteur de la carte Bon de commande.</p></figcaption></figure>

{% hint style="warning" %}
Lorsque cette option est activée, les factures qui remplissent les conditions sont exportées sans nouveau contrôle manuel du rapprochement PO. Assurez-vous que vos critères de rapprochement PO sont fiables avant de l'activer. L'option est désactivée tant que vous ne l'activez pas.
{% endhint %}

## Avantages

Moins d'étapes manuelles pour les factures entièrement rapprochées de leur bon de commande : le rapprochement et l'export se font en une seule action.

## Utilisation

1. **Activer la fonction :**
   * Accédez à **Paramètres** → **Module** → **Commande et financement** → **Bon de commande** (groupe **Traitement des documents** de la barre latérale). Seuls les administrateurs peuvent ouvrir cette page.
   * Activez **Correspondance et exportation automatiques des bons de commande 100%** avec l'interrupteur. Le réglage est enregistré immédiatement ; il n'y a pas de bouton **Enregistrer**.

<figure><img src="../../../../.gitbook/assets/po-match-100.png" alt="Interrupteur Correspondance et exportation automatiques des bons de commande 100% dans la carte Purchase Order"><figcaption></figcaption></figure>

2. **Surveiller le traitement :**
   * Ouvrez l'écran de rapprochement des bons de commande pour une facture et vérifiez son état de rapprochement et d'export.
   * Si elle n'est pas exportée malgré un rapprochement à 100%, vérifiez la configuration d'export du type de document, l'**Auto Match and Export permission** et les tâches en attente.
3. **Vérifier la configuration :**
   * Assurez-vous que les critères de rapprochement PO et les paramètres d'export correspondent au processus prévu.
   * Examinez régulièrement les factures exportées et les exceptions.

## Quand utiliser cette fonction

À utiliser pour des volumes élevés d'achats courants dont les quantités et les prix sont stables, par exemple des livraisons régulières des mêmes fournisseurs, et lorsque les factures entièrement rapprochées doivent être exportées sans contrôle supplémentaire. L'interrupteur s'adresse à un administrateur financier qui fait confiance aux règles de rapprochement PO.

**Guides associés** · [Module](README.md)
