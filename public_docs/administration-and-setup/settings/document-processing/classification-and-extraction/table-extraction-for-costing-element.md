# Extraction de tableaux pour l’élément de coût

Les éléments de coût sont des frais ou d’autres montants qui apparaissent comme lignes distinctes dans un tableau de facture, par exemple le fret ou des frais d’emballage, et que vous souhaitez comptabiliser autrement que les articles ordinaires. Si cette fonction est activée et que le document comporte des lignes extraites, DocBits peut classer ces lignes selon les éléments de coût configurés pour l’organisation. Un vérificateur peut corriger la classification d’une ligne dans le tableau du document.

## Activer le paramètre

1. Ouvrez **Settings → Document Processing → Classification and Extraction** (groupe de la barre latérale **Document Processing**).
2. Restez sur **General** et développez **Extraction**.
3. Recherchez **Table extraction for costing element** sous les champs demandés pour l’extraction de tableaux. Un administrateur peut activer ce commutateur pour l’organisation.

<figure><img src="../../../../.gitbook/assets/costing-table-extraction-setting-en.png" alt="The Extraction section of the Classification and Extraction settings with the switches Table Extraction, AI Table extraction, Use Table Extraction Vision, Use Structured Extraction, Table extraction for costing element, Auto extract tax code, Save extraction rules, Extract hidden fields and the AI model selector"><figcaption><p><em>Illustration · anglais</em> — Le commutateur <strong>Table extraction for costing element</strong> se trouve entre <strong>Use Structured Extraction (AI)</strong> et <strong>Auto extract tax code</strong>.</p></figcaption></figure>

{% hint style="info" %}
Le commutateur seul ne crée ni éléments de coût ni lignes de facture. Configurez d’abord les éléments et importez les données nécessaires. Le [guide de configuration des éléments de coût](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) explique l’exemple M3. Consultez [Classification et Extraction](README.md) pour les autres contrôles d’extraction.
{% endhint %}

## Vérifier ou corriger une ligne

Ouvrez un document dont le tableau de facture contient des lignes extraites et examinez l’icône d’élément de coût à côté de la ligne concernée. Sélectionnez l’icône pour ouvrir les classifications disponibles. Choisissez l’élément de coût configuré correct, ou choisissez **Uncategorize** si la ligne est un article ordinaire. Vérifiez ensuite la ligne obtenue et les totaux avant d’enregistrer le document.

Si l’icône ou une classification est manquante, vérifiez d’abord que le document comporte des lignes extraites, que la fonction est activée et qu’un élément de coût est configuré pour l’organisation.
