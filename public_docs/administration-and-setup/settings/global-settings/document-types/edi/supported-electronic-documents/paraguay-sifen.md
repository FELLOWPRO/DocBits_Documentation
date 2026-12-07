---
description: Prise en charge du document électronique PARAGUAY SIFEN dans DocBits (DTE, SIFEN et SIFEN 150)
---

# 🇵🇾 PARAGUAY SIFEN

Utilisez cette page lorsque des fournisseurs paraguayens envoient des factures électroniques au format XML. DocBits lit le XML et l’utilise pour l’aperçu et les champs de la facture. Cette page couvre les entrées DTE, SIFEN et SIFEN 150.

{% hint style="info" %}
Les trois entrées ne sont pas interchangeables ; vérifiez donc laquelle correspond à votre fichier. La lecture d’un fichier ne soumet rien à SIFEN, et un fichier lu avec succès ne prouve pas que SIFEN l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Paraguay |
| **Types de documents** | Facture, Note de crédit, Note de débit, Retenue à la source |
| **Format** | XML |
| **Norme** | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |

## Entrées et versions

| Libellé exact du format | Signification | Types de documents |
| --- | --- | --- |
| `PARAGUAY DTE` | Document fiscal électronique paraguayen (DTE), réglementé par la Subsecretaría de Estado de Tributación (SET). Couvre les factures et avoirs électroniques avec identification fiscale RUC et catégories de taxes. | Facture, Note de crédit |
| `PARAGUAY SIFEN` | SIFEN est le système national intégré de facturation électronique exploité par la SET. Les documents électroniques sont soumis à SIFEN pour validation et reçoivent un code de contrôle unique (CDC). | Facture, Note de crédit, Note de débit, Retenue à la source |
| `PARAGUAY SIFEN 150` | Version 150 du schéma SIFEN, avec des règles de validation et des exigences de champs mises à jour. | Facture, Note de crédit |

## Comment DocBits la traite

Pour les factures, chaque entrée dispose de la classification, de la transformation, de l’aperçu et des chemins d’extraction. Le [Guide Paraguay](paraguay.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Avoirs : pour `PARAGUAY DTE` et `PARAGUAY SIFEN`, la liste des règles ne contient qu’une entrée de classification pour les avoirs, et `PARAGUAY SIFEN 150` n’en a aucune. Aucun composant dédié de transformation, d’aperçu ou d’extraction n’a été signalé pour les avoirs. Un mappage partagé ou de repli peut s’appliquer ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Aperçu d'une facture Paraguay SIFEN dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Paraguay SIFEN</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Paraguay](paraguay.md)
