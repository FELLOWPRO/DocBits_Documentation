# Inclure les documents antérieurs

DocBits enregistre un résultat Touchless **pendant qu'un document avance dans le traitement**. Un document terminé avant l'activation de Touchless Intelligence n'a pas encore de résultat ; il manque donc dans tous les chiffres du rapport. L'analyse décrite ici reconstitue ces résultats à partir de l'historique des documents, de sorte que le rapport couvre aussi la période précédant l'activation de la fonctionnalité.

Vous n'en avez besoin qu'une seule fois. Après l'analyse, chaque nouveau document reçoit son résultat en direct.

## Lancer l'analyse

Un administrateur la lance dans les paramètres, et non dans le rapport :

1. Ouvrez **Paramètres → Traitement des documents → Module → Dashboards & Analytics**.
2. Vérifiez que **Analytics dashboard** est activé. La carte de l'analyse n'apparaît que lorsqu'il l'est.
3. Dans la carte **Inclure les documents antérieurs dans le rapport sans contact**, sélectionnez **Numérisez les documents précédents**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-status-fr.png" alt="Analyse des documents antérieurs avec le statut Pas encore exécuté"><figcaption><p>Aucune analyse n’a encore été lancée. Si seul le statut apparaît, demandez à un administrateur de lancer l’analyse dans les paramètres du module.</p></figcaption></figure>

L'analyse couvre les **12 derniers mois**. Elle ne fait que lire l'historique des documents et ajouter des données au rapport. Elle ne modifie aucun document ni aucun paramètre. Si vous n'êtes pas autorisé à lancer l'analyse, DocBits répond par le message **Vous n'êtes pas autorisé à lancer l'analyse.**

## Ce que vous voyez pendant l'exécution

| Affichage | Signification |
| --- | --- |
| **Pas encore exécuté** | L'analyse n'a jamais été lancée. |
| **Balayage…** | Les documents sont en cours de lecture. Une barre et un pourcentage indiquent l'avancement, et une ligne telle que **1 200 des 4 000 documents numérisés** donne les chiffres. |
| **Numérisé – calcul des résultats** | Tous les documents sont lus. La ligne **Les documents 40 sont encore en cours de calcul.** décompte les documents restants pendant que les chiffres du rapport sont calculés. |
| **Complété** | Terminé. La ligne **Les documents précédents 200 font partie du rapport** indique combien ont été ajoutés. |
| **Annulé – les documents déjà numérisés sont conservés** | Vous avez sélectionné **Annuler l'analyse**. Rien de ce qui avait déjà été numérisé n'est perdu. |
| **Le système a cessé de répondre – vous pouvez le relancer.** | L'analyse s'est arrêtée, par exemple parce qu'un service a redémarré. Sélectionnez **Poursuivre l'analyse**. |
| **Échoué** | L'analyse n'a pas pu être menée à terme. Sélectionnez **Poursuivre l'analyse** pour réessayer. |

**Annuler l'analyse** est disponible tant que l'analyse s'exécute. **Poursuivre l'analyse** apparaît après une annulation, un échec ou un arrêt, tant qu'il manque des documents, et reprend là où l'analyse s'est arrêtée. Lorsque chaque document des 12 mois a son résultat, il n'y a plus rien à lancer.

Si la ligne **Les documents 12 n'ont pas pu être numérisés.** apparaît, DocBits n'a pas pu reconstituer le résultat de ces documents. Ils sont comptés séparément et n'arrêtent pas l'analyse. Si le nombre est élevé, contactez l'assistance DocBits en indiquant ce nombre.

## Comment un résultat est reconstitué

DocBits rejoue l'historique enregistré de chaque document avec **les mêmes règles que celles qui jugent un document en direct**. Un document reconstitué et un document en direct sont donc classés dans les résultats (Pure touchless, Approbation seule, Intervention manuelle, Process exceptions) par un seul et même jeu de règles. DocBits stocke un résultat reconstitué avec une marque qui l'identifie comme tel, afin de pouvoir le distinguer d'une observation en direct.

### Ce que l'historique ne peut pas montrer

* **Une correction qui n'a jamais changé le statut.** Si une personne a corrigé un champ ou un tableau sans que le statut du document change, l'historique n'en garde aucune trace. Un tel document peut sembler sans contact alors qu'il ne l'était pas.
* **Des documents sans historique exploitable.** Pour ceux-ci, DocBits utilise le dernier utilisateur ayant enregistré le document. Une mauvaise estimation ne peut ici que faire compter un document comme traité, jamais comme sans contact.

Considérez les chiffres de la période reconstituée comme une **bonne estimation, et non un décompte exact**. Les chiffres postérieurs à l'analyse sont exacts, car ils sont enregistrés en direct. Lorsque vous comparez une période antérieure et une période postérieure à l'activation de la fonctionnalité, précisez que la partie antérieure est reconstituée.

## Lire le rapport ensuite

Après **Complété**, sélectionnez **90D** dans le rapport. Les documents antérieurs sont inclus dans les chiffres clés et dans la tendance. Un document terminé depuis longtemps et compté comme **Process exceptions** avec le motif **Bloqué dans le pipeline** est expliqué dans la section « Bloqué dans le pipeline » de la page [Utiliser le tableau de bord](touchless-dashboard.md).

## Pages associées

* [Touchless Intelligence](.)
* [Utiliser le tableau de bord](touchless-dashboard.md)
* [Indicateurs et calcul](touchless-metrics.md)
