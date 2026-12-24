# Quel chemin d'extraction a été utilisé ?

« Pourquoi ce tableau ressemble-t-il à cela ? » : on y répond en déterminant *ce que* DocBits a fait pour ce document : règles enregistrées, tableau AI, quel niveau d'IA, et à quel endroit cela a échoué. Cette page est la liste de contrôle que le support et les partenaires utilisent avant de modifier la moindre configuration.

## 1. Regardez les onglets sur l'écran de validation

Ouvrez le document et regardez les onglets au-dessus du tableau des éléments de ligne :

| Ce que vous voyez | Chemin |
|---|---|
| Des lignes dans l'onglet **Tableau extrait** | Chemin basé sur des règles. Le fournisseur dispose d'un tableau entraîné ; les lignes proviennent des règles de coordonnées enregistrées et l'IA n'est pas intervenue (sauf pour les colonnes marquées *Utiliser l'IA*). |
| Des lignes dans l'onglet **Tableau extrait par IA**, champ *Étiquettes* en dessous | Chemin IA. Aucune règle enregistrée ne correspondait ; l'extraction de tableau par IA a produit les lignes, avec le niveau d'IA de l'organisation ou celui défini pour ce fournisseur sous *More Settings* → *Modèle AI basé sur le fournisseur*. |
| L'onglet **TABLEAU EXTRAIT IA** est grisé, info-bulle *IA de Table Désactivée : Une table personnalisée est en cours d'utilisation.* | Ce document n'a pas de tableau IA. Soit des règles enregistrées ont produit le tableau, soit l'IA n'en a renvoyé aucun. L'info-bulle est la même dans les deux cas ; vérifiez les lignes de l'autre onglet. |
| Aucun onglet de tableau | Les deux paramètres de tableau sont désactivés pour l'organisation ; rien n'a extrait le tableau. |
| *Aucun article de commande trouvé* | Le chemin s'est exécuté mais n'a trouvé aucune ligne (pas de texte lisible, pas de tableau sur la page, ou les règles ne correspondaient pas à cette mise en page). |

Les champs d'en-tête portent leur propre icône de source à côté de la valeur. Le texte apparaît au survol de l'icône. Il décrit le champ d'en-tête, pas le tableau.

| Texte de l'icône | D'où vient la valeur |
|---|---|
| *Reconnu par l'IA* | L'IA a lu la valeur dans le document. |
| *Découvert par une règle apprise* | DocBits a appris la valeur à partir d'un document ou d'un choix antérieur. |
| *Règle apprise* | Une règle d'extraction enregistrée a lu la valeur à la position apprise. |
| *Extrait de la facture électronique* | La valeur provient des données XML ou EDI du document, elle n'a pas été lue sur la page. |
| *Calculé à partir d'autres champs* | DocBits a calculé la valeur. |
| *Données de référence renseignées* | La valeur provient des données de référence. Un texte plus précis peut nommer la table de données ou indiquer que la valeur vient du bon de commande. |
| *Non enregistré* | Aucune source n'a été enregistrée pour cette valeur. |

## 2. Vérifiez la configuration du fournisseur

* **Settings → Document Processing → Classification and Extraction → Modèle d'IA** : le tableau sous le sélecteur liste chaque fournisseur disposant d'un modèle ou d'un entraînement enregistré. Un fournisseur de cette liste avec des *données d'entraînement* a des règles enregistrées ; *réinitialiser les données d'entraînement* les supprime.
* **Settings → Document Processing → OCR Settings** : *Utiliser l'E-Text si disponible* et *Utiliser les données IA pour les tableaux* changent le texte que l'extraction voit. Un fournisseur peut remplacer le réglage E-Text sous *More Settings* sur l'écran de validation.
* **Settings → Document Processing → Document Types → Colonnes de tableau** : indicateurs Masquée, Obligatoire et *Utiliser l'IA*. Une colonne masquée n'est jamais remplie ; une colonne *Utiliser l'IA* est remplie par l'IA même pour les fournisseurs disposant de règles.

## 3. Reproduire sans l'interface (API / MCP)

Avec un accès API ou MCP, vous pouvez poser les mêmes questions par programmation :

| Question | Outil |
|---|---|
| Qu'a extrait DocBits au total ? | `get_document(doc_id)` : statut et `extracted_data` complet avec champs d'en-tête et tableaux. |
| Ce tableau a-t-il été produit par l'IA ? | `get_extracted_tables(doc_id)` : chaque tableau porte `is_ai_table: true/false`. |
| Que donnent les règles, que donne l'IA ? | `get_table_extraction_report(doc_id, mode="nonai")`, puis de nouveau avec `mode="ai"` ; le rapport montre la structure configurée, les lignes extraites et l'aperçu de la page pour chaque chemin. Comparez les deux. |
| Quelle exécution a produit le tableau, avec quels paramètres ? | `extraction_evidence` dans la réponse de `get_table_extraction_report(doc_id)` : `saved_document_runs` contient les traces enregistrées avec le document, `report_runs` les exécutions faites pour ce rapport, `current_organization_policy` le réglage actuel. Pour les documents anciens, `historic_evidence_available` peut valoir `false` ; l'exécution enregistrée est alors inconnue. |
| Comment les tableaux de ce fournisseur sont-ils extraits en général ? | `get_table_extraction_report(supplier_number="…", scope="supplier")`, sans `doc_id` : vue d'ensemble des documents du fournisseur, à limiter si besoin avec `start_date`, `end_date` et `limit`. |
| Quelles colonnes sont configurées, avec quels indicateurs ? | `get_table_config(doc_type)` |
| Le niveau d'IA a-t-il une incidence ? | `compare_table_extraction_models(supplier_number, doc_id)` exécute Full, Fast et Nexus sur le même document du fournisseur. Rien n'est enregistré ; les appels IA sont facturables. |
| Refaire l'extraction sur ce document | `extract_table_ai(doc_id)` (IA) ou `restart_document(doc_id)` (pipeline complet). |
| Qu'a consigné le pipeline pour ce document ? | `get_document_logs(doc_id)` |

Les outils du DocBits MCP sont décrits sous [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md).

## 4. Lisez les journaux

Ouvrez **Paramètres → Système et administration**. Selon votre DocBits, le menu affiche l'une des deux pages suivantes :

* **Journalisation des activités** affiche les événements des services DocBits. Filtrez par nom de fichier ou ID du document dans *Rechercher dans les journaux* et utilisez le filtre *Service*.
* **Activité et audit** remplace la Journalisation des activités. Dans l'onglet *Système*, *Problèmes avec les documents* indique ce qui a échoué et pour quel document. Cette page n'a ni recherche dans les journaux ni filtre par service.

Si vous avez configuré une connexion DocBits MCP, `get_document_logs(doc_id, hours=24, services="api-celery,extraction-service")` renvoie les lignes de journal de ces services, quelle que soit la page affichée dans votre menu. Sans `hours`, la recherche ne remonte qu'à une heure ; le maximum est de 168 heures.

Pour une question de tableau :

* Les étapes du document s'exécutent dans `api-celery`, l'extraction de tableau dans `extraction-service` et la reconnaissance de texte dans les services dont le nom commence par `ocr`. Si vous ne regardez que le service `api`, elles vous échappent. Le filtre *Service* ne propose que les services qui ont consigné quelque chose pour votre organisation au cours des 30 derniers jours.
* Une exécution normale consigne, dans l'ordre : document reçu → OCR / E-Text → classification → extraction des champs → extraction du tableau (recherche des règles, puis IA si aucune règle ne correspond) → validation → changement de statut. L'étape qui manque ou qui signale une erreur est celle à examiner.

## 5. Trancher : configuration, données ou bug

| Symptôme | Cause la plus probable | Étape suivante |
|---|---|---|
| Tableau correct pour le fournisseur A, erroné pour le fournisseur B, même type de document | Propre à la mise en page : la mise en page de B n'a pas de règles, ou d'anciennes règles qui ne lui correspondent plus | Entraînez une fois le tableau de B (ou supprimez les règles de B pour que l'IA prenne le relais). |
| Tableau erroné pour tous les fournisseurs depuis une certaine date | Un paramètre d'organisation a changé (niveau d'IA, extraction structurée, vision, colonnes de tableau) | Comparez les paramètres avec la date du changement ; redémarrez un document pour confirmer. |
| Même document : chemin des règles vide, chemin IA correct | Les règles ne correspondent pas à cette variante de mise en page | Réentraînez avec ce document, ou supprimez les règles. |
| Même document : les deux chemins vides | Pas de texte lisible (scan sans texte OCR, PDF image uniquement) | Vue OCR sur l'écran de validation ; activez l'E-Text si le PDF a une couche de texte ; essayez une autre version d'OCR. |
| Une colonne erronée sur chaque ligne, le reste correct | Mappage de colonne ou indicateur *Utiliser l'IA* | Paramètres des colonnes de tableau ; remappez dans l'entraînement de tableau. |
| Lignes manquantes aux sauts de page ou après un sous-total | Mise en page que l'IA ou les règles n'ont pas suivie | Entraînez le tableau avec un document multipage ; ajoutez une étiquette telle que *« le tableau continue en page 2 »*. |
| Étape d'extraction absente des journaux, document bloqué en *running* | Infrastructure (file d'attente des workers), pas la configuration | Vérifiez les tâches en attente (`get_pending_tasks_detail` via MCP) et contactez le support avec l'ID du document. |

## Que transmettre au support

* L'ID du document et l'organisation
* L'onglet qui contient les lignes (Tableau extrait / Tableau extrait par IA / aucun) et le niveau d'IA utilisé
* Si le fournisseur dispose de règles enregistrées et la date de leur dernier enregistrement
* Un exemple de document où cela fonctionne et un où cela ne fonctionne pas, si vous avez les deux

## Pages associées

* [Dépannage de l'extraction de table](table-extraction-troubleshoot.md) : qualité d'extraction, OCR, E-Text, messages sur le tableau
* [Champs de ligne de formation / Formation de table](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md)
* [Tableau AI](../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Journalisation des activités](../../../administration-and-setup/settings/log-settings/README.md)

**Quelle méthode a extrait la valeur ?** · [Diagnostic](../../../practice/50-cases.md#set-6)
