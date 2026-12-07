---
description: "Facturae possède des entrées génériques, 3.2, 3.2.1 et 3.2.2."
---

# Espagne

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour l’Espagne, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante d’Espagne.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

Facturae possède des entrées génériques, 3.2, 3.2.1 et 3.2.2.

**Syntaxe:** XML

Vérifiez l’espace de noms et la version du schéma. L’extraction d’un fichier XML signé ne vérifie pas, à elle seule, sa signature ni son acceptation par FACe.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Preview et Extraction Paths). Le type de document est celui sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir au moyen d’une correspondance Facture : testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `FACTURAE` | Facture |
| `FACTURAE 3.2` | Facture |
| `FACTURAE 3.2.1` | Facture |
| `FACTURAE 3.2.2` | Facture |

## Vidéo explicative

Cette courte vidéo présente le choix du format et la configuration pour l’Espagne.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Facture → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

- [🇪🇸 FACTURAE](facturae.md)
