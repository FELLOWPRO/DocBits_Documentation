---
description: Prise en charge du document électronique PERU CPE dans DocBits (UBL 2.0, UBL 2.1 et Factura Electrónica)
---

# 🇵🇪 PERU CPE

Utilisez cette page lorsque des fournisseurs péruviens envoient des justificatifs de paiement électroniques (CPE) au format XML UBL. DocBits lit le XML et l’utilise pour l’aperçu et les champs de la facture. Cette page couvre les entrées CPE, CPE UBL 2.0, CPE UBL 2.1 et Factura Electrónica.

{% hint style="info" %}
Vérifiez quelle version UBL et quelle structure de document votre fichier déclare, et comparez-les avec les entrées ci-dessous. La lecture d’un fichier ne soumet rien à la SUNAT, et un fichier lu avec succès ne prouve pas que la SUNAT l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Pérou |
| **Types de documents** | Facture, Note de crédit, Note de débit |
| **Format** | XML UBL (2.0 et 2.1) |
| **Norme** | CPE (Comprobante de Pago Electrónico) |

## Entrées et versions

| Libellé exact du format | Signification | Types de documents |
| --- | --- | --- |
| `PERU CPE` | Entrée générique. CPE est la norme péruvienne de justificatif de paiement électronique réglementée par la SUNAT ; DocBits prend en charge les versions UBL 2.0 et 2.1 utilisées pour la facturation électronique au Pérou. | Facture, Note de crédit, Note de débit |
| `PERU CPE UBL 2.0` | L’ancien format fondé sur UBL. La SUNAT est passée à UBL 2.1, mais de nombreux documents existants utilisent encore cette version. | Facture, Note de crédit, Note de débit |
| `PERU CPE UBL 2.1` | Le format actuel. Utilise OASIS UBL 2.1 avec des extensions péruviennes pour l’identification RUC, le calcul de l’IGV (TVA) et les retenues detracción/retención. | Facture, Note de crédit, Note de débit |
| `PERU FACTURA ELECTRONICA` | Le type de document facture électronique au sein du système CPE de la SUNAT (code de type de document 01, Factura), avec série, numéro correlatif et signature électronique. | Facture |

## Comment DocBits la traite

Pour les factures, chaque entrée dispose de la classification, de la transformation, de l’aperçu et des chemins d’extraction. Le [Guide Pérou](peru.md) répertorie les composants de configuration exacts. Pour déterminer quelle entrée s’applique, relevez dans le fichier l’espace de noms, le schéma ou l’identifiant de personnalisation, ainsi que la version déclarée. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Les notes de crédit et de débit sont listées comme types de documents des entrées CPE. La liste des règles ne contient que des entrées de facture ; testez donc des notes de crédit et de débit représentatives avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Aperçu d'une facture Peru CPE dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Peru CPE</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Pérou](peru.md)
