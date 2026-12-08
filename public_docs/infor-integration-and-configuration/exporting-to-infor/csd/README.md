# Intégration avec Infor CSD

Infor CSD signifie **Infor CloudSuite Distribution**, également appelé **Distribution SX.e** dans sa documentation. Ce guide concerne une intégration de factures par ION/BOD.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-fr.png" alt="Schéma des données de référence vers DocBits, des factures vers LN ou CSD et de l’interface distincte du portail fournisseurs."><figcaption><p>Schéma général. L’intégration et son résultat doivent être validés dans l’environnement convenu.</p></figcaption></figure>

## Périmètre et prérequis

CSD fournit à DocBits les vendors, commandes et réceptions convenus. DocBits transmet les factures validées via la transformation ION approuvée. Le guide d’[import fournisseurs BOD](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md) décrit le destinataire DocBits ; vérifiez le document publié par CSD et son mapping.

Il n’existe pas de sélection d’export CSD distincte parmi les types décrits ici. Ne choisissez pas M3 ou LN au seul motif qu’il s’agit d’un autre ERP Infor. Confirmez société, organisation/sous-organisation, vendors existants, mappings, destinataire, usage d’IDM et traitement des erreurs.

## Configurer et vérifier

1. Préparez l’[endpoint ION](../creating-an-ion-api-endpoint.md), les [identifiants](../creating-an-ion-api-file.md) et le [mapping BOD](../creating-a-bod-mapping-file.md).
2. Configurez le flux DocBits, la transformation convenue et le destinataire CSD. `CaptureDocument` ne devient pas automatiquement une facture CSD.
3. Dans **Paramètres → Traitement des documents → Export**, sélectionnez **Infor ION** ou **Infor IDM + ION BOD** avec IDM. Fournissez les identifiants et mappings appropriés.
4. Contrôlez la destination avant d’enregistrer et d’activer. Testez une facture hors production et vérifiez le dossier **Vendor Invoice Center Entry**, DocBits, ION et IDM si utilisé.

## Factures sans commande

CSD propose **Allow Invoices Without Purchase Orders** dans **Vendor Setup → eCommerce → Process Invoice Settings**. Si ce réglage est désactivé, une facture sans commande peut être rejetée sans création dans Vendor Invoice Center Entry. Le réglage d’un enregistrement ship-from est prioritaire lorsqu’il existe. Confirmez le processus avec l’administration CSD ; voir les [descriptions d’Infor](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

Vérifiez aussi le type de facture, les comptes et les dimensions. Suivez la [liste de contrôle](../integration-checklist.md) et contrôlez l’ERP avant de renouveler un envoi.

## Portail fournisseurs

L’intégration des factures ne fournit pas à elle seule la création ou modification des vendors depuis le portail. Voir [Portail fournisseurs et Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

[Mappings d’export pour Infor LN et CSD](../export-mapping-for-ln-and-csd.md)
