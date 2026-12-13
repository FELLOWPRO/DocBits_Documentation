# Journaux d'exécution des règles

Les **Journaux d'exécution des règles** (**Rule Execution Logs**) montrent ce que vos règles ont fait d'un document. Pour chaque évaluation d'une règle qui enregistre son exécution, le journal conserve le résultat, le document, la règle et la raison. Utilisez-le pour comprendre pourquoi une règle de validation s'est déclenchée ou est restée silencieuse, pourquoi une règle de transformation a modifié une valeur ou a été ignorée, et pourquoi une règle de sélection de mise en page a choisi une mise en page ou non.

La même page sert trois types de règles :

* [Règles de validation personnalisées](custom-validation-rules.md)
* [Règles de transformation](transformation-rules/README.md)
* [Règles de sélection de mise en page](layout-manager/layout-selection-rules.md)

## Quand une règle est journalisée

Une règle n'écrit des entrées de journal que si son option **Journaliser l'exécution** est activée. L'option se règle par règle et est **désactivée par défaut** : une nouvelle règle ne laisse donc aucune trace tant que vous ne l'activez pas. Une fois l'option activée, chaque évaluation de cette règle est enregistrée, y compris les évaluations pour lesquelles la règle ne s'appliquait pas. Pour les règles qui s'exécutent par ligne de tableau, une entrée peut être écrite par ligne.

{% hint style="warning" %}
Activez **Journaliser l'exécution** pendant que vous analysez une règle et désactivez-la ensuite. Le tableau des journaux grossit à chaque évaluation. Nous n'avons trouvé ni conservation ni nettoyage automatique pour ces entrées, et la page ne permet pas de les supprimer. Une règle journalisée en permanence sur un type de document à fort volume produit un très grand nombre d'entrées.
{% endhint %}

## Ouvrir les journaux

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Sur la carte du type de document, sélectionnez **Journaux**.

Le lien **Journaux** n'apparaît sur la carte que si au moins une des fonctions de règles est active pour le type de document : gestion des mises en page, règles de validation personnalisées ou règles de transformation. Activez-les dans **Plus de paramètres** du type de document (icône d'engrenage). Les journaux appartiennent toujours à un seul type de document : chaque recherche est limitée au type de document de la page.

Les administrateurs disposent d'un second accès depuis le **Tableau de bord**. L'action de ligne **Rule Execution Logs** d'un document ouvre la même liste dans une boîte de dialogue plein écran. Le document et son type de document sont déjà renseignés, la recherche est réglée sur **Document** et le type de règle sur **Validation** ; changez le type de règle pour voir les autres règles du même document. L'action n'est affichée que si l'une des fonctions de règles est active pour le type de document.

La page est en lecture seule. Elle ne permet pas d'exporter, de modifier ou de supprimer des entrées.

## Rechercher et filtrer

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-page-20261207-fr.png" alt="La page Journaux d'exécution des règles avec les filtres de recherche Rechercher par, Type de règle, Résultat, Exécuté, À partir de la date et À ce jour au-dessus du tableau des entrées de journal"><figcaption><p>La page Journaux d'exécution des règles : les filtres en haut, une ligne par évaluation en dessous. Tant que vous n'avez pas lancé de recherche, le tableau indique ce qu'il faut saisir.</p></figcaption></figure>

L'en-tête affiche le titre, le type de document et, après une recherche valide, le nombre d'entrées de journal. Le bouton d'actualisation recharge la liste.

DocBits n'affiche pas d'un seul coup toutes les entrées d'un type de document. Vous indiquez d'abord ce que vous cherchez.

| Filtre | Ce qu'il fait |
| --- | --- |
| **Rechercher par** | Choisit le mode de recherche : **clé de règle**, **ID de règle** ou **document**. |
| Champ de recherche | Saisissez la valeur. Son libellé suit **Rechercher par** (clé de règle, ID de règle ou ID de document). La recherche démarre peu après l'arrêt de la saisie. Une valeur est obligatoire. |
| **Type de règle** | **Tous**, **Validation**, **Transformation** ou **Sélection de mise en page**. Lorsque vous recherchez par **document**, le **type de règle** est obligatoire. |
| **Résultat** | Limite la liste à un résultat, par exemple **failed**. Voir le tableau des résultats ci-dessous. |
| **Exécuté** | **Tous**, **Exécuté** ou **Non exécuté**. |
| **Date de début** / **Date de fin** | Limite la liste selon l'heure de l'évaluation. Les deux jours sont inclus en entier, de 00:00:00 à 23:59:59 UTC. Si la **date de début** est postérieure à la **date de fin**, la page affiche une erreur. |

