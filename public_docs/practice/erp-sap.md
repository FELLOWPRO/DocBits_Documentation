# SAP · Configuration et recette

Convenez du code société, du fournisseur, du code taxe et de la référence externe. Faites confirmer cette référence dans le mandant de test SAP.

Confirmez l’interface et les champs obligatoires avec l’équipe SAP. Ce test ne suppose aucun connecteur particulier.

1. **Périmètre** — Définissez l’organisation de test, les rôles et les critères mesurables. Testez aussi un refus d’accès avec un compte standard. [Configuration et recette](implementation.md)
2. **Données de base** — Comparez le fournisseur et la ligne de commande aux données de base. Associez numéro, devise et taxe aux champs cibles. [Planifier votre intégration API DocBits](../advanced-functions-and-tools/api-integration/README.md)
3. **Correspondance** — `inv-4711` → `PO-45001234` → 3 000,00 EUR · [Planifier votre intégration API DocBits](../advanced-functions-and-tools/api-integration/README.md) · [Vérifier une facture en 5 minutes](invoice-check.md)
4. **Test** — Testez un cas conforme et un écart. Notez les valeurs attendues et obtenues et l’identifiant externe. En cas d’échec, arrêtez et rétablissez la dernière configuration validée. [Importer et exporter des données avec l’API DocBits](../advanced-functions-and-tools/api-integration/import-and-export.md) · [Diagnostic par symptôme](diagnosis.md)

Comparez la cible, l’heure et l’identifiant externe avant tout nouvel envoi. [Flux du document](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
