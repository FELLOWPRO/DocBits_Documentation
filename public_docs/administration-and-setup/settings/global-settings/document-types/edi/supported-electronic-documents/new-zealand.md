---
description: "PINT A-NZ possède des entrées de règles de facture et d’avoir partagées avec l’Australie."
---

# Nouvelle-Zélande

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour la Nouvelle-Zélande, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante de Nouvelle-Zélande.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

PINT A-NZ possède des entrées de règles de facture et d’avoir partagées avec l’Australie.

**Syntaxe:** UBL XML

Le libellé de famille actif ne comporte pas de numéro de publication PINT fixe. Vérifiez les identifiants de personnalisation et de profil ; la transmission réseau est une intégration distincte.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Aperçu et Chemins d’extraction). Le type de document est le type sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir via un mappage de facture ; testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `PINT A-NZ` | Avoir |
| `PINT A-NZ` | Facture |

## Visite vidéo

Cette courte vidéo présente le choix du format et la configuration pour la Nouvelle-Zélande.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_new_zealand/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

