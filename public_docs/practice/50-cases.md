# 50 cas pratiques par tâche

Les captures proviennent d’une organisation de test avec accès administrateur. Les profils illustrent des tâches. Les 45 autres questions renvoient à des guides et ne présentent pas de réponse enregistrée du chat.

## Cinq questions avec les réponses réelles du chat

Ouvrez les **Paramètres** de DocBits et cliquez sur l’**ampoule**. Posez une courte question sur la page concernée et appuyez sur **Entrée**. Le nom de l’outil est facultatif. Ces captures montrent la navigation dans une organisation de test et ne prouvent pas qu’un outil MCP a été exécuté.

Votre rôle oriente la question. Le chat nécessite l’accès aux paramètres et l’activation de l’assistant. Seuls les administrateurs de l’organisation peuvent confirmer les modifications proposées. Si vous n’avez pas accès au chat, transmettez la question à votre administrateur. Dans un document, l’assistant de validation explique les champs bloquants sans pouvoir modifier les paramètres.

Date des exemples de chat · 12.12.2026 · NOVA 11.36.8 / 11.36.9 · [Exemples](../advanced-functions-and-tools/docbits-mcp/examples.md)

### 01 · Client · des factures manquent <a href="#chat-1" id="chat-1"></a>

> Où vérifier les échecs des imports FTP et le délai entre tentatives ? Ne montre pas les données de connexion et ne modifie rien.

Ouvrez **Importer** et demandez où consulter les erreurs FTP. Cliquez sur **Ouvrir le paramètre** pour vérifier la connexion et la dernière importation. L’absence d’erreur d’authentification ne garantit pas la réussite de l’importation.

<figure><img src="../.gitbook/assets/mcp-assistant-a04-20261212-fr.png" alt="Assistant de configuration · Où vérifier les échecs des imports FTP et le délai entre tentatives ?" width="375"><figcaption><p>Assistant de configuration · Où vérifier les échecs des imports FTP et le délai entre tentatives ?</p></figcaption></figure>

### 02 · Consultant junior · configurer les avoirs <a href="#chat-2" id="chat-2"></a>

> Où trouver les paramètres des champs des avoirs (CREDIT\_NOTE) ? Montre le lien sans rien modifier.

Dans **Types de documents**, demandez où trouver les champs des avoirs. Ouvrez la carte **Champs** et vérifiez le groupe concerné avant de créer un champ.

<figure><img src="../.gitbook/assets/mcp-assistant-a03-20261212-fr.png" alt="Assistant de configuration · Où trouver les paramètres des champs des avoirs (CREDIT_NOTE) ?" width="375"><figcaption><p>Assistant de configuration · Où trouver les paramètres des champs des avoirs (CREDIT_NOTE) ?</p></figcaption></figure>

### 03 · Consultant senior · vérifier une règle <a href="#chat-3" id="chat-3"></a>

> Où est le journal d’exécution des règles de validation personnalisées (Rule Execution Log) ? Montre le lien sans rien modifier.

Ouvrez le journal indiqué et recherchez l’exécution à partir de l’identifiant du document. Identifiez la règle qui a signalé le champ avant d’envisager une modification.

<figure><img src="../.gitbook/assets/mcp-assistant-u04-20261212-fr.png" alt="Assistant de configuration · Où est le journal d’exécution des règles de validation personnalisées (Rule Execution Log) ?" width="375"><figcaption><p>Assistant de configuration · Où est le journal d’exécution des règles de validation personnalisées (Rule Execution Log) ?</p></figcaption></figure>

### 04 · Consultant senior · écart sur un bon de commande <a href="#chat-4" id="chat-4"></a>

> Où consulter les tolérances de quantité et de prix unitaire pour le rapprochement des commandes (PO Matching) ? Ne modifie rien.

Ouvrez les paramètres du type de document. Comparez les tolérances de quantité et de prix unitaire avec le document. Vérifiez l’unité de mesure avant de modifier les seuils.

<figure><img src="../.gitbook/assets/mcp-assistant-s11-20261212-fr.png" alt="Assistant de configuration · Où consulter les tolérances de quantité et de prix unitaire pour le rapprochement des commandes (PO Matching) ?" width="375"><figcaption><p>Assistant de configuration · Où consulter les tolérances de quantité et de prix unitaire pour le rapprochement des commandes (PO Matching) ?</p></figcaption></figure>

### 05 · Administrateur de l’organisation · modifier l’extraction des codes QR <a href="#chat-5" id="chat-5"></a>

> Propose de désactiver l’extraction des codes QR (QR\_CODE\_EXTRACTION). Montre-moi la modification à confirmer.

