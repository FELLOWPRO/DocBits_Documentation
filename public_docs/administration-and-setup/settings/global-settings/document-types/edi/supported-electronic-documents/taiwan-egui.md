---
description: Prise en charge du document électronique TAIWAN EGUI dans DocBits
---

# 🇹🇼 TAIWAN EGUI

Utilisez cette page lorsque vous recevez des factures uniformes du gouvernement taïwanais (eGUI) au format XML. DocBits lit le XML et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
L’entrée couvre eGUI comme une seule famille, sans numéro de version. Vérifiez le schéma XML réel de votre fichier et testez des factures électroniques représentatives.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Taïwan |
| **Types de documents** | Facture (Uniform Invoice), avoir |
| **Format** | XML |
| **Norme** | eGUI (Electronic Government Uniform Invoice) |

Taiwan eGUI est le système de facture uniforme électronique du gouvernement, exploité par le ministère des Finances. Il s’agit d’une norme de facturation électronique obligatoire pour toutes les transactions commerciales à Taïwan ; les factures sont conservées sur la plateforme gouvernementale et identifiées par un format de numéro de facture unique.

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `TAIWAN EGUI`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [guide Taïwan](taiwan.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Limites

* Avoirs : la liste de règles ne comporte pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir au moyen de la correspondance Facture ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Aperçu d'une facture Taiwan eGUI dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Taiwan eGUI</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Taïwan](taiwan.md)
