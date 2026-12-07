---
description: "India GST E-Invoice et GST CreditNote possèdent des entrées distinctes."
---

# Inde

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour l’Inde, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante d’Inde.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

India GST E-Invoice et GST CreditNote possèdent des entrées distinctes.

**Syntaxe:** XML

L’adaptateur documenté traite du XML SignedInvoice. Ne supposez pas que du JSON IRP brut, une image QR ou un PDF numérisé suit le même chemin d’extraction.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Aperçu et Chemins d’extraction). Le type de document est le type sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir via un mappage de facture ; testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `INDIA GST CREDITNOTE` | Avoir |
| `INDIA GST E-INVOICE` | Facture |

## Visite vidéo

Cette courte vidéo présente le choix du format et la configuration pour l’Inde.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_india/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

- [🇮🇳 India GST E-Invoice](india-gst-e-invoice.md)
