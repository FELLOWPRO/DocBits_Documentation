# Paramètres EDI

L’échange de données informatisé (EDI) est l’échange automatisé de documents commerciaux tels que des commandes, des confirmations de commande, des avis d’expédition et des factures entre entreprises. Dans DocBits, les paramètres EDI déterminent comment un message EDI entrant (par exemple une facture X12 810 ou un bon de commande 850) est lu, converti en XML et mis en correspondance avec les champs DocBits, afin d’être traité comme n’importe quel autre document.

## Où les trouver

**Paramètres → Traitement des documents → Types de documents**, puis ouvrez **E-Doc** sur le type de document que vous souhaitez configurer (par exemple Facture ou Bon de commande) et développez le format **EDI**. Ces fichiers sont normalement gérés par des administrateurs. Ne modifiez ces fichiers que si vous gérez les formats de documents électroniques de votre organisation.

## Les quatre fichiers de configuration

Un modèle EDI comprend jusqu’à quatre fichiers par type de document. DocBits les applique dans cet ordre :

| Étape | Fichier | Type | Ce qu’il fait | Guide |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Descripteur de structure | JSON | Regroupe les segments EDI répétitifs (par exemple `N1` à `N4`) afin que les segments associés soient lus comme une seule unité. | [Guide du descripteur de structure](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformation | XSLT | Convertit le message EDI analysé en XML structuré utilisé par DocBits. | [Guide de la transformation](edi-transformation-file-guide.md) |
| 3 | Chemins d’extraction | JSON | Met en correspondance des expressions XPath de ce XML avec les champs et les colonnes de tableau DocBits. | [Guide des chemins d’extraction](edi-extraction-paths-file-guide.md) |
| 4 | Aperçu | XSLT | Contrôle l’affichage lisible du document structuré. | [Guide de l’aperçu](edi-preview-file-guide.md) |

Pour les tableaux de référence au niveau des champs par type de message, voir les [mappages EDI](edi-mappings/README.md). De courtes présentations pas à pas se trouvent sur la page [Vidéos EDI](edi-videos.md). Gardez à l’esprit qu’un [avoir peut être reconnu comme une facture](../credit-note-recognized-as-invoice.md) si le code de type n’est pas correctement mappé.

## Fonctionnement des versions

Chaque fichier dispose d’une liste déroulante de versions dans l’en-tête de sa page de détail, avec le statut de chaque version (**Active**, **Approuvée** ou **Brouillon**). La version active ne peut pas être modifiée directement : choisissez **Modifier** pour créer un brouillon, modifiez et testez le brouillon, puis activez-le avec la coche dans la liste déroulante. L’activation d’une version remplace la version précédemment active pour les nouveaux documents ; testez donc avant d’activer.

## Recommandations

* Testez chaque brouillon avec **Exécuter toutes les étapes** et un document EDI représentatif choisi sous **Document d’exemple** avant de l’activer.
* Limitez-vous si possible à une seule modification par brouillon, afin de savoir quelle modification est à l’origine d’une différence.
* Les versions précédentes restent dans la liste déroulante des versions à titre de référence. Un fichier réinitialisé par défaut, ou supprimé, perd toutes ses versions personnalisées.
* Consignez la raison d’une modification, par exemple dans votre propre journal des modifications.

Si quelque chose ne fonctionne pas comme prévu, voir [Dépannage](troubleshooting-5.md).
