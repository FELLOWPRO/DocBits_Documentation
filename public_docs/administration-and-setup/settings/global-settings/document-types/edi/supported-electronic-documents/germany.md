---
description: "XRechnung possède treize versions de 1.0 à 3.0.2, chacune en CII et en UBL (26 libellés de version et de syntaxe), plus des entrées d’avoir CII distinctes pour les trois dernières versions. ZUGFeRD comprend des profils historiques et des entrées 2.5 CII et UBL."
---

# Allemagne

Utilisez ce guide pour voir quels formats de facture électronique DocBits a configurés pour l’Allemagne, quelles versions et syntaxes les entrées couvrent et où les trouver dans les paramètres. Il indique ce qu’il faut vérifier avant de tester une facture électronique entrante d’Allemagne.

[Tous les pays et périmètre de prise en charge](README.md)

## Variantes et limites de version

XRechnung possède treize libellés de version de 1.0 à 3.0.2, chacun en CII et en UBL. ZUGFeRD comprend des profils historiques et des entrées 2.5 CII et UBL.

**Syntaxe:** CII / UBL / PDF + XML

La syntaxe, la version de publication et le profil sont des choix distincts. Ne déduisez pas une publication Factur-X du marqueur commun 1p0.

## Formats et composants

Chaque format du tableau dispose des quatre composants configurés (reconnaissance, Transformation, Aperçu et Chemins d’extraction). Le type de document est le type sous lequel la configuration est recherchée. Une Transformation peut néanmoins classer un avoir via un mappage de facture ; testez donc un avoir et vérifiez le type de document enregistré.

### XRechnung

XRechnung est la norme allemande de facturation électronique pour les organismes publics et leurs fournisseurs. Elle repose sur EN 16931 et existe en deux syntaxes, **CII** et **UBL**. DocBits dispose d’un libellé de format pour chaque version ci-dessous dans les deux syntaxes (26 libellés). Pour les versions 3.0, 3.0.1 et 3.0.2, le format CII dispose en outre d’une entrée distincte pour les avoirs, soit 29 libellés au total.

| Version | Description | CII | UBL | Avoir CII | Remarque pratique |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Première version | Oui | Oui | - | Conservée pour les documents historiques. |
| 1.1 | Première version | Oui | Oui | - | Conservée pour les documents historiques. |
| 1.2 | Première version | Oui | Oui | - | Conservée pour les documents historiques. |
| 1.2.1 | Première version | Oui | Oui | - | Conservée pour les documents historiques. |
| 1.2.2 | Première version | Oui | Oui | - | Conservée pour les documents historiques. |
| 2.0 | Restructuration majeure avec règles de validation mises à jour | Oui | Oui | - | Génération précédente. |
| 2.0.1 | Version corrective de 2.0 | Oui | Oui | - | Génération précédente. |
| 2.1 | Règles de validation Schematron renforcées | Oui | Oui | - | Génération précédente. |
| 2.2 | Règles métier supplémentaires | Oui | Oui | - | Génération précédente. |
| 2.3 | Alignement sur Peppol | Oui | Oui | - | Génération précédente. |
| 3.0 | Génération actuelle, alignée sur les dernières évolutions d’EN 16931 | Oui | Oui | Oui | À utiliser pour les nouveaux documents, sauf si votre fournisseur envoie une version antérieure. |
| 3.0.1 | Version de maintenance de 3.0 (corrections, règles métier et validation Schematron mises à jour) | Oui | Oui | Oui | Même famille que 3.0. |
| 3.0.2 | Version de maintenance de 3.0 (corrections, règles métier et validation Schematron mises à jour) | Oui | Oui | Oui | Même famille que 3.0. |

La version utilisée par un fournisseur est déclarée dans le XML (identifiant de personnalisation). Utilisez la version figurant dans le fichier, et non celle que vous attendez, pour retrouver le libellé de format correspondant. Le libellé à rechercher dans les paramètres a la forme `XRECHNUNG <version> <CII ou UBL>`, par exemple `XRECHNUNG 3.0.2 UBL`.

Le mappage des champs et la configuration sont décrits dans la [vue d’ensemble XRechnung](../xrechnung/README.md) et sous [XRechnung Field Mapping](../xrechnung/mapping-xrechnung-in-docbits/README.md).

#### Aperçus par défaut

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Aperçu DocBits par défaut d’une facture XRechnung en syntaxe CII"><figcaption><p>Aperçu DocBits par défaut d’une facture XRechnung CII (la présentation de l’aperçu est identique pour toutes les versions).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Aperçu DocBits par défaut d’une facture XRechnung en syntaxe UBL"><figcaption><p>Aperçu DocBits par défaut d’une facture XRechnung UBL (la présentation de l’aperçu est identique pour toutes les versions).</p></figcaption></figure>