Demandez à l’assistant de montrer ce qui changerait si vous désactiviez l’extraction des codes QR. Le nom technique est facultatif. **Ouvrir le paramètre** affiche la page. **Appliquer** ouvre l’aperçu.

<figure><img src="../.gitbook/assets/mcp-assistant-a02-20261212-fr.png" alt="Administrateur de l’organisation · modifier l’extraction des codes QR" width="375"><figcaption><p>Administrateur de l’organisation · modifier l’extraction des codes QR</p></figcaption></figure>

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-fr.png" alt="Aperçu de l’extraction des codes QR pour toute l’organisation" width="375"><figcaption><p>Aperçu de l’extraction des codes QR pour toute l’organisation</p></figcaption></figure>

Vérifiez l’organisation et le passage de l’état **activé à désactivé**. Si vous annulez, comme ici, la valeur reste inchangée. Confirmez uniquement après vérification et approbation. Relisez la valeur, puis vérifiez le délai d’annulation si cette option est proposée.

## Import et recherche <a href="#set-1" id="set-1"></a>

[Client](README.md#role-1)

| № | Question pratique | Guide |
| --- | --- | --- |
| 6 | Comment importer une seule facture ? | [Importation Manuelle](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) |
| 7 | Quel filtre masque le document ? | [Filtrer les documents](../end-user-and-partner-section/end-user-section/dashboard/filtering-documents.md) |
| 8 | Comment chercher par numéro de facture ? | [Recherche Rapide Globale](../end-user-and-partner-section/end-user-section/global-quick-search.md) |
| 9 | Que signifie le statut actuel ? | [Statut des documents](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) |
| 10 | Où voir la dernière étape du traitement ? | [Flux du document](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) |

**Résultat attendu** · Un document, un identifiant et un statut identifiable.

## Vérification du document <a href="#set-2" id="set-2"></a>

[Client](README.md#role-1)

| № | Question pratique | Guide |
| --- | --- | --- |
| 11 | Quels champs d’en-tête diffèrent de l’original ? | [Contrôle des champs d'en-tête : d'où viennent les données](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) |
| 12 | Qu’est-ce qui bloque la validation ? | [Vérifications automatiques sur l'écran de validation](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) |
| 13 | Pourquoi le texte OCR est-il incomplet ? | [Texte manquant dans l'extraction OCR](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md) |
| 14 | Comment les lignes ont-elles été détectées ? | [Expliquer l'extraction et diagnostiquer](../end-user-and-partner-section/end-user-section/ai-table/explain-extraction.md) |
| 15 | Comment vérifier une colonne décalée ? | [Colonnes et corrections](../end-user-and-partner-section/end-user-section/ai-table/columns-and-corrections.md) |

**Résultat attendu** · Les champs et lignes correspondent à la source.

## Champs et règles <a href="#set-3" id="set-3"></a>

[Consultant junior](README.md#role-2)

| № | Question pratique | Guide |
| --- | --- | --- |
| 16 | Le type de document est-il actif ? | [Activation](../administration-and-setup/settings/global-settings/document-types/activation.md) |
| 17 | Où ajouter un champ ? | [Ajout et Édition de Champs](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) |
| 18 | Quelle fiche fournit la valeur ? | [Réglages des données de base](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) |
| 19 | Comment rendre le numéro de facture obligatoire ? | [Règles de validation personnalisées](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) |
| 20 | Quand la règle doit-elle s’appliquer ? | [Conditions de règle (S'applique quand)](../administration-and-setup/settings/global-settings/document-types/rule-conditions-applies-when.md) |

**Résultat attendu** · La règle ne s’applique qu’au cas prévu.

## Connexions et accès <a href="#set-4" id="set-4"></a>

[Administrateur de l’organisation](README.md#role-4)

| № | Question pratique | Guide |
| --- | --- | --- |
| 21 | Quels e-mails sont importés ? | [Importation](../administration-and-setup/settings/document-processing/import/README.md) |
| 22 | Où vérifier le dossier FTP ? | [Importation](../administration-and-setup/settings/document-processing/import/README.md) |
| 23 | Quel groupe voit les factures ? | [Contrôle d'Accès](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) |
| 24 | Pourquoi puis-je lire sans pouvoir approuver ? | [Résolution des problèmes de contrôle d'accès et de permissions](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/troubleshooting.md) |
| 25 | Pourquoi l’ampoule est-elle absente ? | [Assistant de paramètres](../administration-and-setup/settings/settings-assistant/README.md) |

**Résultat attendu** · On distingue un accès refusé d’un résultat vide.

## Approbation et workflow <a href="#set-5" id="set-5"></a>

[Consultant junior](README.md#role-2)

| № | Question pratique | Guide |
| --- | --- | --- |
| 26 | Que se passe-t-il à exactement 1 000 EUR ? | [Cas Advanced : acheminement des factures](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md) |
| 27 | Qui donne la deuxième approbation ? | [Configurer et tester les approbations de factures](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) |
| 28 | Comment tester un total absent ? | [Kit de formation aux workflows](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md) |
| 29 | Qui s’est déjà prononcé ? | [Historique de l'approbation](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| 30 | Quand le workflow démarre-t-il ? | [Workflow](../administration-and-setup/workflow/README.md) |

**Résultat attendu** · Le seuil et l’approbateur correspondent au parcours attendu.

## Diagnostic <a href="#set-6" id="set-6"></a>

[Consultant senior](README.md#role-3)

| № | Question pratique | Guide |
| --- | --- | --- |
| 31 | Quelle règle a signalé le champ ? | [Journaux d'exécution des règles](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) |
| 32 | Quelle méthode a extrait la valeur ? | [Quel chemin d'extraction a été utilisé ?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) |
| 33 | Pourquoi manque-t-il des lignes en page deux ? | [Dépannage de l'extraction de table](../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md) |
| 34 | Quand une correspondance est-elle fiable ? | [Validation et score de correspondance](../administration-and-setup/settings/global-settings/document-types/fields/setting-validation-and-match-score.md) |
| 35 | Pourquoi le tableau de bord affiche-t-il d’autres documents ? | [Dépannage](../end-user-and-partner-section/end-user-section/dashboard/troubleshooting.md) |

**Résultat attendu** · Un document témoin confirme le premier écart.

## Infor et export <a href="#set-7" id="set-7"></a>

[Consultant senior](README.md#role-3)

| № | Question pratique | Guide |
| --- | --- | --- |
| 36 | Pourquoi M3 a-t-il refusé la facture ? | [Guide de diagnostic d'exportation de l'API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) |
| 37 | Comment vérifier la configuration LN ? | [Configuration LN](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md) |
| 38 | Le document est-il arrivé dans IDM ? | [Exportation vers IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md) |
| 39 | Quelle connexion manque ? | [Liste de contrôle des intégrations LN et CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) |
| 40 | Quel champ cible reçoit le numéro de facture ? | [Mappage de l'exportation des documents](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md) |

**Résultat attendu** · L’identifiant externe ou le motif exact du rejet est consigné.

## Exécution des tests <a href="#set-8" id="set-8"></a>

[Partenaire](README.md#role-5)

| № | Question pratique | Guide |
| --- | --- | --- |
| 41 | Quel modèle convient au test ? | [Modèles](../administration-and-setup/setup/testing/testing-module/templates.md) |
| 42 | Comment ajouter un deuxième fichier ? | [Entrées](../administration-and-setup/setup/testing/testing-module/inputs.md) |
| 43 | Comment lancer le test dans le bon onglet ? | [Démarrer un test](../administration-and-setup/setup/testing/testing-module/start-a-test.md) |
| 44 | Quelle étape a échoué en premier ? | [Journaux et historique](../administration-and-setup/setup/testing/testing-module/logs.md) |
| 45 | Comment reprendre après rechargement ? | [Rechargement et reprise](../administration-and-setup/setup/testing/testing-module/reload-and-resume.md) |

**Résultat attendu** · Modèle, entrée, version et résultat correspondent au même test.

## Exploitation et transmission <a href="#set-9" id="set-9"></a>

[Administrateur de l’organisation](README.md#role-4)

| № | Question pratique | Guide |
| --- | --- | --- |
| 46 | Quelle organisation est active ? | [Informations sur l’entreprise](../administration-and-setup/settings/global-settings/company-information/README.md) |
| 47 | Comment vérifier une proposition de modification ? | [Assistant de paramètres : ce que peut faire le chat](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) |
| 48 | Comment activer les droits de groupe ? | [Activation des autorisations](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/activating-permissions.md) |
| 49 | Comment consigner la recette client ? | [Automatisation des Tests de Factures avec DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) |
| 50 | Comment signaler un guide manquant ? | [Créer un ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md) |

**Résultat attendu** · Le responsable, le droit et le point en suspens sont consignés.

Aucun résultat ? Indiquez dans le ticket la recherche, la page, la langue et le résultat attendu. Retirez les données clients et les identifiants de connexion des captures. [Créer un ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)

[Que voulez-vous faire dans DocBits ?](README.md) · [Votre première facture en 15 minutes](first-invoice.md)
