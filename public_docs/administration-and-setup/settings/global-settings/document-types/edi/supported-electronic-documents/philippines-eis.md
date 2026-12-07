---
description: Prise en charge des documents électroniques PHILIPPINES EIS dans DocBits
---

# 🇵🇭 PHILIPPINES EIS

Utilisez cette page lorsque vous recevez des documents du système philippin de facturation électronique (EIS). DocBits lit la charge utile XML et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
L’entrée ne comporte pas de numéro de version. Vérifiez le schéma de la charge utile et le type de document avant de vous fier à cette entrée EIS générique. La lecture d’un fichier ne soumet rien au BIR, et un fichier lu avec succès ne prouve pas que le BIR l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Philippines |
| **Types de documents** | Facture, Reçu officiel |
| **Format** | XML |
| **Norme** | EIS (Electronic Invoicing System - BIR) |

Philippines EIS est le système de facturation électronique (Electronic Invoicing System) du Bureau of Internal Revenue (BIR). Il vise à dématérialiser la facturation et l'émission de reçus pour les entreprises philippines, en exigeant la transmission électronique des données de vente au système du BIR afin de surveiller la conformité fiscale.

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `PHILIPPINES EIS`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [Guide Philippines](philippines.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Avoirs : la liste des règles ne contient pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir via le mappage de facture ; testez donc un avoir représentatif avant de vous y fier.
* Seul le chemin XML est documenté pour cette entrée. Les charges utiles JSON ne sont pas décrites comme prises en charge.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Aperçu d'une facture Philippines EIS dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Philippines EIS</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Philippines](philippines.md)
