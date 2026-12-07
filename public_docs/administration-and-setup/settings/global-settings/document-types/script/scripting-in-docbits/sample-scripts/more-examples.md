# Mettre en forme et combiner des champs

Deux courts exemples pour des valeurs de champs qui doivent suivre un format fixe. Les deux utilisent le déclencheur `AFTER_FORMATTING` ; voir [Scripts d'Exemple](README.md#triggers) pour savoir où il est sélectionné. Les noms de champs sont des exemples ; remplacez-les par les champs de votre type de document.

## Compléter les numéros de référence avec des zéros en tête

**Objectif :** certains systèmes externes ou autorités attendent des numéros de référence d'une longueur fixe, par exemple 10 caractères. Le script complète à gauche les numéros plus courts avec des zéros ; par exemple `12345` devient `0000012345`. Il s'applique à un type de document avec un champ `reference_number`, comme un certificat d'exportation.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Compléter jusqu'à une longueur minimale de 10 caractères
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

Un champ vide reste inchangé. Vérifiez la longueur requise avec le système destinataire avant d'utiliser le script.

## Construire un numéro de facture étendu

**Objectif :** combine le numéro de facture et le numéro de bon de commande en un seul identifiant, par exemple `INV-1001-PO-77`, pour faciliter le suivi des documents. Le résultat est écrit dans le champ `invoice_extended_number`, qui est créé s'il n'existe pas.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Joindre les parties présentes, séparées par un tiret
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

Si une partie manque, seule la partie disponible est utilisée. Si les deux manquent, le champ n'est pas modifié.

## Fonctions Utilisées

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Lire la valeur d'un champ
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Écrire la valeur d'un champ, crée le champ si nécessaire
