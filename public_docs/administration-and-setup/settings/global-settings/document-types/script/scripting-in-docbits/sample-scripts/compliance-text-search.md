# Recherche de Texte de Conformité (Autoliquidation)

{% hint style="info" %}
**Prérequis :** la recherche plein texte doit être activée pour votre organisation (préférence `OPENSEARCH_ENABLED`) ; voir [Fonctions de recherche Fulltext et vectorielle](../fulltext-search-functions.md).
{% endhint %}

## Que fait ce script ?

Montre comment utiliser les archives de documents pour voir si un fournisseur a déjà utilisé sur des factures antérieures une formule de conformité telle que « REVERSE CHARGE », et pour en informer le contrôleur. Comme la recherche dans les archives porte sur **tous** les documents de l'organisation, elle ne doit jamais décider seule de ce que contient la facture actuelle.

{% hint style="warning" %}
**Ne définissez pas le code fiscal à partir des archives.** `fulltext_search()` recherche dans tous les documents. Si une facture des archives contient la formule, la recherche renvoie un résultat pour chaque nouvelle facture. Pour vérifier si le document **actuel** contient la formule, lisez son propre texte avec `get_document_content()`, comme montré dans [Détection de Code Fiscal](tax-code-detection.md).
{% endhint %}

## Déclencheur

`AFTER_FORMATTING` sur le type de document **INVOICE**. Le déclencheur est sélectionné lors de la création du script ; voir [Scripts d'Exemple](README.md#triggers).

## Script Complet

Le script recherche les factures antérieures du **même fournisseur** qui contiennent la formule et n'affiche qu'une indication.

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Earlier invoices of this supplier mention reverse charge (for example {earlier[0]['name']}) - please check the tax code"
        )
```

## Variante : Recherche Floue (Tolérante aux Erreurs OCR)

Utilisez `search_type="fuzzy"` pour trouver aussi des textes mal lus par l'OCR, comme « REVERS CHARG » (jusqu'à 2 caractères de différence). Elle trouve davantage de résultats, mais produit aussi plus de faux résultats.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Explication Étape par Étape

1. **Lire le nom du fournisseur** du document actuel.
2. **Rechercher dans les archives** la formule, limitée aux factures de ce fournisseur.
3. **Exclure le document actuel** des résultats.
4. **Afficher une indication** sur le code fiscal, afin que le contrôleur vérifie le traitement fiscal. Le script ne modifie pas le code fiscal.

## Fonctions Utilisées

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Rechercher dans le texte OCR de tous les documents
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Afficher un message de validation
