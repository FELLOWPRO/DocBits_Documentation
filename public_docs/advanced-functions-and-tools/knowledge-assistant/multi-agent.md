# Faire travailler plusieurs agents ensemble

[Quel agent correspond à ma question ?](choose-the-right-agent.md)

[12 cas pratiques multi-agents](multi-agent-use-cases.md)

## Quelles pièces manque-t-il pour le mois de mai ?

Les achats disposent d'un certificat avec date d'expiration. Le contrôle qualité a un justificatif matière sans date. Si vous ne cherchez que les documents expirés, vous risquez de passer à côté du justificatif sans date. Faites vérifier les deux justificatifs séparément et donnez à l'équipe une liste commune pour l'entretien avec le fournisseur.

[Parcours d'apprentissage et documents d'exemple](knowledge-transfer.md)

## Voici comment deux agents travaillent sur la même question

1. Téléchargez le pack d'exercice dans le parcours d'apprentissage. Ouvrez le dossier 02. Lisez P7, Z17 et Z18. Vérifiez dans la fiche technique si les deux justificatifs sont requis.
2. Configurez l'agent personnel P7 Check en mode approfondi, comme dans le parcours d'apprentissage. Limitez sa base de connaissances aux trois fichiers d'exercice. Ouvrez un nouveau chat et sélectionnez P7 Check.
3. Copiez cette consigne dans le chat. Les deux rôles ne valent que pour cette consigne. Vous n'avez pas besoin de deux comptes utilisateurs supplémentaires.

> Lance deux sous-agents en parallèle avec spawn_agent. Transmets aux deux uniquement les données d'exercice de cette consigne. Les achats vérifient Z17, la qualité vérifie Z18. P7 exige les deux justificatifs. Z17 est valable jusqu'au 30.04.2027. Z18 ne contient aucune date. La date de référence est le 01.05.2027. Attends les deux résultats. Pour chaque justificatif, indique la source, le constat et la question. Lecture seule. Aucune validation et aucun envoi. Si la délégation est impossible, signale-le explicitement.

<figure><img src="../../.gitbook/assets/cb-team-work-fr.png" alt="La demande dans le chat avant envoi"><figcaption><p>La demande dans le chat avant envoi</p></figcaption></figure>

Ouvrez les appels d'outils. Dans le test, deux tâches ont tourné en parallèle. Vérifiez que les deux sont terminées. Deux titres dans la réponse ne prouvent pas à eux seuls une délégation.

Si aucune sous-tâche n'apparaît, vérifiez le mode et la disponibilité pour votre agent. Vous pouvez aussi lancer deux chats séparés et regrouper vous-même les deux constats avec les sources.

## Quelles questions poser au fournisseur ?

Z17 était valable jusqu’au 30 avril inclus. Au 1er mai, il avait expiré. Les achats demandent un certificat à jour. Pour Z18, la date manque. Le contrôle qualité demande pour quelle période le justificatif est valable. L'agent a préparé les questions. L'envoi et la décision restent à l'équipe.

Pour le deuxième essai en allemand, nous avons indiqué uniquement la date de référence et le nom des documents. P7 Check a retrouvé la date d’expiration dans Z17.pdf et a laissé la validité de Z18 en suspens.

Vérifiez vous-même les passages trouvés. Les données figuraient aussi dans la consigne. Pour un second essai, omettez la date et le constat dans la consigne. L'agent livre-t-il les mêmes résultats à partir des PDF ? Retirez ensuite Z18 d'une copie d'exercice distincte. La réponse doit maintenant distinguer document manquant et date manquante.

## Quand la répartition est-elle utile ?

Pour une seule échéance, le chat suffit généralement. Répartissez une tâche si les parties prenantes évaluent des pièces différentes. En phase pilote, vérifiez combien de points ouverts une personne a dû compléter et combien de temps a duré la vérification, contrôle des sources inclus.

## Autres cas pour votre équipe

### Appel d'offres

L’équipe commerciale lit le cahier des charges. Le service technique compare les valeurs exigées aux fiches techniques. Pour chaque poste, faites indiquer l'exigence, la valeur documentée et l’écart. Quelle question faut-il poser avant de déposer l'offre ?

### Changement d'équipe

La maintenance cherche le numéro de série dans le journal de dysfonctionnement. Le magasin de pièces détachées compare la nomenclature et la fiche de modification. S'il y a un nouveau type de joint, l'équipe du matin reçoit les deux numéros de pièce et la référence du document qui justifie le changement.

### Cabinet d'avocats

Un agent relève les demandes et les réserves dans la lettre de la partie adverse. Le second les compare à la note interne. Utilisez le dossier 04. Séparez l'offre et la limite interne de négociation. Seule la personne compétente décide de ce que le cabinet communique à l'extérieur.

### Réseau de succursales

Un agent lit les contrats de maintenance des sites, l'autre les rapports d'intervention. Croisez les deux listes par site et numéro d'installation. Où un déplacement a-t-il été facturé alors qu'il est déjà inclus dans le prix selon le contrat ?

### Remplacement au service client

Demandez à une collègue expérimentée de décrire un cas difficile. Un agent collecte les anciens noms de produits dans le procès-verbal de transmission vérifié. Un second cherche les exceptions au contrat. Remettez les documents du dossier 01 à une remplaçante. Comprend-elle sans aide pourquoi elle doit d'abord demander le numéro de série ?

