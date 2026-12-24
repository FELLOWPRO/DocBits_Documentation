# DocBits MCP

La fonction professionnelle ne confère aucun droit. Il faut avoir accès aux paramètres et disposer d’un assistant activé. Dans le document, l’assistant de validation explique les champs bloquants. MCP utilise les droits du compte connecté.

[Exemples](examples.md) · [50 cas pratiques par tâche](../../practice/50-cases.md) · [Assistant de paramètres](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v1/fr.mp4" %}

DocBits expose un serveur **Model Context Protocol (MCP)** qui permet aux assistants IA de travailler avec vos documents, l'extraction, la recherche, les analyses et la configuration — directement depuis un chat ou une session de code. Tout client compatible MCP peut s'y connecter : **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex** ou toute intégration personnalisée.

Le serveur est monté sur l'API DocBits à l'adresse `/v3/mcp` et est limité à votre organisation — chaque appel s'exécute avec les autorisations de l'utilisateur (ou de la clé d'API) qui s'est connecté.

{% hint style="info" %}
**Point de terminaison — utilisez votre région (UE ou États-Unis) :**

- Production (UE) — `https://eu.api.docbits.com/v3/mcp`
- Production (États-Unis) — `https://us.api.docbits.com/v3/mcp`

Consultez [Installation et configuration](setup-and-configuration.md) pour la matrice complète des hôtes et la connexion avec OAuth.
{% endhint %}

## Que pouvez-vous faire ?

Avec DocBits MCP, un assistant peut, en votre nom :

- **Trouver et lire des documents** — lister, rechercher (texte intégral et par champs), ouvrir un document, lire son statut, ses journaux, ses images de page et son aperçu d'export
- **Travailler sur les données extraites** — lire les champs et tableaux extraits, corriger des valeurs de champs, extraire des tableaux avec l'IA, valider, approuver et exporter vers votre ERP
- **Interroger le tableau de bord** — exécuter des requêtes de tableau de bord en langage naturel et inspecter les capacités de recherche
- **Obtenir des analyses** — synthèses de direction, taux de réussite, tendances de volume, types de documents les plus fréquents et détail des tâches en attente
- **Gérer les factures électroniques (eDocs)** — lister les types de documents électroniques, tester et vérifier les e-documents, gérer les attributs d'extraction personnalisés
- **Lire et modifier la configuration** — préférences de l'organisation, types de documents, paramètres de champs, utilisateurs et cache
- **Vérifier l'état de santé** — santé de l'API et de Celery, utilisateur courant et informations sur l'API

## Aperçu des outils

DocBits MCP regroupe bien plus d'une centaine d'outils dans les catégories ci-dessous (le nombre exact augmente à chaque version ; votre assistant liste l'ensemble actuel). La plupart reflètent des points de terminaison REST DocBits existants ; consultez la [Référence de l'API](../../README.md) pour le détail des requêtes et des réponses. Un assistant choisit automatiquement l'outil adapté à partir de votre demande ; les tableaux constituent une carte de ce qui est disponible.

**Effet** indique si un outil lit seulement des données (*Lecture*) ou peut modifier quelque chose (*Écriture*). Les outils d'écriture modifient des documents, des paramètres ou des règles de votre organisation, ou lancent un traitement. **Paramètres principaux** cite les paramètres les plus importants ; `*` signale un paramètre obligatoire.

### Documents et traitement

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `list_documents` | Lister les documents de l'organisation (filtrable) | Lecture | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Ouvrir un document par ID ou par nom de fichier | Lecture<br>Lecture | `doc_id`\*<br>`name`\* |
| `upload_document` | Charger un nouveau document à traiter | Écriture | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Statut actuel d'un document dans le pipeline | Lecture | `doc_id`\* |
| `get_document_logs` | Entrées du journal de traitement d'un document | Lecture | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Parcourir page par page les journaux de service de l'organisation | Lecture | `page` |
| `restart_document` | Relancer le pipeline de traitement | Écriture | `doc_id`\* |
| `delete_document` | Supprimer un document | Écriture | `doc_id`\* |
| `get_pending_documents_count` | Nombre de documents en attente de validation | Lecture | – |

### Extraction et validation

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Lire les champs d'en-tête extraits | Lecture<br>Lecture | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Ouvrir un document comme le fait l'écran de validation ; récupérer le suivant dans la file | Lecture<br>Lecture | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Image de page pour les contrôles visuels | Lecture | `doc_id`\*, `page` |
| `update_document_fields` | Corriger ou définir des valeurs de champs | Écriture | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Exécuter les règles de validation des champs | Écriture | `doc_id`\* |
| `approve_document` | Approuver un document validé | Écriture | `doc_id`\*, `notes` |
| `validate_and_export` | Valider puis exporter vers l'ERP | Écriture | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Résumé des champs d'en-tête et des lignes rapprochées avant l'exportation ; ce n'est pas le fichier envoyé à l'ERP | Lecture | `doc_id`\* |

### Extraction de tableaux

Tout ce que l'écran de validation et les paramètres des colonnes de tableau permettent de faire avec les tableaux de lignes. Les outils de configuration modifient les types de documents de l'organisation ; les outils d'extraction et de correction travaillent sur un seul document ; les outils de règles enregistrent ce que DocBits a appris pour une mise en page reconnue.

#### Configuration

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `list_tables` | Tous les tableaux de lignes de l'organisation, y compris les tableaux par défaut hérités | Lecture | – |
| `get_table_config` | Colonnes d'un type de document, avec les indicateurs Required / Read Only / Hidden / Use AI | Lecture | `doc_type`\* |
| `create_table` | Ajouter un second tableau de lignes à un type de document | Écriture | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Retirer un tableau de lignes et ses colonnes d'un type de document ; les tableaux par défaut ne peuvent pas être supprimés | Écriture | `table_id`\* |
| `add_table_column` | Ajouter une colonne à un tableau | Écriture | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Retirer une colonne d'un tableau | Écriture | `column_id`\* |
| `set_ai_table_config` | Activer ou désactiver l'extraction de tableaux et l'extraction de tableaux par IA pour l'organisation et définir le mode vision (`off`, `vision`, `hybrid`, `auto`) | Écriture | `enabled`, `use_vision`, `vision_mode` |

#### Extraction

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `extract_table_ai` | Exécuter l'extraction de tableau par IA sur un document (texte ou vision) | Écriture | `doc_id`\*, `table_name` |
| `extract_table_only` | Extraire le tableau sans toucher aux champs d'en-tête (règles ou IA) | Écriture | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Extraction par règles à partir de coordonnées que vous transmettez, première étape d'un entraînement de tableau via l'API | Écriture | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Lire les tableaux de lignes extraits | Lecture | `doc_id`\*, `table_name` |

#### Correction

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Montrer l'effet d'une modification de mise en forme sur un tableau IA, sans enregistrer le document ni une règle | Lecture | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Remettre en forme un tableau IA : ajouter des instructions IA, remapper ou masquer des colonnes | Écriture | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | Appliquer la correction d'un utilisateur à un tableau IA ou à un tableau issu de règles | Écriture | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Changer quelle colonne extraite alimente quelle colonne configurée ; uniquement pour les tableaux issus de règles | Écriture | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Règles

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `list_table_rules` | Toutes les règles de tableau enregistrées qui s'appliquent à un document | Lecture | `doc_id`\* |
| `save_table_rules` | Enregistrer les règles de coordonnées issues de `extract_table_nonai` pour la mise en page reconnue | Écriture | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | Enregistrer le tableau final corrigé comme règle, afin que le document suivant de cette mise en page soit extrait de la même manière | Écriture | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | Supprimer les règles enregistrées pour la mise en page du document ; le document suivant de cette mise en page est de nouveau extrait par l'IA | Écriture | `doc_id`\* |

#### Rapport

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `get_table_extraction_report` | Comment le tableau d'un document, ou les tableaux d'un fournisseur, ont été extraits (règles, IA, modèle), avec un aperçu | Lecture | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Fournisseurs pour lesquels vous pouvez générer le rapport | Lecture | `limit`, `include_configuration` |
| `explain_table_extraction` | Expliquer comment le tableau IA d'un document a obtenu ses valeurs : configuration, exécution, mappage des colonnes et recommandations | Lecture | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Extraire un document d'un fournisseur avec les niveaux Full, Fast et Nexus et comparer les tableaux ; rien n'est enregistré, les appels IA sont facturables | Lecture | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Recherche et tableau de bord

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Recherche en texte intégral et par nom de fichier | Lecture<br>Lecture | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Requête de tableau de bord en langage naturel | Lecture | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Montrer comment une requête a été interprétée | Lecture | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Quelles fonctions de recherche l'organisation a activées | Lecture | – |
| `diagnose_document_search` | Pourquoi un document apparaît ou non pour une recherche donnée, recherche classique et texte intégral côte à côte | Lecture | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Si un document est présent dans les index de documents, de texte et vectoriel, et quand chacun a été écrit | Lecture | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | Lire les colonnes affichées sur le tableau de bord des documents | Lecture | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Pourquoi des documents nécessitent une intervention humaine et que modifier pour qu'il y en ait moins. Tous les outils ci-dessous sont en lecture seule, sauf `touchless_apply_change`, qui écrit exactement une modification de paramètre prévisualisée.

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `touchless_get_summary` | Tableau de bord touchless de l'organisation : combien de documents ont été traités sans intervention, par période et par segment | Lecture | `period`, `doc_type` |
| `touchless_list_segments` | Valeurs selon lesquelles vous pouvez segmenter les chiffres (fournisseur, type de document, …) | Lecture | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Fournisseurs classés selon le volume de travail manuel qu'ils génèrent | Lecture | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Pourquoi les documents d'un fournisseur s'arrêtent en attente d'une personne | Lecture | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | Un problème récurrent et les documents qu'il a touchés | Lecture | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Historique touchless complet d'un document | Lecture | `doc_id`\* |
| `touchless_explain_pipeline` | À quel endroit du pipeline un document ou un cluster s'est arrêté | Lecture | exactement un parmi `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Pourquoi le rapprochement des bons de commande a réussi ou échoué, avec le jeu de règles et le calcul des tolérances | Lecture<br>Lecture | exactement un parmi `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | Que modifier, et pas seulement ce qui a mal tourné | Lecture | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Modifications de paramètres qui augmenteraient le taux touchless, avec le gain attendu | Lecture | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Simuler une proposition : rien n'est écrit | Lecture | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Appliquer une proposition prévisualisée à l'organisation | Écriture | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | Ce que valait finalement une modification appliquée | Lecture | `change_id`\*, `window` |

Le cycle complet, de la détection d'un problème à la vérification d'une modification appliquée, est décrit sous [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Analyses et BI

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `get_executive_summary` | KPI de haut niveau de l'organisation | Lecture | `period` |
| `get_success_rates` | Taux touchless / de traitement direct | Lecture | `period` |
| `get_volume_trends` | Volume de documents dans le temps | Lecture | `period`, `step` |
| `get_top_document_types` | Types de documents les plus fréquents | Lecture | `period` |
| `get_pending_tasks_detail` | Détail du travail en attente | Lecture | `max_age_hours` |

### Documents électroniques (factures électroniques)

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Formats de factures électroniques pris en charge (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Lecture | – |
| `test_electronic_document` | Classer et extraire un exemple d'e-document | Lecture | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | Vérifier l'extraction des e-documents | Écriture<br>Lecture | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Gérer les attributs d'extraction personnalisés | Lecture<br>Écriture | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Données de référence

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `get_supplier_invoice` | Lire les données de facture fournisseur (BOD) enregistrées, par facture, fournisseur ou document | Lecture | exactement un parmi `invoice_id`, `supplier_id`, `document_id` |

### Configuration, administration et santé

| Outil | Description | Effet | Paramètres principaux |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Lire et modifier les préférences de l'organisation | Lecture<br>Lecture<br>Écriture | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | Inspecter la configuration des types de documents et des champs | Lecture<br>Lecture | –<br>`doc_type`\*, `profile` |
| `list_users` | Lister les utilisateurs de l'organisation | Lecture | – |
| `clear_org_cache` | Vider la configuration en cache | Écriture | – |
| `check_api_health`<br>`check_celery_health` | Santé des services | Lecture<br>Lecture | –<br>– |
| `get_current_user`<br>`get_api_info` | Identité et métadonnées de l'API | Lecture<br>Lecture | –<br>– |

Les clés pour l'extraction de documents figurent sous [Clés de préférence](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#cles-de-preference).

## Étapes suivantes

- [**Installation et configuration**](setup-and-configuration.md) — connecter Claude Code, Gemini CLI ou Codex (avec connexion ou clé d'API)
- [**Exemples**](examples.md) — ce que les clients demandent réellement à l'assistant
- [**Documents électroniques (eDocs)**](../edocs-mcp/README.md) — approfondissement sur les outils eDoc : inspecter/tester le traitement des factures électroniques et gérer les règles d'extraction/d'aperçu personnalisées (même point de terminaison, même connexion)
- [**Workflows et cartes (DocFlow)**](docflow-mcp/README.md) — gérer les workflows avancés et les cartes partenaires

{% hint style="info" %}
**Un seul MCP pour tout.** Les outils eDoc et les outils **Workflows et cartes (DocFlow)** s'exécutent sur le **même** point de terminaison `api.docbits.com/v3/mcp` avec la même connexion DocBits. Les outils DocFlow y apparaissent avec le préfixe `docflow_` (par exemple `docflow_list_workflows`) ; la page DocFlow les documente sous leur nom simple. Il reste possible de se connecter directement à l'hôte DocFlow, mais ce n'est plus nécessaire.
{% endhint %}

[Configurer DocBits avec Claude ou Codex](configuration-with-claude-or-codex.md) : connexion, prompts, aperçus, modifications versionnées, contrôles et retour arrière.
