# Exemples

Une fois DocBits MCP connecté (voir [Installation et configuration](setup-and-configuration.md)), vous parlez à votre assistant en langage courant — il choisit pour vous les bons outils DocBits. Voici des situations réalistes vécues par des clients, avec le type d’invite que vous saisiriez et les outils que l’assistant utilise en arrière-plan.

{% hint style="info" %}
Ces exemples fonctionnent de la même manière dans Claude Code, Gemini CLI et Codex — les invites sont en langage naturel, pas des commandes.
{% endhint %}

## Obtenir de l’aide dans le chat DocBits

Ouvrez les **Paramètres** de DocBits et cliquez sur l’**ampoule**. Posez une courte question sur la page concernée et appuyez sur **Entrée**. Le nom de l’outil est facultatif. Ces captures montrent la navigation dans une organisation de test et ne prouvent pas qu’un outil MCP a été exécuté.

Votre rôle oriente la question. Le chat nécessite l’accès aux paramètres et l’activation de l’assistant. Seuls les administrateurs de l’organisation peuvent confirmer les modifications proposées. Si vous n’avez pas accès au chat, transmettez la question à votre administrateur. Dans un document, l’assistant de validation explique les champs bloquants sans pouvoir modifier les paramètres.

### Client · des factures manquent

> Où vérifier les échecs des imports FTP et le délai entre tentatives ? Ne montre pas les données de connexion et ne modifie rien.

Ouvrez **Importer** et demandez où consulter les erreurs FTP. Cliquez sur **Ouvrir le paramètre** pour vérifier la connexion et la dernière importation. L’absence d’erreur d’authentification ne garantit pas la réussite de l’importation.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-fr.png" alt="Assistant de configuration · Où vérifier les échecs des imports FTP et le délai entre tentatives ?" width="375"><figcaption><p>Assistant de configuration · Où vérifier les échecs des imports FTP et le délai entre tentatives ?</p></figcaption></figure>

### Consultant junior · configurer les avoirs

> Où trouver les paramètres des champs des avoirs (CREDIT_NOTE) ? Montre le lien sans rien modifier.

Dans **Types de documents**, demandez où trouver les champs des avoirs. Ouvrez la carte **Champs** et vérifiez le groupe concerné avant de créer un champ.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-fr.png" alt="Assistant de configuration · Où trouver les paramètres des champs des avoirs (CREDIT_NOTE) ?" width="375"><figcaption><p>Assistant de configuration · Où trouver les paramètres des champs des avoirs (CREDIT_NOTE) ?</p></figcaption></figure>

### Consultant senior · vérifier une règle

> Où est le journal d’exécution des règles de validation personnalisées (Rule Execution Log) ? Montre le lien sans rien modifier.

Ouvrez le journal indiqué et recherchez l’exécution à partir de l’identifiant du document. Identifiez la règle qui a signalé le champ avant d’envisager une modification.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-fr.png" alt="Assistant de configuration · Où est le journal d’exécution des règles de validation personnalisées (Rule Execution Log) ?" width="375"><figcaption><p>Assistant de configuration · Où est le journal d’exécution des règles de validation personnalisées (Rule Execution Log) ?</p></figcaption></figure>

### Consultant senior · écart sur un bon de commande

> Où consulter les tolérances de quantité et de prix unitaire pour le rapprochement des commandes (PO Matching) ? Ne modifie rien.

Ouvrez les paramètres du type de document. Comparez les tolérances de quantité et de prix unitaire avec le document. Vérifiez l’unité de mesure avant de modifier les seuils.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-fr.png" alt="Assistant de configuration · Où consulter les tolérances de quantité et de prix unitaire pour le rapprochement des commandes (PO Matching) ?" width="375"><figcaption><p>Assistant de configuration · Où consulter les tolérances de quantité et de prix unitaire pour le rapprochement des commandes (PO Matching) ?</p></figcaption></figure>

### Administrateur de l’organisation · modifier l’extraction des codes QR

> Propose de désactiver l’extraction des codes QR (QR_CODE_EXTRACTION). Montre-moi la modification à confirmer.

