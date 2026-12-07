---
description: "Peru CPE possède des entrées génériques, UBL 2.0 et UBL 2.1. Factura Electronica est un autre libellé."
---

# Pérou

Cette page répertorie les formats de documents électroniques du Pérou configurés dans DocBits, les libellés de format exacts à rechercher dans les paramètres et les composants de configuration disponibles pour chacun. La manière de vérifier et de tester un format est décrite dans la [vue d’ensemble](README.md#verifier-un-format-dans-votre-organisation).

[Tous les pays et périmètre de prise en charge](README.md)

## Vidéo explicative du pays

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/fr.mp4" %}

[Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/fr.vtt)

## Variantes et limites de version

Peru CPE possède des entrées génériques, UBL 2.0 et UBL 2.1. Factura Electronica est un autre libellé.

**Syntaxe:** UBL XML

Sélectionnez la version UBL et la structure réelles du document. Le traitement d’un fichier ne prouve pas son acceptation par la SUNAT.

Les tableaux reflètent une vérification de la configuration d’octobre 2026. Ils répertorient les règles et composants de configuration disponibles, sans certifier chaque fichier, exigence légale ou déploiement en production. Voir [comment lire la matrice des composants](README.md#lire-la-matrice-des-composants-sur-les-pages-par-pays).

## Matrice des règles et composants examinés

| Libellé exact du format | Type de document | Composants disponibles (C / T / P / E) |
| --- | --- | --- |
| `PERU CPE` | `INVOICE` | C / T / P / E |
| `PERU CPE UBL 2.0` | `INVOICE` | C / T / P / E |
| `PERU CPE UBL 2.1` | `INVOICE` | C / T / P / E |
| `PERU FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = classification, T = Transformation, P = Aperçu, E = Chemins d’extraction. Un tiret signifie qu’aucun composant dédié n’a été signalé pour ce format et ce type de document. Détails : [lire la matrice des composants](README.md#lire-la-matrice-des-composants-sur-les-pages-par-pays).

## Trouver la correspondance dans DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-peru-fr.png" alt="Liste E-Doc dans les paramètres avec PERU CPE UBL 2.1 et ses composants de configuration"><figcaption><p>Le format représentatif dans la liste E-Doc avec ses composants de configuration. Les autres versions figurent dans la matrice.</p></figcaption></figure>

## Tester avant le déploiement

Testez un fichier source représentatif avant de vous appuyer sur un format, comme décrit dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation) et [Vérifications d’acceptation](README.md#acceptance-checks).

## Référence de format associée

- [🇵🇪 PERU CPE](peru-cpe.md)
- [🇵🇪 PERU CPE UBL 2.0](peru-cpe.md)
- [🇵🇪 PERU CPE UBL 2.1](peru-cpe.md)
- [🇵🇪 PERU FACTURA ELECTRONICA](peru-cpe.md)
