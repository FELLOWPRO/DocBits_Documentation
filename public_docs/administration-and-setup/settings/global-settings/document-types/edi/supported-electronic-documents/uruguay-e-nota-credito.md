---
description: Prise en charge du document électronique URUGUAY E-NOTA CREDITO dans DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

{% hint style="info" %}
Utilisez cette entrée pour les avoirs émis dans le système CFE de l’Uruguay. Pour la liste complète des formats uruguayens, des versions et la vérification de la configuration, consultez le guide du pays : [Uruguay](uruguay.md).
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Uruguay |
| **Types de documents** | Avoir (e-Nota de Crédito) |
| **Format** | XML |
| **Norme** | e-Nota de Crédito (CFE type 112) |

Uruguay e-Nota de Crédito est l’avoir électronique du système CFE, identifié par le code de type 112. Il sert à corriger ou à annuler des e-Facturas émises précédemment et doit faire référence au document d’origine.

## Ce que fait DocBits

DocBits reconnaît le document comme un avoir (classification dédiée). L’extraction des champs, la transformation et l’aperçu utilisent les chemins communs de la facture ; il n’existe pas d’ensemble d’avoir distinct pour ce libellé. Avant de vous y fier, vérifiez avec un fichier représentatif que la correspondance de facture ou d’avoir effectivement utilisée dans votre organisation produit les bonnes valeurs (montants, taxe, référence à l’e-Factura d’origine). L’entrée associée [URUGUAY CFE](uruguay-cfe.md) couvre la facture elle-même.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Aperçu d'une facture Uruguay E-Nota Credito dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Uruguay E-Nota Credito</p></figcaption></figure>

## Voir aussi

* [Guide du pays Uruguay](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [Documents électroniques pris en charge](./)
