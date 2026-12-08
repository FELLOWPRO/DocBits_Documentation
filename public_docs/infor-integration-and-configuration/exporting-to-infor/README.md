# Export vers Infor

DocBits échange des données avec Infor M3, LN et CSD. Choisissez l’ERP et le sens des données avant de configurer la connexion.

| ERP | Factures | Fournisseurs |
| --- | --- | --- |
| M3 | API M3 ou flux ION/BOD approuvé. | Le [modèle de portail M3](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) utilise les programmes MI de M3. |
| [Infor LN](ln/README.md) | API de facturation LN ou flux ION/BOD approuvé. | Importer les fournisseurs existants ; convenir séparément de l’écriture depuis le portail. |
| [Infor CSD](csd/README.md) | Flux ION/BOD avec transformation et destinataire convenus. | Importer les vendors existants ; convenir séparément de l’écriture depuis le portail. |

**ERP → DocBits** importe fournisseurs, commandes et réceptions nécessaires au rapprochement. **DocBits → ERP** transmet des factures pour des fournisseurs existants. **Portail → ERP** crée ou modifie les données de référence via une interface dédiée.

IDM stocke les documents ; ION transporte les messages. Aucun ne prouve à lui seul l’acceptation d’une facture par l’ERP. Utilisez la [liste de contrôle LN et CSD](integration-checklist.md).
