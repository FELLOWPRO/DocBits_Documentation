---
description: "KSeF possède des entrées génériques, FA2 et FA3."
---

# Pologne

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour la Pologne, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante de Pologne.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

KSeF possède des entrées génériques, FA2 et FA3.

**Syntaxe:** XML

FA2 et FA3 utilisent des structures différentes. Confirmez le schéma source et testez la correspondance appropriée ; l’analyse d’une facture ne la soumet pas à KSeF.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Aperçu et Chemins d’extraction). Le type de document est le type sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir via un mappage de facture ; testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `KSEF` | Facture |
| `KSEF FA2` | Facture |
| `KSEF FA3` | Facture |

## Visite vidéo

Cette courte vidéo présente le choix du format et la configuration pour la Pologne.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_poland/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

- [🇵🇱 KSEF](ksef.md)
