# Aperçu de XRechnung

[Valider les factures électroniques avec les règles de KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

## Introduction

XRechnung est une norme allemande de facturation électronique pour l’administration publique. Elle repose sur la norme européenne EN 16931 et existe en deux syntaxes techniques : **UBL** (Universal Business Language) et **CII** (Cross Industry Invoice). DocBits lit les factures XRechnung, extrait leurs données structurées dans des champs DocBits et peut exporter le résultat vers des systèmes Infor. Les versions exactes et les limites par pays figurent dans les guides par pays ci-dessous.

## Versions XRechnung de cette documentation

| Version | Syntaxe | Mappage des champs | Export d’exemple |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [Mappage des champs CII](versions/xrechnung-3-0.md) | [Exemple UBL](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | non documenté séparément | [Exemple](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [Mappage des champs CII](versions/xrechnung-3-0.md) | [Exemples](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | non documenté séparément | [Exemples](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [Mappage des champs CII](versions/xrechnung-3-0.md) | [Exemples](../e-invoice-examples/README.md) |

La page de mappage des champs couvre la syntaxe CII pour les versions 1.2, 2.1, 3.0, 3.0.1 et 3.0.2. Les fichiers d’exemple de la page [Exemples de factures électroniques](../e-invoice-examples/README.md) sont au format UBL (plus un exemple Cross Industry Invoice).

## Flux de données

1. **Extraction** : DocBits analyse le XML selon la version et la syntaxe XRechnung (CII ou UBL).
2. **Mappage des champs** : les valeurs extraites sont mappées aux champs DocBits standard.
3. **Alignement avec l’ERP** : les champs DocBits sont mappés aux champs du message de facture fournisseur Infor (le BOD `SyncSupplierInvoice`, un document métier XML défini par Infor).
4. **Export** : les données mappées sont exportées vers le système Infor.

## Normes à la base du mappage

* **UN/CEFACT CII** : la base de la structure XML XRechnung CII.
* **OAGIS** : la norme sur laquelle reposent les BOD d’Infor.
* **EN 16931** : la norme européenne pour la facturation électronique.

## Pages associées

* [Configurer XRechnung](configuration.md) : les fichiers qu’un administrateur maintient.
* [Aperçu standard](standard-preview.md) : l’affichage lisible d’une XRechnung.
* [Exemples de factures électroniques](../e-invoice-examples/README.md).
* [Formats eDocs, versions et guides par pays](../supported-electronic-documents/README.md).
