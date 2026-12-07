---
description: Prise en charge du document électronique URUGUAY CFE dans DocBits (générique, CFE 24, CFE 25 et e-Factura)
---

# 🇺🇾 URUGUAY CFE

Utilisez cette page lorsque des fournisseurs uruguayens envoient des documents fiscaux électroniques (CFE) au format XML. DocBits lit le XML et l’utilise pour l’aperçu et les champs de la facture. Cette page couvre l’entrée CFE générique, les versions de schéma 24 et 25 ainsi que e-Factura.

{% hint style="info" %}
Confirmez la version de schéma CFE de votre fichier et utilisez l’entrée correspondante. La lecture d’un fichier ne transmet rien à la DGI, et un fichier lu avec succès ne prouve pas que la DGI l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Uruguay |
| **Types de documents** | e-Facture, e-Ticket, avoir, note de débit |
| **Format** | XML |
| **Norme** | CFE (Comprobante Fiscal Electrónico) |

Le type de document avoir dispose de sa propre page : [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Entrées et versions

| Libellé exact du format | Signification | Types de documents |
| --- | --- | --- |
| `URUGUAY CFE` | Entrée générique. CFE est la norme uruguayenne de document fiscal électronique, réglementée par la DGI (Dirección General Impositiva). Elle couvre e-Factura (type 111), e-Ticket (type 101) et leurs variantes d’avoir et de note de débit. | e-Facture, e-Ticket, avoir, note de débit |
| `URUGUAY CFE 24` | Version de schéma 24. Utilisée par de nombreux documents existants ; comprend les champs exigés par la DGI, tels que le CAE (Código de Autorización Electrónico). | e-Facture, avoir |
| `URUGUAY CFE 25` | Version de schéma 25, avec des règles de validation et des exigences de champs mises à jour pour les documents transmis à la DGI. | e-Facture, avoir |
| `URUGUAY E-FACTURA` | Le type de document facture électronique au sein de CFE (type 111), utilisé pour les transactions B2B formelles entre entités inscrites au RUT. | e-Facture |

## Comment DocBits le traite

Pour les factures, chaque entrée dispose de la classification, de la transformation, de l’aperçu et des chemins d’extraction. Le [guide Uruguay](uruguay.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Limites

* Avoirs : pour `URUGUAY E-FACTURA` et `URUGUAY E-NOTA CREDITO`, la liste de règles ne comporte qu’une entrée de classification pour les avoirs. Aucun composant dédié de transformation, d’aperçu ou d’extraction n’a été signalé pour les avoirs. Une correspondance partagée ou de repli peut s’appliquer ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Aperçu d'une facture Uruguay CFE dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Uruguay CFE</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Uruguay](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)
