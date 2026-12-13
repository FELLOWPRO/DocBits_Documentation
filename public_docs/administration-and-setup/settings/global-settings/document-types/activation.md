# Activer ou désactiver un type de document

Les administrateurs peuvent choisir quels types de documents sont disponibles pour leur organisation. Vous pouvez le modifier sur la page **Types de documents** sans supprimer le type ni sa configuration.

1. Ouvrez **Paramètres → Traitement des documents → Types de documents** (groupe **Traitement des documents** de la barre latérale).
2. Trouvez le type de document, par exemple **Facture**, sous **Types de documents par défaut** ou **Types de documents personnalisés**.
3. Utilisez l'interrupteur nommé **Activer** sur la carte de ce type. Un interrupteur coloré signifie que le type est actif ; un interrupteur gris signifie qu'il est inactif. Attendez le message de confirmation avant de quitter la page. Cet interrupteur n'a pas de bouton Save distinct.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-fr.png" alt="La page Types de documents : le commutateur Activer de chaque carte, activé pour Facture, Note de crédit, bon de Livraison et Impôt total retenu à la source, désactivé pour Confirmation de Commande et Contrat"><figcaption><p>Le commutateur Activer sur chaque carte de type de document. Un interrupteur coloré est actif, un interrupteur gris est inactif.</p></figcaption></figure>

L'interrupteur **Extraction** à côté de **Activer** est un paramètre différent. Il sélectionne le mode d'extraction (Flex ou Fix) et ne peut être modifié que pour les types personnalisés ; il n'active ni ne désactive le type de document. L'icône d'engrenage ouvre d'autres paramètres pour ce type. Les liens sous le nom du type ouvrent ses mises en page, ses champs, ses tableaux, ses scripts et les autres zones de configuration disponibles.

{% hint style="warning" %}
Un type désactivé n’est plus disponible pour le traitement. Avant de désactiver un type utilisé au quotidien, vérifiez qu’aucun document de ce type n’attend encore son traitement, et testez un document après l’avoir réactivé. La désactivation conserve le type et sa configuration ; elle ne supprime rien.
{% endhint %}

Un **type de document personnalisé nouvellement créé est inactif par défaut**. Activez **Activer** après avoir terminé l’assistant de création, sinon le type ne traite aucun document. DocBits fournit les types de documents par défaut, qui ne peuvent pas être supprimés. Vous pouvez également créer et gérer des types personnalisés, et les supprimer avec l’icône de corbeille de leur carte (voir [Types de documents](README.md#supprimer-un-type-de-document-personnalise)). Consultez [Ajouter/Modifier des Types de Documents](adding-editing-document-types.md) pour les étapes de configuration suivantes et [Colonnes de tableau](table-columns/README.md) pour configurer les lignes d'articles extraites.

**Le type de document est-il actif ?** · [Champs et règles](../../../../practice/50-cases.md#set-3) · [Consultant junior · configurer les avoirs](../../../../practice/50-cases.md#chat-2)
