---
description: "Factur-X possède des entrées génériques et propres à certaines publications, notamment 1.0.05, 1.08 et 1.09. VRBL FR CIUS 1.0 est distinct."
---

# France

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour la France, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante de France.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

Factur-X possède des entrées génériques et propres à certaines publications, notamment 1.0.05, 1.08 et 1.09. VRBL FR CIUS 1.0 est distinct.

**Syntaxe:** CII / PDF + XML

Le marqueur XML 1p0 et Factur-X XMP Version 1.0 n’identifient pas une version de publication. Conservez le libellé générique lorsque la publication est inconnue.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Aperçu et Chemins d’extraction). Le type de document est le type sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir via un mappage de facture ; testez donc un avoir et vérifiez le type de document enregistré.

| Format | Type de document |
| --- | --- |
| `FACTURX` | Facture |
| `FACTURX 1.0.05 - ZUGFERD 2.1` | Facture |
| `FACTURX 1.0.05 BASIC` | Facture |
| `FACTURX 1.0.05 EN16931` | Facture |
| `FACTURX 1.0.05 EXTENDED` | Facture |
| `FACTURX 1.08 - ZUGFERD 2.4` | Facture |
| `FACTURX 1.09 - ZUGFERD 2.5` | Facture |
| `VRBL FR CIUS 1.0` | Facture |

<details>

<summary>Libellés de configuration supplémentaires</summary>

Ces libellés possèdent des entrées de configuration, mais aucune règle de reconnaissance autonome. Une famille générique ou une identification plus précise peut sélectionner un chemin compatible. Leur seule présence ne prouve pas la détection automatique de cette publication ou de ce profil.

* `FACTURX 1.0.05 BASIC WL`
* `FACTURX 1.0.05 MINIMUM`
* `FACTURX 1.0.06 BASIC`
* `FACTURX 1.0.06 BASIC WL`
* `FACTURX 1.0.06 EN16931`
* `FACTURX 1.0.06 EXTENDED`
* `FACTURX 1.0.06 MINIMUM`
* `FACTURX 1.0.07 BASIC`
* `FACTURX 1.0.07 BASIC WL`
* `FACTURX 1.0.07 EN16931`
* `FACTURX 1.0.07 EXTENDED`
* `FACTURX 1.0.07 MINIMUM`
* `FACTURX 1.0.07.2 - ZUGFERD 2.3.2`
* `FACTURX 1.0.07.2 BASIC`
* `FACTURX 1.0.07.2 BASIC WL`
* `FACTURX 1.0.07.2 EN16931`
* `FACTURX 1.0.07.2 EXTENDED`
* `FACTURX 1.0.07.2 MINIMUM`
* `FACTURX 1.08 BASIC`
* `FACTURX 1.08 BASIC WL`
* `FACTURX 1.08 EN16931`
* `FACTURX 1.08 EXTENDED`
* `FACTURX 1.08 MINIMUM`
* `FACTURX 1.09 BASIC`
* `FACTURX 1.09 BASIC WL`
* `FACTURX 1.09 EN16931`
* `FACTURX 1.09 EXTENDED`
* `FACTURX 1.09 MINIMUM`

</details>

Pour les règles relatives aux numéros de version de Factur-X et ZUGFeRD, consultez [Factur-X / ZUGFeRD : ne pas inventer de version de publication](README.md#factur-x--zugferd--ne-pas-inventer-de-version-de-publication).

## Visite vidéo

Cette courte vidéo présente le choix du format et la configuration pour la France.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_france/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

- [🇫🇷 FACTURX](facturx.md)
- [🇫🇷 FACTURX 1.09 - ZUGFERD 2.5](facturx-1-09-zugferd-2-5.md)