Demandez à l’assistant de montrer ce qui changerait si vous désactiviez l’extraction des codes QR. Le nom technique est facultatif. **Ouvrir le paramètre** affiche la page. **Appliquer** ouvre l’aperçu.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-fr.png" alt="Administrateur de l’organisation · modifier l’extraction des codes QR" width="375"><figcaption><p>Administrateur de l’organisation · modifier l’extraction des codes QR</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-fr.png" alt="Aperçu de l’extraction des codes QR pour toute l’organisation" width="375"><figcaption><p>Aperçu de l’extraction des codes QR pour toute l’organisation</p></figcaption></figure>

Vérifiez l’organisation et le passage de l’état **activé à désactivé**. Si vous annulez, comme ici, la valeur reste inchangée. Confirmez uniquement après vérification et approbation. Relisez la valeur, puis vérifiez le délai d’annulation si cette option est proposée.

## Regarder les exemples vidéo

Voir [DocBits MCP en pratique](video-examples/README.md) : travail quotidien, administration, planification de Workflow et analyses Infor avec graphiques et briefings matinaux.

## Trier la file de travail

> *« Combien de documents attendent une validation, et de quels types sont-ils ? »*

Utilise `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. L’assistant résume l’arriéré et peut détailler n’importe quel document.

> *« Montre-moi les factures qui ont échoué aujourd’hui et dis-moi pourquoi. »*

Utilise `search_documents` / `query_document_dashboard` + `get_document_logs` pour trouver les documents en erreur et expliquer l’échec à partir des journaux.

## Trouver et inspecter un document

> *« Ouvre la facture INV-2026-00231 et montre les champs extraits et les lignes. »*

Utilise `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. L’assistant renvoie les données d’en-tête et le tableau, et peut récupérer l’image de la page avec `get_page_image` si vous voulez voir la source.

> *« Cherche tous les documents du fournisseur “ACME GmbH” du mois dernier pour plus de 10 000 €. »*

Utilise `search_documents` / `query_document_dashboard` avec des filtres par champ.

## Corriger et approuver

> *« Sur le document 84213, mets le numéro de bon de commande à 4500098123 et la date d’échéance au 2026-07-15, puis valide-le. »*

Utilise `update_document_fields` puis `validate_document`. L’assistant signale les éventuelles erreurs de validation afin que vous puissiez les corriger.

> *« Valide et exporte le document 84213 vers l’ERP, mais montre-moi d’abord l’aperçu de l’export. »*

Utilise `get_export_preview`, puis `validate_and_export` une fois que vous avez confirmé.

## Corriger une extraction de tableau

> *« Le tableau des lignes de ce bon de livraison comporte deux lignes manquantes : réextrais-le avec l’IA, masque la colonne *Charges* et conserve cela pour les prochains bons de livraison ayant cette mise en page. »*

Utilise `extract_table_ai` pour relancer le tableau IA sur le document, `apply_ai_table_formatting` pour masquer la colonne, et `save_table_training_rules` pour enregistrer le résultat pour la mise en page reconnue ; le prochain bon de livraison ayant cette mise en page sera extrait de la même manière. `get_extracted_tables` affiche le tableau final. Utile pour les documents où l’extraction par règles a manqué des lignes.

## Analyses et rapports

> *« Donne-moi une synthèse de direction pour ce mois : tendance du volume, taux sans intervention et les 5 principaux types de documents. »*

