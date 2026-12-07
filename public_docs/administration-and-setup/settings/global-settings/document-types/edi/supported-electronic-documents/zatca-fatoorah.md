---
description: Prise en charge du document électronique ZATCA FATOORAH dans DocBits
---

# 🇸🇦 ZATCA FATOORAH

{% hint style="info" %}
La ZATCA est l’autorité fiscale de l’Arabie saoudite (Zakat, Tax and Customs Authority). DocBits lit, affiche en aperçu et fait correspondre les fichiers XML UBL 2.1 de la ZATCA. Il ne signe pas les factures, ne les fait pas valider par la ZATCA et ne les lui déclare pas ; ces étapes restent du ressort du système de l’émetteur. Pour les quatre libellés ZATCA et la vérification de la configuration, consultez le guide du pays : [Arabie saoudite](saudi-arabia.md).
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Arabie saoudite |
| **Types de documents** | Facture (Fatoorah) |
| **Format** | UBL 2.1 XML |
| **Norme** | ZATCA FATOORAH (Zakat, Tax and Customs Authority) |

« Fatoorah » est le nom de la plateforme et du programme de facturation électronique de la ZATCA en Arabie saoudite, et non un type de facture distinct. La phase 1 (génération des factures électroniques) est obligatoire depuis décembre 2022 ; la phase 2 (intégration) exige une déclaration en temps réel à la plateforme de la ZATCA.

## Quand utiliser cette entrée

Utilisez `ZATCA FATOORAH` pour les factures UBL 2.1 de fournisseurs saoudiens que DocBits reconnaît sous ce libellé. Le type de facture dépend de la variante : utilisez [ZATCA TAX INVOICE](zatca-tax-invoice.md) pour les factures standard (interentreprises), [ZATCA SIMPLIFIED](zatca-simplified.md) pour les factures simplifiées (aux particuliers) et [ZATCA REPORTING](zatca-reporting.md) pour la variante de facture déclarée. Si vous ne savez pas quel libellé s’applique à vos fichiers, testez un fichier représentatif et vérifiez le résultat sous Paramètres → Types de documents → E-Doc.

## Statut de prise en charge

| Composant | Statut |
| --- | --- |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

## Voir aussi

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guide du pays Arabie saoudite](saudi-arabia.md)
* [Documents électroniques pris en charge](./)