Tant que vous n'avez pas saisi de valeur, le tableau indique ce qui manque, par exemple *Search for a rule key, rule ID or document* ou *Choose a rule type*. Si rien ne correspond, il affiche *No rule execution logs found*.

## Résultats

Le **résultat** dépend du type de règle. Le filtre propose toutes les valeurs, quel que soit le type de règle.

| Type de règle | Résultats |
| --- | --- |
| Validation | **passed**, **failed**, **skipped** |
| Transformation | **applied**, **no_change**, **skipped** |
| Sélection de mise en page | **matched**, **not_matched** |

**Exécuté** indique si la logique de la règle s'est exécutée. Une règle dont la condition **S'applique quand** exclut le document est journalisée comme non exécutée.

## Le tableau

Les entrées les plus récentes viennent en premier. Le tableau n'est pas triable et n'a pas de filtres de colonne. Vous pouvez afficher 10, 25 (par défaut) ou 50 entrées par page.

| Colonne | Signification |
| --- | --- |
| **Executed At** | Quand la règle a été évaluée. |
| **Outcome** | Le résultat, affiché sous forme d'étiquette colorée. |
| **Rule** | La clé de règle et le type de règle. |
| **Scope** | L'endroit où la règle agit, par exemple un champ d'en-tête ou une colonne de tableau. |
| **Document ID** | Le document et son type de document. Masquée lorsque vous recherchez par document, car toutes les lignes appartiennent au même document. |
| **Row** | La ligne du tableau, pour les règles qui s'exécutent par ligne. |
| **Severity** | La gravité de la règle, pour les règles de validation. |

## Détails d'une entrée

Sélectionnez une ligne pour ouvrir les détails à droite de la page.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="Les détails d'une entrée de journal d'une règle de transformation ignorée, avec la trace de la condition dans les Détails du journal"><figcaption><p>Les détails d'une entrée. La trace montre que la règle attendait <code>abcd</code> et a trouvé <code>911892112</code> dans le document.</p></figcaption></figure>

Les détails listent ces champs : **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** et **created_by**. Les entrées écrites par le moteur de règles lui-même affichent **Rule engine** comme créateur.

**Détails du journal** affiche l'enregistrement complet au format JSON. Si la règle comporte une condition **S'applique quand**, l'enregistrement contient la **trace de la condition** : un élément par ligne de condition avec l'opérateur, le champ, la valeur attendue, la valeur réelle du document et le résultat de la ligne. La lecture en est décrite sous [Lire la trace de la condition dans les journaux](rule-conditions-applies-when.md#lire-la-trace-de-la-condition-dans-les-journaux).

## Questions typiques

| Question | Comment trouver la réponse |
| --- | --- |
| Pourquoi une erreur de validation a-t-elle été affichée sur un document ? | Recherchez par **document**, choisissez le **type de règle** **Validation**, filtrez le **résultat** sur **failed** et ouvrez l'entrée. |
| Pourquoi une règle ne s'est-elle pas appliquée ? | Filtrez **Exécuté** sur **Non exécuté** ou le **résultat** sur **skipped** et lisez la trace de la condition. |
| Ma transformation a-t-elle changé quelque chose ? | Recherchez par **clé de règle** et comparez **applied** et **no_change**. |
| Quelle mise en page a été choisie ? | Choisissez le **type de règle** **Sélection de mise en page** et regardez quelle règle affiche **matched**. |

## Pages associées

* [Règles de validation personnalisées](custom-validation-rules.md)
* [Règles de transformation](transformation-rules/README.md)
* [Conditions de règle (S'applique quand)](rule-conditions-applies-when.md)
* [Règles de sélection de mise en page](layout-manager/layout-selection-rules.md)

**Quelle règle a signalé le champ ?** · [Diagnostic](../../../../practice/50-cases.md#set-6) · [Consultant senior · vérifier une règle](../../../../practice/50-cases.md#chat-3)
