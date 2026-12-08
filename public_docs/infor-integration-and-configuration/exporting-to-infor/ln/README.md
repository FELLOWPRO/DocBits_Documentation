# Intégration avec Infor LN

DocBits peut importer les fournisseurs et commandes de LN et exporter des factures vers LN. L’écriture des fournisseurs depuis le portail est une intégration distincte.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-fr.png" alt="Schéma des données de référence vers DocBits, des factures vers LN ou CSD et de l’interface distincte du portail fournisseurs."><figcaption><p>Schéma général. L’intégration et son résultat doivent être validés dans l’environnement convenu.</p></figcaption></figure>

## Flux et prérequis

Importez les fournisseurs et commandes existants avec le [guide d’import LN](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md). Incluez les réceptions si le processus l’exige.

Confirmez l’environnement, les sociétés financière et logistique, l’organisation/sous-organisation DocBits et les identifiants fournisseurs. Vérifiez devise, taxes, comptes, dimensions et références de commande, ligne et réception.

## Configurer les factures

1. Ouvrez **Paramètres → Traitement des documents → Export** pour le document et la sous-organisation concernés.
2. Pour l’API LN, sélectionnez **Infor IDM + LN** et fournissez les identifiants ION, le mapping IDM et le mapping LN. L’opération est `ExternalInvoiceRegistration` ; consultez l’[exemple de mapping](example-export-ln/README.md).
3. Pour BOD, utilisez **Infor ION** ou **Infor IDM + ION BOD**, le mapping BOD approuvé et le flux LN destinataire. Voir [Configuration LN](ln-configuration.md).
4. Vérifiez et enregistrez. Testez une facture hors production, puis contrôlez DocBits, ION/IDM si utilisés et LN.

Un mapping d’API LN n’est pas un mapping BOD. La [liste de contrôle](../integration-checklist.md) couvre les champs, les tests et le diagnostic. Pour HTTP 500, consultez le [guide des erreurs LN](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Portail fournisseurs

Exporter une facture ne crée pas son fournisseur. Le modèle M3 appelle notamment `CRS620MI` ; changer son URL ne le transforme pas en interface LN. Voir [Portail fournisseurs et Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

[Mappings d’export pour Infor LN et CSD](../export-mapping-for-ln-and-csd.md)
