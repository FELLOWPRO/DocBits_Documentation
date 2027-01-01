# Validation et tests

## Vidéo: Variables, tests et activation

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/fr.mp4" %}

[Ouvrir la vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/fr.mp4) · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/fr.vtt) · 1:57

<details>
<summary>Transcription</summary>

**Choisissez le type**

Ouvrez Variables avec les accolades. Choisissez texte, nombre, oui ou non, ou document. Recherchez les noms. Document contient une référence définie par une action dédiée ; ce formulaire n’accepte pas de valeur documentaire.

**Portée de l’organisation**

Choisissez un nom unique, un type et une valeur initiale. Création, modification et suppression sont enregistrées immédiatement dans l’organisation. D’autres workflows partagent ces valeurs. Enregistrer ou abandonner le canevas n’annule pas ces changements.

**Validez la structure**

Cliquez sur Valider. Examinez erreurs et avertissements au-dessus du canevas. Un message cible son nœud. Vérifiez actions, entrées, sorties, cycles et jonctions. Une structure valide ne garantit pas des données correctes.

**Choisissez le contexte**

La lecture dans la barre ouvre le choix du document. Choisissez document, données personnalisées ou test sans document pour les cartes indépendantes. Start lance directement. Les tests incluent les modifications non enregistrées et simulent les actions destructrices.

**Préparer et vérifier les scénarios de test**

Préparez des tests au-dessus, au-dessous et exactement à mille, puis sans données. Après exécution, vérifiez les messages et les durées : vert signifie réussite, orange faux, rouge erreur, gris ignoré. Retestez les corrections. Le gestionnaire de tests permet de répéter les scénarios.

**Enregistrez avant d’activer**

Le brouillon local est enregistré automatiquement environ toutes les trente secondes après modification. Enregistrez explicitement sur le serveur. Activez après le premier enregistrement. Vérifiez l’état dans la liste avant d’attendre une exécution automatique.

</details>

[Voir les cinq chapitres](videos.md)

Pendant que vous construisez un Advanced Workflow, deux contrôles de la barre d'outils vous permettent de le vérifier sans quitter le générateur. Ils servent aux *vérifications rapides pendant la construction* — pour des tests enregistrés et reproductibles, utilisez le [Test Manager](../test-manager.md).

## Valider

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/fr.mp4" %}

**Vidéo:** Valider un Workflow · 0:52 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Valider vérifie la construction** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/fr.mp4#t=0.25)

Avant d'enregistrer, cliquez sur Valider dans la barre d'outils. Cela vérifie comment le Workflow est construit : si une carte Quand le démarre, si chaque carte est reliée et si les chemins ont un sens. Les problèmes s'affichent au-dessus du canevas.

**Un clic sur un message montre la carte** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/fr.mp4#t=16.116)

Cliquez sur un message pour aller à la carte concernée. Ici, la carte d'attribution n'est pas reliée, elle ne s'exécuterait donc jamais. Reliez-la.

