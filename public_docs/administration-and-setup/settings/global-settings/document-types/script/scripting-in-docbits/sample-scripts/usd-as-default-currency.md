---
description: Un script qui définit USD comme devise par défaut et vérifie que la devise fait partie des codes acceptés
---

# USD comme Devise par Défaut

## Que fait ce script ?

Remplit un champ de devise vide avec `USD`, convertit deux orthographes longues courantes du dollar américain en code `USD`, et marque le champ comme invalide si la valeur finale ne fait pas partie des codes de devise acceptés. Il ne modifie que le champ `currency` du document ; il ne convertit aucun montant.

## Avant de l'utiliser

Les codes acceptés dans la liste (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) sont des exemples. Remplacez-les par les devises que vous traitez réellement.

## Déclencheur

`AFTER_FORMATTING` sur le type de document **INVOICE**. Le déclencheur est sélectionné lors de la création du script ; voir [Scripts d'Exemple](README.md#triggers).

## Script Complet

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normaliser
if not currency:
    currency = "USD"                       # valeur par défaut pour un champ vide
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Contrôler par rapport aux codes acceptés
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Explication Étape par Étape

1. **Lire la devise** du document.
2. **La normaliser** : une valeur vide devient `USD`, et les orthographes « USD US Dollar » et « U.S. Dollars » deviennent `USD`.
3. **Réécrire la valeur** et la conserver dans la variable `currency`, afin que le contrôle ci-dessous voie la valeur finale.
4. **Contrôler le code** par rapport à la liste des devises acceptées et afficher un message de validation s'il n'y figure pas.

## Fonctions Utilisées

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Lire la valeur d'un champ
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Écrire la valeur d'un champ
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Afficher un message de validation
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — Effacer le message de validation
