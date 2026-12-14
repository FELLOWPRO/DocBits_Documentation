# Chat avec sources

[Quel agent correspond à ma question ?](choose-the-right-agent.md)

Dans **Chat**, vous posez une question avec vos propres mots et Company Brain répond à partir des documents de vos bases de connaissances. Chaque réponse issue d'un document affiche une référence de source. Un clic ouvre le document à côté de la réponse.

{% hint style="info" %}
Tous les exemples de cette page utilisent des **données de démonstration inventées** : entreprises fictives, numéros de documents et valeurs.
{% endhint %}

## Poser une question

1. Ouvrez **Company Brain** → **Chat**.
2. Choisissez un agent avec le bouton sous le champ de saisie. **Standard** est l'agent par défaut.
3. Saisissez la question dans **Posez une question ou décrivez une tâche...** et envoyez-la.

<figure><img src="../../.gitbook/assets/cb-agent-picker-fr.png" alt="Champ de saisie du chat avec la sélection d'agent ouverte : agents intégrés Standard, Thorough, Questions au wiki et Analyste de données DocBits, puis les agents personnalisés"><figcaption><p>La sélection d'agent sous le champ de saisie. Les agents intégrés viennent en premier, puis vos agents personnalisés.</p></figcaption></figure>

Sous le champ de saisie, vous trouvez aussi :

* **Trombone :** joindre un fichier à la question.
* **@ :** choisir une ou plusieurs bases de connaissances pour cette question. Elles apparaissent sous forme de pastilles au-dessus du champ de saisie. Sans choix, les paramètres de l'agent sélectionné s'appliquent.
* **Modèle :** affiche le modèle utilisé par l'agent, par exemple **DocBits Fast**.

Soyez précis. Utilisez le numéro du document si vous l'avez. Si vous demandez un numéro qui n'existe pas, l'assistant répond « pas dans les documents » au lieu de donner la valeur d'un numéro proche.

## Standard ou Thorough

| Mode | Ce qu'il fait | À utiliser pour |
| --- | --- | --- |
| **Standard** | Une réponse rapide à partir de vos documents. | Des valeurs isolées et des questions claires. |
| **Thorough** | Cherche en plusieurs étapes et vérifie les sources. | Des comparaisons, des contradictions et des questions qui nécessitent plusieurs documents. |

Les autres agents intégrés et les agents de vos modèles sectoriels sont décrits dans [Choisir le bon agent](choose-the-right-agent.md) et [Agents](agents.md).

## Lire la réponse et ouvrir la source

Une réponse indique le nombre d'appels d'outil dont l'agent a eu besoin et le temps écoulé, par exemple « 2 appel(s) d'outil · 5s ». Le texte nomme le document et l'endroit où figure la valeur. En dessous, une pastille de source porte le nom du fichier.

<figure><img src="../../.gitbook/assets/cb-chat-answer-fr.png" alt="Réponse du chat sur le poids brut d'un envoi avec une pastille de source sous le texte et la base de connaissances choisie au-dessus de la question"><figcaption><p>Une réponse avec sa pastille de source. La base de connaissances de la question s'affiche au-dessus.</p></figcaption></figure>

Cliquez sur la pastille de source. L'aperçu s'ouvre à droite et montre le document avec la page où la réponse a été trouvée. Voir [Tâches et où les trouver](tasks-and-where-to-find-them.md#poser-une-question-et-ouvrir-la-source) pour le comportement de chaque type de fichier dans l'aperçu.

* Si une valeur manque dans vos documents, la réponse indique « pas dans les documents ». Les références de source à côté listent des documents que l'agent a vérifiés. Elles ne sont pas la preuve d'une valeur.
* Si un document existe en deux versions, la réponse donne la valeur la plus récente et nomme la version qu'elle remplace.
* Si deux documents se contredisent, la réponse nomme les deux valeurs avec leurs sources.

## Historique des chats

La liste à gauche conserve vos conversations. **Nouveau chat** ouvre une conversation vide et **Recherche de discussions** permet d'en retrouver une plus ancienne. Ouvrez une conversation pour relire les réponses et les sources. Les paramètres **Chat history** et **Memory** sous **Paramètres** déterminent ce qui est conservé.

## Demander à l'assistant de modifier quelque chose

L'assistant peut aussi agir, pas seulement répondre : créer un agent, configurer une automatisation, remplir un formulaire. Avant de modifier quoi que ce soit, il vous demande votre accord, sauf si vous avez choisi un autre niveau d'accès. Voir [Approbations et niveaux d'accès](approvals.md).

## Limites

* La réponse est une aide à la recherche. Ouvrez la source avant d'agir sur une valeur.
* Un agent ne répond qu'à partir des bases de connaissances qu'il peut utiliser. Une question sur un sujet qui ne s'y trouve pas obtient « pas dans les documents ».
* Les totaux et les filtres portant sur de nombreux documents (« toutes les factures ouvertes supérieures à 10 000 EUR ») proviennent du tableau de bord DocBits, pas de Chat.

Voir [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md) et [Dépannage](troubleshooting.md).
