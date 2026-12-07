---
description: "SI-UBL 2.0 possède une entrée dédiée."
---

# Pays-Bas

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour les Pays-Bas, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante des Pays-Bas.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

SI-UBL 2.0 possède une entrée dédiée.

**Syntaxe:** UBL XML

Un fichier UBL n’est pas automatiquement SI-UBL 2.0. Vérifiez son identifiant de personnalisation et la correspondance nationale associée.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Aperçu et Chemins d’extraction). Le type de document est le type sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir via un mappage de facture ; testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `SI-UBL 2.0` | Facture |

## Visite vidéo

Cette courte vidéo présente le choix du format et la configuration pour les Pays-Bas.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_netherlands/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

- [🇳🇱 SI-UBL 2.0](si-ubl-2-0.md)
