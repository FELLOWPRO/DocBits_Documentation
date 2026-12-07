---
description: "Le catalogue comprend Fapiao, E-Fapiao, General VAT Invoice et Special VAT Invoice."
---

# Chine

Cette page répertorie les formats de documents électroniques de la Chine configurés dans DocBits, les libellés de format exacts à rechercher dans les paramètres et les composants de configuration disponibles pour chacun. La manière de vérifier et de tester un format est décrite dans la [vue d’ensemble](README.md#verifier-un-format-dans-votre-organisation).

[Tous les pays et périmètre de prise en charge](README.md)

## Vidéo explicative du pays

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/fr.mp4" %}

[Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/fr.vtt)

## Variantes et limites de version

Le catalogue comprend Fapiao, E-Fapiao, General VAT Invoice et Special VAT Invoice.

**Syntaxe:** XML

L’adaptateur documenté utilise l’espace de noms XML urn:china:tax:fapiao:1.0. Ne supposez pas que chaque fichier OFD natif, PDF ou export de plateforme fiscale respecte ce contrat.

Les tableaux reflètent une vérification de la configuration d’octobre 2026. Ils répertorient les règles et composants de configuration disponibles, sans certifier chaque fichier, exigence légale ou déploiement en production. Voir [comment lire la matrice des composants](README.md#lire-la-matrice-des-composants-sur-les-pages-par-pays).

## Matrice des règles et composants examinés

| Libellé exact du format | Type de document | Composants disponibles (C / T / P / E) |
| --- | --- | --- |
| `CHINA E-FAPIAO` | `INVOICE` | C / T / P / E |
| `CHINA FAPIAO` | `INVOICE` | C / T / P / E |
| `CHINA GENERAL VAT INVOICE` | `INVOICE` | C / T / P / E |
| `CHINA SPECIAL VAT INVOICE` | `INVOICE` | C / T / P / E |

C = classification, T = Transformation, P = Aperçu, E = Chemins d’extraction. Un tiret signifie qu’aucun composant dédié n’a été signalé pour ce format et ce type de document. Détails : [lire la matrice des composants](README.md#lire-la-matrice-des-composants-sur-les-pages-par-pays).

## Trouver la correspondance dans DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-china-fr.png" alt="Liste E-Doc dans les paramètres avec CHINA GENERAL VAT INVOICE et ses composants de configuration"><figcaption><p>Le format représentatif dans la liste E-Doc avec ses composants de configuration. Les autres versions figurent dans la matrice.</p></figcaption></figure>

## Tester avant le déploiement

Testez un fichier source représentatif avant de vous appuyer sur un format, comme décrit dans [Vérifier un format dans votre organisation](README.md#verifier-un-format-dans-votre-organisation) et [Vérifications d’acceptation](README.md#acceptance-checks).

## Référence de format associée

- [🇨🇳 China Fapiao](china-fapiao.md)