Utilise `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Idéal pour un point rapide à la direction sans ouvrir le Dashboard.

## Facturation électronique (eDocs)

> *« Quels formats de facture électronique sont activés chez nous, et ce fichier ZUGFeRD s’extrait-il correctement ? »*

Utilise `list_electronic_document_types` + `test_electronic_document`, puis `verify_electronic_documents` pour confirmer les champs extraits.

## Modifications de configuration

> *« Active l’extraction des QR codes pour notre organisation et confirme que la préférence est bien définie. »*

Utilise `set_preference` (qui vide automatiquement le cache) + `get_preference` pour confirmer. Les clés pour l'extraction de documents figurent sous [Clés de préférence](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#cles-de-preference).

> *« Liste nos types de documents et montre les paramètres de champs de “Invoice”. »*

Utilise `list_document_types` + `get_field_settings`.

## Vérifier les paramètres et diagnostiquer les erreurs avec MCP

Consultez les outils proposés par votre connexion. Leur disponibilité dépend de la version, des autorisations et des modules actifs. Les captures indiquent où contrôler les résultats dans DocBits. Confirmez chaque modification séparément, y compris une annulation.

### Quels types de documents seraient modifiés ?

> Affiche les paramètres des avoirs et un aperçu des modifications. Attends mon accord.

![Types de documents avec commandes distinctes pour l’activation et l’extraction](../../.gitbook/assets/doctypes-activation-20261207-fr.png)

Vérifiez la ligne et le bouton concernés. Si la valeur actuelle change, demandez un nouvel aperçu.

| Tâche|Outils MCP |
| --- | --- |
| Rechercher un paramètre|`find_setting` propose des paramètres. `run_config_checks` vérifie la configuration. `search_docs` consulte l’aide publique. |
| Modifier une valeur|`apply_setting` affiche un aperçu. Après accord, `confirm_setting_change` enregistre la valeur. `undo_setting_change` rétablit la valeur précédente. |
| Modifier des paramètres liés|Vérifiez la portée avec `preview_settings_action`. Confirmez avec `confirm_settings_action` et utilisez `undo_settings_action` pour une annulation autorisée. |

### Pourquoi des imports manquent-ils ?

> Compare les échecs par e-mail et FTP sans révéler les données de connexion ni modifier les paramètres.

![Options d’import FTP pour la sélection des fichiers et les nouvelles tentatives](../../.gitbook/assets/import-ftp-wizard-options-20261207-fr.png)

Vérifiez ici le motif du nom de fichier et le délai entre deux tentatives. Le résumé de connexion omet les chemins et les motifs.

| Tâche|Outils MCP |
| --- | --- |
| Contrôler les sources|`read_import_email` liste les boîtes de réception. `read_import_ftp` indique l’état FTP et les échecs. Comparez avec le dernier import réussi. |

### Pourquoi ce champ est-il signalé ?

> Montre les résultats enregistrés pour cette facture. Teste une règle sans enregistrer de modification.

![Journal d’exécution des règles avec filtres par document et résultat](../../.gitbook/assets/rule-execution-logs-page-20261207-fr.png)

Dans NOVA, recherchez l’exécution avec l’identifiant du document. Une règle active n’a pas forcément été exécutée.

| Tâche|Outils MCP |
| --- | --- |
| Vérifier les résultats|`list_validation_rules` liste les règles du type de document. `explain_document_rules` explique les résultats enregistrés. |
| Tester une règle|Transmettez `document_id` et soit `rule_id`, soit `rule` à `test_validation_rule`. Consultez séparément les propositions d’amélioration avec `list_improvement_requests`. |

### Pourquoi le rapprochement a-t-il échoué ?

> Vérifie la réception de la commande et indique les écarts récurrents pour ce fournisseur. Conserve les tolérances actuelles.

![Paramètres de rapprochement avec tolérances de quantité et de prix unitaire](../../.gitbook/assets/doc-type-settings-po-card-20261207-fr.png)

Vérifiez l’unité de mesure avant d’envisager une tolérance supérieure.

| Tâche|Outils MCP |
| --- | --- |
| Vérifier l’import|`get_po_sync_status` recherche le numéro exact de commande. `read_po_matching` affiche les paramètres de rapprochement. |
| Détecter les tendances|`touchless_get_po_match_patterns` utilise `supplier_key` pour analyser les échecs de rapprochement automatique résolus manuellement au cours des 90 derniers jours. |

## Santé et diagnostics

> *« L’API DocBits et le worker de traitement sont-ils opérationnels en ce moment ? Avec quel compte suis-je connecté ? »*

Utilise `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Conseils

- **Soyez précis sur le document** — un ID ou un nom de fichier exact est le plus rapide ; sinon, l’assistant commencera par une recherche.
- **Demandez un aperçu avant d’exporter** — `get_export_preview` affiche un résumé des champs d’en-tête et des lignes rapprochées avant que `validate_and_export` ne lance l’exportation. Ce n’est pas le fichier envoyé à l’ERP.
- **Les autorisations s’appliquent** — l’assistant ne peut faire que ce que votre utilisateur ou clé d’API DocBits est autorisé à faire. Les approbations et les exports respectent votre rôle et vos ACL.
- **Prudence en production** — le MCP agit sur des données réelles. Sur les environnements client/production, privilégiez les actions de lecture et d’aperçu et confirmez avant d’approuver, d’exporter ou de supprimer.
