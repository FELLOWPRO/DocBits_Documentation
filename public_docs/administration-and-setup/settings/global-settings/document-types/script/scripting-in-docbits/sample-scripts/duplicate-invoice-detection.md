# Détection de Factures en Double

{% hint style="info" %}
**Prérequis :** la recherche plein texte doit être activée pour votre organisation (préférence `OPENSEARCH_ENABLED`) ; voir [Fonctions de recherche Fulltext et vectorielle](../fulltext-search-functions.md).
{% endhint %}

## Que fait ce script ?

Recherche dans l'archive de documents les factures existantes avec le même numéro de facture du même fournisseur. Si un doublon potentiel est trouvé, le champ numéro de facture est marqué comme invalide.

{% hint style="warning" %}
**Faux résultats possibles :** la recherche porte sur le texte complet de tous les documents. Un numéro de facture peut aussi apparaître dans un autre document du même fournisseur, par exemple comme référence dans une note de crédit, et compter alors comme doublon. Le script n'affiche donc qu'un avertissement à vérifier par une personne, et il ignore le document actuel. Seuls les documents aux statuts `ready_for_validation` et `exported` sont comparés ; les documents rejetés ou supprimés ne sont pas comptés. Adaptez la liste dans `status=` à votre flux de traitement.
{% endhint %}

## Déclencheur

`AFTER_FORMATTING` sur le type de document **INVOICE**. Le déclencheur est sélectionné lors de la création du script ; voir [Scripts d'Exemple](README.md#triggers).

## Script Complet

```python
inv_id = get_field_value(document_data, "invoice_id", "")
vendor = get_field_value(document_data, "supplier_name", "")

if inv_id and vendor:
    existing = fulltext_search(
        inv_id,
        vendor_name=vendor,
        status="ready_for_validation,exported",
        size=5
    )
    current_doc_id = document_json["doc_id"]
    duplicates = [
        d for d in existing
        if d["doc_id"] != current_doc_id
        and d.get("doc_type") == "INVOICE"   # ignorer les notes de crédit et autres documents qui mentionnent le numéro
    ]

    if duplicates:
        dup = duplicates[0]
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Doublon possible : {dup['name']} ({dup.get('status', 'unknown')})"
        )
```

## Fonctions Utilisées

- [get\_field\_value()](../field-functions.md#get\_field\_value)
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search)
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid)
