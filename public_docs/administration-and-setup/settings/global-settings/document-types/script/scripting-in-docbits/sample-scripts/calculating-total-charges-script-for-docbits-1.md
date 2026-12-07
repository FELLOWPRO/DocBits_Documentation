# Calcul des Frais Totaux

## Que fait ce script ?

Additionne des frais supplémentaires, ici le fret et l'emballage, et écrit la somme dans le champ `total_charges`. Utilisez-le lorsque vos documents portent les frais dans des champs séparés et que l'export a besoin d'un seul total.

## Avant de l'utiliser

Les noms de champs `additional_amount_2` (fret) et `additional_amount` (emballage) et le champ cible `total_charges` sont des exemples. Remplacez-les par les champs de votre type de document.

## Déclencheur

`AFTER_FORMATTING` sur le type de document **INVOICE**. Le déclencheur est sélectionné lors de la création du script ; voir [Scripts d'Exemple](README.md#triggers).

## Script Complet

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # ignorer les valeurs qui ne sont pas de simples nombres

# set_field_value crée le champ s'il n'existe pas
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Explication Étape par Étape

1. **Lire les montants de fret et d'emballage** avec `get_field_value()`.
2. **Additionner les valeurs qui sont des nombres**. Les champs vides comptent pour 0, et une valeur qui n'est pas un simple nombre est ignorée au lieu d'arrêter le script.
3. **Écrire la somme** avec deux décimales dans `total_charges`. Le champ est créé automatiquement s'il n'existe pas.

## Fonctions Utilisées

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Lire la valeur d'un champ
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Écrire la valeur d'un champ, crée le champ si nécessaire
