---
description: Prise en charge du document électronique TEAPPSXML dans DocBits
---

# 🇫🇮 TEAPPSXML

Utilisez cette page lorsque des fournisseurs finlandais envoient des factures au format TEAPPSXML. DocBits lit le XML et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
L’entrée TEAPPSXML n’indique pas de version. Vérifiez la version du fichier source avant de vous appuyer sur la correspondance.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Finlande |
| **Types de documents** | Facture, avoir |
| **Format** | XML |
| **Norme** | TEAPPSXML |

TEAPPSXML est un format de facture XML finlandais. Il figure à côté des versions 1.3, 2.0, 2.01 et 3.0 de Finvoice, qui ont leurs propres entrées ; voir le guide Finlande.

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `TEAPPSXML`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [guide Finlande](finland.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Limites

* Avoirs : la liste de règles ne comporte pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir au moyen de la correspondance Facture ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="Aperçu d'une facture TEAPPSXML dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture TEAPPSXML de Finlande</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Finlande](finland.md)