**Aucun message : Workflow valide** · [0:28](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/fr.mp4#t=28.416)

Validez à nouveau. Quand il ne reste rien, le Workflow est valide et vous pouvez l'enregistrer.

**Valider d'abord, puis tester** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/fr.mp4#t=35.416)

Enregistrer fait les mêmes vérifications, mais enregistre le Workflow même s'il reste des problèmes : validez donc d'abord. Valider ne vérifie ni vos données ni les réglages des cartes. Pour voir ce que fait un Workflow avec un vrai document, testez-le.

</details>

Cliquez sur la coche entourée d’un cercle ou appuyez sur <kbd>Cmd/Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd>. Les erreurs et les avertissements apparaissent au-dessus du canevas. Cliquez sur un message qui mentionne un nœud pour le retrouver.

Reliez **Start** ou **When** au flux et ajoutez au moins une action **Then**. Supprimez les boucles et vérifiez les entrées et les sorties. **Wait ALL** et **Wait ANY** exigent au moins deux entrées, **OR** deux sources distinctes. Vérifiez les cartes manquantes et les avertissements de version. Chaque délai doit être supérieur à zéro et ne pas dépasser 86 400 secondes.

## Test

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4" %}

**Vidéo:** Tester un Workflow · 1:45 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Tester avant d'activer** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=0.25)

Testez un Workflow avant de l'activer. Un test exécute ce qui est sur le canevas maintenant, y compris les changements non enregistrés. Les actions comme attribuer ou exporter sont seulement simulées : le document reste tel quel.

**Tester le Workflow entier** · [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=15.65)

Voici un Workflow pas encore enregistré. Pour tester le Workflow entier, cliquez sur Tester le flux de travail dans la barre d'outils.

**Choisir un document de test** · [0:24](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=24.816)

Choisissez le document pour le test. Les Workflows qui n'ont pas besoin de document peuvent aussi se tester sans. Cherchez le document par son nom, sélectionnez-le et cliquez sur Test.

**Lire le résultat sur le canevas** · [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=37.35)

Le test suit le chemin que prend le document. Cette facture n'est pas en attente d'approbation, donc la carte Et finit par une condition échouée, et le chemin orange mène à la carte d'attribution. Les chemins non pris sont grisés, et le bandeau du haut montre le résultat et la durée du test.

**Les détails de chaque carte** · [0:56](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=56.75)

Cliquez sur Détails pour voir chaque carte avec son résultat et son message. Tester à nouveau relance le test après une modification.

**Tester une seule carte** · [1:06](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=66.083)

Pour tester une seule carte, survolez-la et cliquez sur le bouton lecture. Vous pouvez aussi faire un clic droit sur la carte et choisir Testez à partir de ce nœud. Le test démarre à cette carte, avec le même choix de document.

**Survoler le badge pour les détails** · [1:21](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=81.65)

Seules cette carte et les suivantes s'exécutent. Survolez le badge pour voir le résultat de la carte. Modifiez la carte et testez à nouveau jusqu'à ce qu'elle fasse ce que vous attendez.

**Ce que signifient les couleurs** · [1:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/fr.mp4#t=94.083)

En bref : vert signifie succès, orange une condition échouée et rouge une erreur. Les cartes qui n'ont pas tourné sont pâles et ont un badge gris.

</details>

Pour ouvrir **Sélectionner le document de test**, cliquez sur le bouton de lecture de la barre d’outils ou appuyez sur <kbd>Cmd/Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>T</kbd>. Le bouton de lecture du nœud **Start** lance directement le test sans ouvrir la fenêtre.

<figure><img src="../../../.gitbook/assets/advanced_workflows_test_picker-fr.png" alt="Recherche de documents avec les boutons Test sans document et Test"><figcaption><p>Dans Recherche de documents, saisissez au moins deux caractères, sélectionnez un document et cliquez sur Test.</p></figcaption></figure>

Réservez **Test sans document** aux étapes qui ne lisent aucun champ du document. Pour vérifier les cas limites, ouvrez **Données personnalisées** et saisissez du JSON valide qui respecte la structure complète des données du document.

<figure><img src="../../../.gitbook/assets/advanced_workflows_custom_data-fr.png" alt="Zone de saisie JSON dans l’onglet Données personnalisées"><figcaption><p>Le texte anglais est un simple commentaire. Saisissez les données complètes du document, y compris les informations de mise en page.</p></figcaption></figure>

**Exemple** – Pour tester « montant supérieur à 500 », essayez 499, 500 et 501. Seul 501 doit satisfaire la condition. Supprimez ensuite le champ du montant pour vérifier le comportement du flux en l’absence de cette donnée.

Le test inclut les modifications non enregistrées, simule les actions destructives et ignore les délais. Une simulation d’envoi ne confirme pas la livraison. Le vert indique une réussite, l’orange une condition fausse, le rouge une erreur et le gris une étape ignorée. Consultez le message et la durée de chaque nœud. Après un test partiel, relancez le scénario depuis le début pour vérifier les étapes précédentes et la jonction des branches.

## Quand utiliser lequel

- **Validate / Test dans le générateur** (cette page) — un retour immédiat pendant que vous concevez le flux.
- **[Test Manager](../test-manager.md)** — enregistrez le scénario pour pouvoir le réexécuter plus tard (et conjointement avec tous vos autres scénarios) afin de détecter les régressions après de futures modifications.

## Étapes suivantes

- Passez en revue les types de nœuds et les connexions dans [Nœuds](nodes.md).
- Découvrez tous les contrôles de la barre d'outils et du canevas dans [Barre d'outils et canevas](toolbar-and-canvas.md).