### Documents de commande XRechnung

| Format | Type de document |
| --- | --- |
| `XRECHNUNG ORDER` | Commande |
| `XRECHNUNG ORDER RESPONSE` | Confirmation de commande |

### ZUGFeRD et autres

| Format | Type de document |
| --- | --- |
| `EDNA UTILITY CII` | Facture |
| `ZUGFERD 1.0 BASIC` | Facture |
| `ZUGFERD 1.0 COMFORT` | Facture |
| `ZUGFERD 1.0 EXTENDED` | Facture |
| `ZUGFERD 2.2` | Facture |
| `ZUGFERD 2.3.2` | Facture |
| `ZUGFERD 2.4` | Facture |
| `ZUGFERD 2.5 CII` | Facture |
| `ZUGFERD 2.5 UBL` | Facture |

<details>

<summary>Libellés de configuration supplémentaires</summary>

Ces libellés possèdent des entrées de configuration, mais aucune règle de reconnaissance autonome. Une famille générique ou une identification plus précise peut sélectionner un chemin compatible. Leur seule présence ne prouve pas la détection automatique de cette publication ou de ce profil.

* `ZUGFERD 1.0`
* `ZUGFERD 2.1 BASIC`
* `ZUGFERD 2.1 BASIC WL`
* `ZUGFERD 2.1 EN16931`
* `ZUGFERD 2.1 EXTENDED`
* `ZUGFERD 2.1 MINIMUM`
* `ZUGFERD 2.2 BASIC`
* `ZUGFERD 2.2 BASIC WL`
* `ZUGFERD 2.2 EN16931`
* `ZUGFERD 2.2 EXTENDED`
* `ZUGFERD 2.2 MINIMUM`
* `ZUGFERD 2.3`
* `ZUGFERD 2.3 BASIC`
* `ZUGFERD 2.3 BASIC WL`
* `ZUGFERD 2.3 EN16931`
* `ZUGFERD 2.3 EXTENDED`
* `ZUGFERD 2.3 MINIMUM`
* `ZUGFERD 2.3.2 BASIC`
* `ZUGFERD 2.3.2 BASIC WL`
* `ZUGFERD 2.3.2 EN16931`
* `ZUGFERD 2.3.2 EXTENDED`
* `ZUGFERD 2.3.2 MINIMUM`
* `ZUGFERD 2.4 BASIC`
* `ZUGFERD 2.4 BASIC WL`
* `ZUGFERD 2.4 EN16931`
* `ZUGFERD 2.4 EXTENDED`
* `ZUGFERD 2.4 MINIMUM`
* `ZUGFERD 2.5 CII BASIC`
* `ZUGFERD 2.5 CII BASIC WL`
* `ZUGFERD 2.5 CII EN16931`
* `ZUGFERD 2.5 CII EXTENDED`
* `ZUGFERD 2.5 CII MINIMUM`
* `ZUGFERD 2.5 UBL BASIC`
* `ZUGFERD 2.5 UBL BASIC WL`
* `ZUGFERD 2.5 UBL EN16931`
* `ZUGFERD 2.5 UBL EXTENDED`
* `ZUGFERD 2.5 UBL MINIMUM`

</details>

Pour les règles relatives aux numéros de version de Factur-X et ZUGFeRD, consultez [Factur-X / ZUGFeRD : ne pas inventer de version de publication](README.md#factur-x--zugferd--ne-pas-inventer-de-version-de-publication).

## Visite vidéo

Cette courte vidéo présente le choix du format et la configuration pour l’Allemagne.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/fr.mp4" %}

## Vérifier un format dans votre organisation

Conservez le XML d’origine (ou le PDF avec son XML intégré) et relevez-y la version ou le profil déclaré. Ouvrez ensuite **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc** et recherchez le libellé exact du format indiqué dans le tableau ci-dessus. La procédure générale, y compris les tests et l’activation en toute sécurité, est décrite dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation). La signification des composants est expliquée sous [Bien lire la matrice de prise en charge](README.md#bien-lire-la-matrice-de-prise-en-charge).

## Référence de format associée

<details>

<summary>Pages détaillées de chaque format</summary>

* [🇩🇪 XRECHNUNG, toutes les versions de 1.0 à 3.0.2 (CII et UBL)](germany.md#xrechnung)
* [Vue d’ensemble et configuration de ZUGFeRD](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>
