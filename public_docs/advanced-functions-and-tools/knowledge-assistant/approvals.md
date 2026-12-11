# Approbations et niveaux d'accès

L'assistant DocBits peut faire plus que répondre. Il peut créer un agent, configurer une automatisation ou remplir un formulaire. Avant de modifier quoi que ce soit, il vous demande votre accord, sauf si vous avez choisi autrement. Cette page explique les trois niveaux d'accès et la manière d'approuver ou de rejeter une modification.

L'assistant agit en votre nom. Il voit et modifie exactement ce que votre rôle dans l'espace de travail autorise. Le niveau d'accès ne fait que restreindre ces droits, il ne les élargit jamais.

## Les trois niveaux d'accès

| Niveau | Ce que fait l'assistant |
| --- | --- |
| **Lecture seule** | Il regarde, ne modifie jamais rien. |
| **Demandez d'abord** | Il vous demande l'autorisation avant chaque modification ou suppression. |
| **Auto** | Il effectue directement les modifications récupérables. Il demande toujours avant de supprimer. |

## Choisir votre niveau

1. Ouvrez **Company Brain** → **Paramètres** et restez sur **My settings**.
2. Ouvrez l'onglet **Assistant**.
3. Sous **Vos préférences**, choisissez le **Niveau d'accès**.

Vous pouvez aussi changer le niveau sous la zone de saisie de l'assistant.

<figure><img src="../../.gitbook/assets/cb-access-level-fr.png" alt="Company Brain, Paramètres, onglet Assistant, My settings : l'indication que l'assistant ne peut faire que ce que vous pouvez, et le niveau d'accès avec les choix Lecture seule, Demandez d'abord et Auto"><figcaption><p>Le niveau d'accès sous Paramètres, Assistant. Dans cet exemple, l'administrateur de l'espace de travail l'a limité à « Demandez d'abord » : Auto n'est donc pas disponible.</p></figcaption></figure>

La même page permet de choisir d'où l'assistant s'ouvre (**Point d'entrée** : **Bord de la page** ou **Palette de commandes uniquement**) et sa **Mise en page** (**amarré** ou **Flottant**). La palette de commandes ouvre l'assistant à tout moment.

### Le plafond défini par votre administrateur

Un administrateur de l'espace de travail définit le **Niveau d'accès le plus élevé** que les membres peuvent choisir, sous **Espace de travail** sur la même page. Si votre administrateur l'a limité à « Demandez d'abord », **Auto** n'est pas disponible et la page l'indique. Avec le plafond **Lecture seule**, l'assistant ne modifie rien dans l'espace de travail. Les administrateurs peuvent aussi donner à l'assistant un nom que chaque membre voit (**Nom de l'assistant**).

## Approuver ou rejeter une modification

Au niveau **Demandez d'abord**, une modification est suspendue et le chat affiche une carte d'approbation intitulée **Approval** ou **Needs your review**. La carte indique ce que l'assistant veut faire et ses arguments.

* **Approve & run** exécute la modification.
* **Reject** l'abandonne.
* **Allow this for the rest of the conversation** approuve le même type de modification pour la conversation en cours.

Plusieurs demandes ouvertes s'affichent l'une après l'autre dans une barre avec **Previous** et **Next**. Une demande à laquelle personne ne répond reste en attente en arrière-plan. Vous pouvez répondre plus tard.

## Approbations dans les automatisations

Une automatisation s'exécute sans vous, elle ne peut donc pas poser de questions. Au niveau **Demandez d'abord**, chaque modification suspend l'exécution et vous avertit (« Automation needs approval »). Au niveau **Auto**, les modifications réversibles s'exécutent directement, et les suppressions et actions similaires suspendent toujours l'exécution. Au niveau **Lecture seule**, l'automatisation ne fait que lire.

* Le champ **Approval wait** limite la durée d'attente d'une exécution. Une exécution toujours en attente après ce délai échoue.
* Les **Standing approvals** listent les appels que vous avez autorisés pour les exécutions suivantes. Chacune couvre des ressources précises. Elles expirent lorsque la configuration de l'agent de l'automatisation, votre rôle ou le plafond d'accès change, lorsqu'elles arrivent à échéance ou lorsqu'elles restent inutilisées pendant longtemps. Les outils qui exigent toujours une approbation n'y figurent jamais.

Voir [Automatisations](automations.md).

## Ce que les approbations ne couvrent pas

Une approbation contrôle les modifications que fait l'assistant. Elle ne vérifie pas si une réponse est juste. Ouvrez la source de chaque réponse avant d'agir. Voir [Chat avec sources](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->
