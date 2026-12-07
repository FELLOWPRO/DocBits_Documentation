# Supprimer les Lignes Vides et Contrôler le Montant Net

## Que fait ce script ?

Deux étapes dans un seul script pour les factures avec un tableau de lignes :

1. **Supprimer les lignes vides.** Les lignes dont la quantité et le montant sont tous deux vides ou nuls sont marquées comme supprimées. Ce sont souvent des pieds de page ou des lignes vides lues par erreur comme des lignes de tableau, et elles seraient sinon exportées.
2. **Contrôler les totaux.** Les montants des lignes sont additionnés et comparés au montant net du document. S'ils diffèrent de plus de 0,05, le montant net est marqué comme invalide afin qu'une personne le vérifie.

## Avant de l'utiliser

* Le tableau `INVOICE_TABLE`, les colonnes `TOTAL_AMOUNT` et `QUANTITY` et le champ `net_amount` sont des exemples ; utilisez les noms de votre type de document.
* Le script marque les lignes avec `is_deleted` ; il n'utilise pas `remove_rows_from_table()`. Testez-le sur des documents d'exemple et vérifiez les lignes dans l'écran de validation avant de vous y fier. Pour supprimer des lignes par position à la place, voir [Fonctions de Table](../table-functions.md#remove\_rows\_from\_table).
* La tolérance de 0,05 est un exemple. [Validation de Somme de Table](table-sum-validation.md) utilise 0,01 ; choisissez une seule valeur pour tous vos scripts.

## Déclencheur

`AFTER_FORMATTING` sur le type de document **INVOICE**. Le déclencheur est sélectionné lors de la création du script ; voir [Scripts d'Exemple](README.md#triggers).

## Script Complet

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Étape 1 : marquer comme supprimées les lignes avec quantité et montant vides
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # laisser intactes les lignes avec des valeurs non numériques

    # Étape 2 : comparer la somme des lignes restantes avec le montant net
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## Explication Étape par Étape

1. **Lire le tableau** `INVOICE_TABLE`. Il ne se passe rien si le document n'a pas ce tableau.
2. **Marquer les lignes vides** : une ligne est marquée comme supprimée lorsque la quantité et le montant de la ligne sont tous deux nuls ou vides.
3. **Additionner les lignes restantes** (les lignes supprimées sont ignorées).
4. **Comparer** la somme avec le montant net. Si l'écart dépasse 0,05, le montant net est marqué comme invalide avec le code `AMOUNTS_MISMATCH` et le message « Invoice total mismatches lines total ».

Cela aide à garder des données cohérentes pour un système ERP qui attend des montants exacts.

## Fonctions Utilisées

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Lire les valeurs de colonnes dans les lignes
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Lire le montant net
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Afficher un message de validation
