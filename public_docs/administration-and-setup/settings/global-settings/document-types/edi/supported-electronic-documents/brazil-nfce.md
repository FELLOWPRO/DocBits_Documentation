---
description: Support du document électronique BRAZIL NFC-E dans DocBits
---

# 🇧🇷 BRAZIL NFC-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Avant de vous fier à ce format.** Le Brésil compte plusieurs familles de documents aux schémas différents : NF-e (marchandises, modèle 55), NFC-e (commerce de détail, modèle 65), CT-e (transport, modèle 57) et NFS-e (services). Choisissez la page qui correspond au code de modèle ou à l’espace de noms de votre fichier. Vue d’ensemble du pays : [Brésil](brazil.md).
{% endhint %}

| Propriété | Valeur |
|-----------|--------|
| **Pays / Région** | Brésil |
| **Types de documents** | Facture consommateur (Nota Fiscal de Consumidor Eletrônica) |
| **Format** | XML |
| **Standard** | NFC-e 4.0 (facture consommateur au détail / point de vente) |
| **Langue** | `pt_BR` |

La NFC-e (Nota Fiscal de Consumidor Eletrônica, `<mod>65</mod>`) est la facture électronique brésilienne pour les ventes au détail aux consommateurs finaux. Elle partage le schéma XML de la NF-e (espace de noms `nfeProc`) mais utilise le code modèle 65. Les documents NFC-e utilisent généralement un CPF (numéro fiscal individuel) pour l'acheteur à la place d'un CNPJ, et n'incluent pas de PIS/COFINS par ligne pour les transactions de vente au détail simples.

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

| Composant | Statut |
|-----------|--------|
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

Ce sont les étapes que DocBits fournit pour ce format. Elles ne certifient ni une signature numérique ni l’acceptation par une autorité fiscale ou un réseau. Testez des fichiers représentatifs de vos propres partenaires commerciaux avant la mise en service.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/brazil-nfe-preview.png" alt="Exemple d’aperçu d’une NF-e brésilienne dans DocBits"><figcaption><p>Exemple d’aperçu d’une NF-e brésilienne. La NFC-e partage le schéma XML de la NF-e ; DocBits l’affiche donc avec le même type de mise en page.</p></figcaption></figure>

## Correspondance des champs

Les tableaux indiquent où DocBits lit chaque valeur dans le fichier XML (colonne XPath). La plupart des lecteurs n’ont besoin que de la première et de la dernière colonne : le champ DocBits et sa remarque.

### Champs d'en-tête

| Champ DocBits | XPath source | Remarques |
|---|---|---|
| `invoice_id` | `//*[local-name()='ide']/*[local-name()='nNF']` | Numéro de la Nota Fiscal |
| `invoice_date` | `//*[local-name()='ide']/*[local-name()='dhEmi']` | ISO 8601 avec décalage BRT |
| `currency` | Fixe : `BRL` | Toujours Real brésilien |
| `total_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vNF']` | Valeur totale de la NFC-e |
| `net_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vProd']` | Sous-total des produits |
| `tax_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vICMS']` | Total de la taxe ICMS |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']` | Nom du détaillant |
| `supplier_id` | `//*[local-name()='emit']/*[local-name()='CNPJ']` ou `CPF` | CNPJ ou CPF |
| `buyer_name` | `//*[local-name()='dest']/*[local-name()='xNome']` | Nom du consommateur |
| `buyer_id` | `//*[local-name()='dest']/*[local-name()='CPF']` ou `CNPJ` | CPF (individuel) ou CNPJ |

### Table des lignes (`INVOICE_TABLE`)

Chemin de ligne : `//*[local-name()='det']`

| Colonne | XPath relatif | Remarques |
|---|---|---|
| `POSITION` | `@nItem` | Numéro de séquence de la ligne |
| `ITEM_CODE` | `*[local-name()='prod']/*[local-name()='cProd']` | Code produit |
| `DESCRIPTION` | `*[local-name()='prod']/*[local-name()='xProd']` | Description du produit |
| `NCM_CODE` | `*[local-name()='prod']/*[local-name()='NCM']` | Classification douanière NCM |
| `CFOP_CODE` | `*[local-name()='prod']/*[local-name()='CFOP']` | Code d'opération fiscal |
| `UNIT` | `*[local-name()='prod']/*[local-name()='uCom']` | Unité de mesure |
| `QUANTITY` | `*[local-name()='prod']/*[local-name()='qCom']` | Quantité commerciale |
| `UNIT_PRICE` | `*[local-name()='prod']/*[local-name()='vUnCom']` | Prix unitaire |
| `TOTAL_AMOUNT` | `*[local-name()='prod']/*[local-name()='vProd']` | Total de la ligne |
| `ICMS_AMOUNT` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='vICMS']` | Taxe ICMS par ligne |
| `VAT_RATE` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='pICMS']` | Taux ICMS (%) |

## Règle de classification

DocBits détecte les documents BRAZIL NFC-E via le motif `<mod>65</mod>` dans le XML de l'espace de noms `http://www.portalfiscal.inf.br/nfe`.

## Liens connexes

- [BRAZIL NF-E](brazil-nfe.md)
- [BRAZIL CT-E](brazil-cte.md)
- [BRAZIL NFS-E](brazil-nfse.md)
- [Documents électroniques pris en charge](./)
