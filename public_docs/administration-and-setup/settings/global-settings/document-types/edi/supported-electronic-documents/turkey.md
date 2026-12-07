---
description: "Turkey E-Fatura et E-Arsiv sont des familles configurées distinctes."
---

# Turquie

Cette page répertorie les formats de documents électroniques de la Turquie que DocBits a configurés, les libellés exacts à rechercher dans les paramètres et les composants de configuration disponibles pour chacun. La manière de vérifier et de tester un format est décrite dans la [vue d’ensemble](README.md#verifier-un-format-dans-votre-organisation).

[Tous les pays et périmètre de prise en charge](README.md)

## Vidéo explicative du pays

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_turkey/v2/fr.mp4" %}

[Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_turkey/v2/fr.vtt)

## Variantes et limites de version

Turkey E-Fatura et E-Arsiv sont des familles configurées distinctes.

**Syntaxe:** UBL XML

Vérifiez le profil source et la structure du document. Le libellé de famille n’identifie pas chaque version UBL-TR et ne démontre pas la transmission via la plateforme fiscale.

Les tableaux reflètent une vérification de la configuration d’octobre 2026. Ils répertorient les règles et composants de configuration disponibles, sans certifier chaque fichier, exigence légale ou déploiement en production. Voir [comment lire la matrice des composants](README.md).

## Matrice des règles et composants examinés

| Libellé exact du format | Type de document | Composants disponibles (C / T / P / E) |
| --- | --- | --- |
| `TURKEY E-ARSIV` | `INVOICE` | C / T / P / E |
| `TURKEY E-FATURA` | `INVOICE` | C / T / P / E |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. Un tiret signifie qu’aucun composant dédié n’a été signalé pour ce format et ce type de document. Détails : [lire la matrice des composants](README.md).

## Trouver la correspondance dans DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-turkey-fr.png" alt="Liste E-Doc dans les paramètres affichant TURKEY E-FATURA et ses composants de configuration"><figcaption><p>Le format représentatif dans la liste E-Doc avec ses composants de configuration. Les autres versions figurent dans la matrice.</p></figcaption></figure>

## Tester avant le déploiement

Testez un fichier source représentatif avant de vous appuyer sur un format, comme décrit dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation) et dans les [vérifications d’acceptation](README.md).

## Référence de format associée

- [🇹🇷 TURKEY E-ARSIV](turkey-e-arsiv.md)
- [🇹🇷 TURKEY E-FATURA](turkey-e-fatura.md)
