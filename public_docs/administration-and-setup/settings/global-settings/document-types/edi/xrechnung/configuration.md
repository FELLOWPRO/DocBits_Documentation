# Configuration de XRechnung

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits Tutoriel sur la facture électronique : traiter XRechnung / ZUGFeRD (Factur-X), valider les données et automatiser les flux de travail
{% endembed %}

XRechnung se configure comme les autres formats de documents électroniques. Ne modifiez ces fichiers que si vous gérez les formats de documents électroniques de votre organisation ; vous avez besoin d’un accès administrateur.

## Où le trouver

**Paramètres → Traitement des documents → Types de documents**, ouvrez **E-Doc** sur le type de document (en général Facture) et développez le format XRechnung. Le format liste ses fichiers de configuration avec leur statut (Default ou Custom), leur type, leur version et leur date de dernière modification. La manière d’ouvrir, de modifier et de tester les fichiers est la même que pour l’EDI ; voir les [paramètres EDI](../edi/README.md).

## Les trois fichiers

| Fichier | Type | Fonction |
| :--- | :--- | :--- |
| Transformation | XSLT | Convertit le XML de la XRechnung entrante en XML structuré avec lequel DocBits travaille. Elle lit les valeurs avec des expressions telles que `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. Voir le [guide de la Transformation](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | Expressions XPath qui mappent les valeurs de ce XML aux champs et colonnes de tableau DocBits, par exemple `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. Pour ajouter un champ, ajoutez-lui un chemin. Voir le [guide des Extraction Paths](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Contrôle l’affichage lisible du document. Voir le [guide de Preview](../edi/edi-preview-file-guide.md) et l’[aperçu standard](standard-preview.md). |

Une valeur doit d’abord être fournie par la Transformation avant qu’un Extraction Path puisse la reprendre : pour extraire une valeur supplémentaire, comme une référence client, ajoutez-la dans la Transformation puis ajoutez son chemin dans les Extraction Paths.

## Modifier et tester

Les versions actives ne peuvent pas être modifiées directement. Créez un brouillon avec l’icône en forme de crayon, modifiez-le, testez-le avec **Sample document** et **Run all steps** à l’aide d’une XRechnung importée, puis activez-le avec la coche. L’activation d’une version remplace la version active précédente ; les versions antérieures restent dans la liste des versions.

## Type de document et avoirs

Un fichier propre à l’organisation (Custom) a priorité sur le fichier par défaut (Default) pour le format détecté. Vérifiez quel nœud du XML transformé fournit le type de document (`invoice_type`). Pour les avoirs (codes 381/261) affichés comme factures, voir [Un avoir électronique est reconnu comme une facture](../credit-note-recognized-as-invoice.md). Le mappage des champs est décrit sur la page [Mappage des champs CII](versions/xrechnung-3-0.md).
