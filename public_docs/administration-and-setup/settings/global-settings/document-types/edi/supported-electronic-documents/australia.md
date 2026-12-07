---
description: "PINT A-NZ possède des entrées de règles de facture et d’avoir partagées avec la Nouvelle-Zélande."
---

# Australie

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour l’Australie, quelles versions et syntaxes les entrées couvrent, et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique australienne entrante.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

PINT A-NZ possède des entrées de règles de facture et d’avoir partagées avec la Nouvelle-Zélande.

**Syntaxe :** UBL XML

Le libellé de famille actif ne comporte pas de numéro de publication PINT fixe. Vérifiez les identifiants de personnalisation et de profil ; la transmission réseau est une intégration distincte.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Aperçu et Chemins d’extraction). Le type de document est le type sous lequel la configuration est recherchée. Une transformation peut tout de même classer un avoir via un mappage de facture ; testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `PINT A-NZ` | Avoir |
| `PINT A-NZ` | Facture |

## Présentation vidéo

Cette courte vidéo présente le choix du format et la configuration pour l’Australie.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc** et recherchez le libellé exact du format dans le tableau ci-dessus. La procédure générale, y compris le test et l’activation sécurisée, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

* [🇦🇺 AUNZ PINT](aunz-pint.md)
* [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
* [🇦🇺 PINT A-NZ](pint-a-nz.md)