## Que doit retenir Company Brain ?

Pour chaque vérification, vous souhaitez un petit tableau. Ce souhait va dans votre mémoire personnelle. La validité de Z17 va dans la base de connaissances validée. Un remplaçant peut ainsi vérifier le certificat sans dépendre de votre profil.

1. Ouvrez Paramètres, puis Mes paramètres et Ma mémoire. Vérifiez que la mémoire est active pour l'organisation, l'espace de travail et vous personnellement. Un agent peut aussi l'exclure.
2. Testez une préférence inoffensive. Écrivez dans le chat « Mémorise que je veux voir les questions ouvertes en tableau en premier lors des vérifications. » Vérifiez l'entrée enregistrée. Ne validez les suggestions que si elles sont correctes.
3. Ouvrez un nouveau chat avec le même compte. Posez la question sur les points ouverts de P7. Contrôlez la présentation. Modifiez ou supprimez ensuite l'entrée de test dans Ma mémoire. Une réponse adaptée ne prouve pas à elle seule un enregistrement.

Les informations de profil et les préférences actives peuvent influencer chaque réponse. Les faits et les tâches en cours sont récupérés lors de questions pertinentes. Une entrée archivée peut continuer à figurer dans la liste. En cas de réponse obsolète, vérifiez aussi les sources et lancez un nouveau chat.

L'administration détermine si seules les informations explicites sont enregistrées ou si les conversations sont résumées automatiquement. Avec la recherche sémantique activée, une question formulée autrement peut aussi correspondre. Selon le réglage, les souvenirs influencent déjà la recherche et l'ordre des résultats.

<figure><img src="../../.gitbook/assets/cb-team-memo-fr.png" alt="Gestion de la mémoire dans l&#x27;espace de travail de test. Les modifications de l&#x27;espace de travail concernent tous les membres."><figcaption><p>Gestion de la mémoire dans l&#x27;espace de travail de test. Les modifications de l&#x27;espace de travail concernent tous les membres.</p></figcaption></figure>

## Quelle source convient à la tâche ?

### Vérification ponctuelle

Joignez le fichier à jour au chat. Pour un scan, ouvrez la page originale et comparez les chiffres et les unités. Pour une image sans texte lisible, vérifiez si le traitement d'image est disponible. Le sélecteur de fichiers du chat proposait notamment PDF, DOCX, XLSX, PPTX, CSV, TXT, Markdown, HTML, JSON, XML, JPG, PNG et XMind. Testez un fichier avant tout import en masse. Pour une carte mentale, demandez le texte d’une branche et le sujet dont elle dépend. Comparez les deux avec l’original.

### Connaissance partagée

Enregistrez les versions validées en PDF ou Word dans une base de connaissances. Gardez l'original et l'avenant séparés. Utilisez une FAQ pour les réponses récurrentes et relues par la rédaction.

### Tableaux

Pour Excel ou CSV, décrivez les lignes, les clés, les unités et les cellules vides. Exemple pour la liste de maintenance : une ligne par installation. Le numéro de site conserve ses zéros de tête. Une date de contrôle vide signifie inconnue.

### Sources externes

Vérifiez dans Paramètres, Organisation, Fonctions l'état des sources de données. Une importation d'URL activée reprend des pages web individuelles. Elle ne prouve pas une synchronisation continue.

Si votre environnement propose la connexion correspondante, Confluence convient aux instructions de travail validées, GitLab à la documentation technique, Notion aux notes de projet et RSS aux avis de modification. Dans notre environnement de test, les sources de données externes n'étaient pas encore disponibles.

Commencez avec un dossier de test partagé et des droits en lecture. Modifiez une phrase dans la source. Après la synchronisation, vérifiez que la nouvelle phrase est trouvée et que l'ancienne version reste identifiable. Testez aussi avec un compte sans accès. Si la synchronisation n'a pas lieu, utilisez un export daté et désignez une personne responsable.

## Qu'est-ce qui est activé dans votre environnement ?

Dans Paramètres, Organisation, Fonctions, vous voyez l'état de chaque fonction. Il vaut pour votre organisation et peut différer de notre environnement de test.

* **Activé :** l'organisation autorise la fonction. Par exemple, les modèles que vous avez ajoutés ne sont utilisables que tant que **Modèles personnalisés** (Own models) est sur **Activé**.
* **Désactivé :** la fonction est proposée, mais désactivée. Vérifiez les préconditions ; un administrateur peut ensuite l'activer.
* **Pas encore disponible :** la fonction n'est pas proposée dans votre environnement pour le moment et vous ne pouvez pas l'activer.

Dans notre environnement de test, les modèles personnalisés et les services MCP étaient activés lors du dernier contrôle. La recherche Web, les sources de données, le bac à sable de code et les canaux affichaient Pas encore disponible. C'est un instantané, pas une promesse. Ce qui compte, c'est ce qu'affiche votre environnement sous Paramètres, Organisation, Fonctions. Nous ne nous engageons ni sur ces fonctions ni sur un canal ou un connecteur précis pour votre environnement. L'affichage d'un interrupteur ne prouve pas à lui seul une connexion utilisable.

Un canal définit où quelqu'un pose une question. Une source de données fournit le matériel pour la réponse. Via un service MCP, un agent peut appeler un outil externe. Cela ne signifie pas automatiquement que des programmes externes peuvent accéder à Company Brain.

[Administration](administration.md)
