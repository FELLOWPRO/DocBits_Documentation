---
description: "Svefaktura 1.0 est l’entrée suédoise nommée."
---

# Suède

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour la Suède, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante de Suède.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

Svefaktura 1.0 est l’entrée suédoise nommée.

**Syntaxe:** XML

Distinguez cette famille historique de Peppol BIS Billing 3.0. Vérifiez le profil attendu par le destinataire.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Preview et Extraction Paths). Le type de document est celui sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir au moyen d’une correspondance Facture : testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `SVEFAKTURA 1.0` | Facture |

## Vidéo explicative

Cette courte vidéo présente le choix du format et la configuration pour la Suède.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_sweden/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Facture → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

- [🇸🇪 SVEFAKTURA 1.0](svefaktura-1-0.md)
