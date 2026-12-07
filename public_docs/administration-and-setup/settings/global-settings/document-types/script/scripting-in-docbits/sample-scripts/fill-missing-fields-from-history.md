# Compléter les Champs Manquants depuis l'Historique

{% hint style="info" %}
**Prérequis :** la recherche plein texte doit être activée pour votre organisation (préférence `OPENSEARCH_ENABLED`) ; voir [Fonctions de recherche Fulltext et vectorielle](../fulltext-search-functions.md).
{% endhint %}

## Que fait ce script ?

Lorsqu'un document a un numéro de bon de commande mais pas de nom de fournisseur, le script recherche dans les archives des factures antérieures qui mentionnent le même numéro de BC et renseigne le nom de fournisseur qui s'y trouve. Cela évite de saisir, mais la valeur provient d'un autre document et doit donc être vérifiée.

{% hint style="warning" %}
**Ne remplissez que des champs non critiques, et jamais des montants.** La recherche dans les archives trouve tout document qui contient le numéro de BC, pas forcément un document du même fournisseur ou pour la même livraison. Ne copiez que des valeurs descriptives comme un nom de fournisseur ou une condition de paiement, et faites-les confirmer par une personne. Ne copiez pas de montants (par exemple `total_amount`) d'un autre document : un montant erroné passerait jusqu'à l'export.
{% endhint %}

## Déclencheur

`AFTER_FORMATTING` sur le type de document **INVOICE**. Le déclencheur est sélectionné lors de la création du script ; voir [Scripts d'Exemple](README.md#triggers).

## Script Complet

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Suggested from {doc['name']} - please confirm"
            )
            break
```

## Explication Étape par Étape

1. **Lire le numéro de BC et le fournisseur** du document actuel.
2. **Vérifier la condition** : ne poursuivre que si un numéro de BC existe mais que le fournisseur est absent.
3. **Rechercher dans les archives** d'autres factures qui contiennent le numéro de BC, en excluant le document actuel.
4. **Copier le nom du fournisseur** de la première correspondance qui en comporte un et marquer le champ, afin que le contrôleur confirme la suggestion.

## Fonctions Utilisées

- [get\_field\_value()](../field-functions.md#get\_field\_value)
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search)
- [set\_field\_value()](../field-functions.md#set\_field\_value)
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Afficher un message de validation
