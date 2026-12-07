---
description: Prise en charge du document électronique ZATCA TAX INVOICE dans DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

{% hint style="info" %}
La ZATCA est l’autorité fiscale de l’Arabie saoudite (Zakat, Tax and Customs Authority). DocBits lit, affiche en aperçu et fait correspondre les fichiers XML UBL 2.1 de la ZATCA. Il ne signe pas les factures, ne les fait pas valider par la ZATCA et ne les lui déclare pas ; ces étapes restent du ressort du système de l’émetteur. Pour les quatre libellés ZATCA et la vérification de la configuration, consultez le guide du pays : [Arabie saoudite](saudi-arabia.md).
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Arabie saoudite |
| **Types de documents** | Facture fiscale standard |
| **Format** | UBL 2.1 XML |
| **Norme** | ZATCA Standard Tax Invoice |

ZATCA Tax Invoice est la facture fiscale standard interentreprises (B2B) du système saoudien de facturation électronique. Elle exige l’identification complète de l’acheteur et du vendeur (y compris les numéros d’immatriculation à la TVA) ainsi que des lignes détaillées avec le calcul de la TVA. L’émetteur doit la faire valider par la plateforme de la ZATCA avant de la communiquer à l’acheteur.

Les factures simplifiées aux particuliers utilisent à la place [ZATCA SIMPLIFIED](zatca-simplified.md).

## Statut de prise en charge

| Composant | Statut |
| --- | --- |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

## Voir aussi

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Guide du pays Arabie saoudite](saudi-arabia.md)
* [Documents électroniques pris en charge](./)
