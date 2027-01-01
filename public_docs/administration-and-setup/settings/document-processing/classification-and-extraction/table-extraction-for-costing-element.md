# Extraction de tableaux pour l’élément de coût

Les éléments de coût sont des frais ou d’autres montants qui apparaissent comme lignes distinctes dans un tableau de facture, par exemple le fret ou des frais d’emballage, et que vous souhaitez comptabiliser autrement que les articles ordinaires. Si cette fonction est activée et que le document comporte des lignes extraites, DocBits peut classer ces lignes selon les éléments de coût configurés pour l’organisation. Un vérificateur peut corriger la classification d’une ligne dans le tableau du document.

## Activer le paramètre

1. En tant qu’administrateur, ouvrez **Classification Et Extraction** dans les paramètres. Si cette entrée ne figure pas dans le menu, accédez à `/settings/classify-extract` dans votre environnement DocBits.
2. Dans l’onglet **Général**, développez **Extraction**.
3. Sous les champs demandés, activez **Extraction de tableaux pour le calcul des coûts**.

<figure><img src="../../../../.gitbook/assets/doc-type-charge-0101-fr.png" alt="Interrupteur « Extraction de tableaux pour le calcul des coûts » au-dessus de « Extraction automatique du code fiscal »" width="800"><figcaption><p>Le premier interrupteur permet de reconnaître les éléments de coût. Il est désactivé dans cet exemple.</p></figcaption></figure>

{% hint style="info" %}
Le commutateur seul ne crée ni éléments de coût ni lignes de facture. Configurez d’abord les éléments et importez les données nécessaires. Le [guide de configuration des éléments de coût](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) explique l’exemple M3. Consultez [Classification et Extraction](README.md) pour les autres contrôles d’extraction.
{% endhint %}

## Vérifier ou corriger une ligne

Ouvrez un document dont le tableau de facture contient des lignes extraites et examinez l’icône d’élément de coût à côté de la ligne concernée. Sélectionnez l’icône pour ouvrir les classifications disponibles. Choisissez l’élément de coût configuré correct, ou choisissez **Uncategorize** si la ligne est un article ordinaire. Vérifiez ensuite la ligne obtenue et les totaux avant d’enregistrer le document.

Si l’icône ou une classification est manquante, vérifiez d’abord que le document comporte des lignes extraites, que la fonction est activée et qu’un élément de coût est configuré pour l’organisation.
