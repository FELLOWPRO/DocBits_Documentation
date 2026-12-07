# Détection de documents similaires (recherche vectorielle)

{% hint style="info" %}
**Prérequis :** la recherche plein texte doit être activée pour votre organisation (préférence `OPENSEARCH_ENABLED`) ; voir [Fonctions de recherche Fulltext et vectorielle](../fulltext-search-functions.md).
{% endhint %}

## Que fait ce script ?

Recherche des documents dont le contenu est presque identique à celui du document actuel et affiche une **indication** sur le numéro de facture. L'indication aide une personne à décider si le document est une copie renvoyée d'une facture déjà traitée.

{% hint style="warning" %}
**Pourquoi ce n'est qu'une indication :** les factures d'un même fournisseur utilisent généralement la même mise en page et des formulations proches ; même des factures différentes peuvent donc être très similaires. Une forte similarité ne prouve donc ni un doublon ni une fraude. Utilisez un seuil élevé (par exemple 98 % ou plus) et laissez une personne décider à l'étape de contrôle. Pour un contrôle de doublon exact, utilisez [Détection de Factures en Double](duplicate-invoice-detection.md).
{% endhint %}

## Déclencheur

`AFTER_FORMATTING` sur le type de document **INVOICE**. Le déclencheur est sélectionné lors de la création du script ; voir [Scripts d'Exemple](README.md#triggers).

## Script complet

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Very similar to: {doc['name']} ({doc['similarity_percent']}%) - please check for a duplicate"
        )
        break
```

## Explication étape par étape

1. **Obtenir l'ID du document actuel** à partir de `document_json`.
2. **Trouver les documents similaires** avec `vector_search()`, qui retourne les 5 documents les plus proches.
3. **Appliquer un seuil élevé** : seul un document avec une similarité de 98 % ou plus déclenche l'indication.
4. **Afficher l'indication** sur le numéro de facture avec le nom du document similaire, afin que le contrôleur puisse l'ouvrir et le comparer.

## Fonctionnement de la recherche vectorielle

Lors de l'indexation d'un document, son texte est converti en une empreinte numérique. `vector_search()` retourne les documents dont l'empreinte est la plus proche, c'est-à-dire des documents au contenu similaire même si les mots exacts diffèrent. La similarité est affichée sous forme de pourcentage.

## Fonctions utilisées

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Trouver des documents sémantiquement similaires
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Afficher un message de validation
