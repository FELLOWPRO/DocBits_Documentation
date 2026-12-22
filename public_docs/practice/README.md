# Que voulez-vous faire dans DocBits ?

[Vérifier une facture en 5 minutes](invoice-check.md) · [20 exemples de recherche](search-examples.md) · [Diagnostic par symptôme](diagnosis.md) · [Configuration et recette](implementation.md)

[Votre première facture en 15 minutes](first-invoice.md) · [50 cas pratiques par tâche](50-cases.md) · [Exemples](../advanced-functions-and-tools/docbits-mcp/examples.md)

## Quel est le problème ?

**Facture introuvable** · Contrôlez les filtres et le dernier import réussi avant de renvoyer le fichier. [Importation](../administration-and-setup/settings/document-processing/import/README.md)

**Champ en rouge** · Comparez le texte OCR à l’original, puis identifiez la règle concernée. [Journaux d'exécution des règles](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**Écart sur la commande** · Vérifiez numéro, fournisseur et unité. Sur 118 EUR, si 50 EUR sont rapprochés, il reste 68 EUR. [Écran de Correspondance des Bons de Commande](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**Approbation en attente** · Vérifiez l’étape en cours dans l’historique puis la délégation si elle est disponible. [Historique de l'approbation](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Export incertain** · Comparez la destination, l’heure et l’identifiant externe avant de relancer l’export. [Liste de contrôle des intégrations LN et CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Accès et modifications

La fonction professionnelle ne confère aucun droit. Il faut avoir accès aux paramètres et disposer d’un assistant activé. Dans le document, l’assistant de validation explique les champs bloquants. MCP utilise les droits du compte connecté.

[Contrôle d'Accès](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Assistant de paramètres](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Client · Retrouver et vérifier une facture <a href="#role-1" id="role-1"></a>

Vérifiez l’organisation et le statut de la facture. Ouvrez le document et comparez la zone signalée à l’original. Si vous ne pouvez pas accéder aux paramètres, transmettez l’identifiant du document et l’heure à votre administrateur.

[Votre première facture en 15 minutes](first-invoice.md) · [Recherche Rapide Globale](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Écran de validation](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Écran de Correspondance des Bons de Commande](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[Client · des factures manquent](50-cases.md#chat-1)

## Consultant junior · Configurer un type de document <a href="#role-2" id="role-2"></a>

Pour un avoir, vérifiez le type actif, le groupe de champs et les données de référence. Testez le champ obligatoire avec et sans commande, puis sans numéro de facture. Gardez le brouillon inactif jusqu’à la recette.

[Activation](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Ajout et Édition de Champs](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Réglages des données de base](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Règles de validation personnalisées](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Importation](../administration-and-setup/settings/document-processing/import/README.md)

[Consultant junior · configurer les avoirs](50-cases.md#chat-2)

## Consultant senior · Localiser une erreur <a href="#role-3" id="role-3"></a>

Repérez la première étape inattendue à l’aide de l’identifiant, de l’heure et de la version de la règle. Comparez une facture correcte du même fournisseur. Contrôlez séparément unité, quantité et prix.

[Journaux d'exécution des règles](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [Quel chemin d'extraction a été utilisé ?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [Guide de diagnostic d'exportation de l'API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [Liste de contrôle des intégrations LN et CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Consultant senior · vérifier une règle](50-cases.md#chat-3)

## Administrateur de l’organisation · Contrôler les accès et les opérations <a href="#role-4" id="role-4"></a>

Vérifiez chaque jour les imports et exports en attente. Chaque semaine, regroupez les erreurs par source et règle. Chaque mois, contrôlez les droits des groupes et les délégations. Notez l’organisation, la valeur initiale et l’effet attendu de chaque changement.

[Assistant de paramètres : ce que peut faire le chat](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Contrôle d'Accès](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Délégation des approbations](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Journaux et historique](../administration-and-setup/setup/testing/testing-module/logs.md)

[Administrateur de l’organisation · modifier l’extraction des codes QR](50-cases.md#chat-5)

Demandez à l’assistant de montrer ce qui changerait si vous désactiviez l’extraction des codes QR. Le nom technique est facultatif. **Ouvrir le paramètre** affiche la page. **Appliquer** ouvre l’aperçu.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-fr.png" alt="Aperçu de l’extraction des codes QR pour toute l’organisation" width="375"><figcaption><p>Aperçu de l’extraction des codes QR pour toute l’organisation</p></figcaption></figure>

Vérifiez l’organisation et le passage de l’état **activé à désactivé**. Si vous annulez, comme ici, la valeur reste inchangée. Confirmez uniquement après vérification et approbation. Relisez la valeur, puis vérifiez le délai d’annulation si cette option est proposée.

## Partenaire · Préparer la recette client <a href="#role-5" id="role-5"></a>

Vérifiez l’environnement, l’organisation et les modules activés. Utilisez des documents fictifs. Notez le résultat attendu, le résultat obtenu, la version et le responsable. Vérifiez groupes et références pour chaque organisation.

[Automatisation des Tests de Factures avec DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Modèles](../administration-and-setup/setup/testing/testing-module/templates.md) · [Entrées](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Journaux et historique](../administration-and-setup/setup/testing/testing-module/logs.md)

## Trois scénarios d’approbation à tester

Testez le seuil exact et le plus petit montant supérieur. [Cas Advanced : acheminement des factures](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

Si la délégation est disponible, testez avant, pendant et après l’absence. [Délégation des approbations](../end-user-and-partner-section/end-user-section/approval-delegation.md)

À deux niveaux, vérifiez les destinataires par centre de coûts et leur ordre. Si une affectation manque, signalez le problème et bloquez l’export. [Configurer et tester les approbations de factures](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Approbation en deux étapes avec des tables de décision](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/965640b7c7fad209/index.html?v=short-workflow-two-step)

Aucun résultat ? Indiquez dans le ticket la recherche, la page, la langue et le résultat attendu. Retirez les données clients et les identifiants de connexion des captures. [Créer un ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
