# Modèles sectoriels

**Peut-on promettre une intervention vendredi ?** La machine est à l’arrêt. Pour la même pièce, la copie de la liste annonce trois jours de livraison et l’original en indique dix-huit. Avant de confirmer le rendez-vous, le service achats doit savoir d’où vient l’écart.

## Passer d’une question à un contrôle hebdomadaire

1. **Rassembler les documents.** Pour un projet distinct, [créez une base de connaissances](../set-up-a-knowledge-base.md), donnez-lui un nom et choisissez le type **Documentaire** sous **Advanced**. Ajoutez les deux listes de pièces, les plans de maintenance et les rapports d’intervention. Attendez la fin du traitement.
2. **Interroger les deux versions.** Dans le [chat](../chat-with-sources.md), sélectionnez la base et demandez « Quels délais les deux listes indiquent-elles pour la pièce ET-2607-2048 ? Cite les deux sources. » La recherche retrouve les passages pertinents et le modèle s’en sert pour rédiger la réponse. C’est le principe du **RAG**. Ouvrez les sources et vérifiez la référence, la date et la version de chaque liste.
3. **Retrouver la machine concernée.** Un **wiki** regroupe les informations sur des pages reliées entre elles. Le [graphe de connaissances](../knowledge-graph.md), à activer séparément, peut relier la pièce d’une liste à la machine citée dans le plan de maintenance. Vérifiez ce lien dans les documents d’origine.
4. **Réutiliser la comparaison.** Reliez un [agent personnalisé](../agents.md) à cette base et donnez-lui la consigne « Compare les délais par référence, cite chaque source et signale les données manquantes. » Pour la prochaine pièce, sélectionnez cet agent dans le chat et saisissez la nouvelle référence.
5. **Planifier le suivi.** Pour repérer chaque semaine les contrats de maintenance qui arrivent à échéance, testez l’[automatisation](../automations.md) en pause avec des dates connues. Vérifiez le résultat dans l’historique avant d’activer la planification.

[Essayer Company Brain avec trois documents fictifs sur les certificats d’une pompe](../README.md)

## Choisir un modèle et regarder la démonstration

Un modèle sectoriel vous donne un point de départ : trois bases de connaissances et trois agents adaptés aux tâches typiques de votre secteur. Un administrateur l'active en un clic sous **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Vous téléversez ensuite vos documents et commencez à poser vos questions. Voir [Tâches et où les trouver](../tasks-and-where-to-find-them.md#activer-un-modele-sectoriel-administrateur).

{% hint style="info" %}
Tous les exemples des pages sectorielles utilisent des **données de démonstration inventées** : 30 documents fictifs, courts et propres, par secteur. Les entreprises, numéros de documents, montants et valeurs sont inventés. Chaque page indique aussi ce que nous n'avons pas testé.
{% endhint %}

<figure><img src="../../../.gitbook/assets/cb-templates-fr.png" alt="Section Modèles industriels avec neuf cartes de modèles, chacune affichant trois agents et trois bases de connaissances"><figcaption><p>Les neuf modèles sectoriels sous Company Brain, Paramètres, Organisation.</p></figcaption></figure>

| Secteur | Documents typiques | Vidéo en français |
| --- | --- | --- |
| [Construction, bâtiment et énergie](construction.md) | Contrats de construction, avenants, journaux de chantier, certificats énergétiques | [Quelle pénalité appliquer par jour ouvrable ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-construction) |
| [Commerce et négoce](trade.md) | Contrats d'approvisionnement, fiches articles, réclamations, certificats fournisseurs | [Où manquent les dix cartons et les 390 unités ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-trade) |
| [Alimentation et boissons](food.md) | Certificats fournisseurs, spécifications, relevés CCP, réceptions de marchandises | [Faut-il retenir 97,5 % ou 78,6 % ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-food) |
| [Transport, douane et pièces aéronautiques](transport.md) | Lettres de voiture, déclarations en douane, certificats de remise en service | [Que prouve la mention du dommage ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-transport) |
| [Construction mécanique et d'installations](mechanical-engineering.md) | Plans de maintenance, listes de pièces de rechange, accords fournisseurs | [La pièce arrive-t-elle dans trois ou dix-huit jours ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-mechanical-engineering) |
| [Produits électriques et industriels](electrical.md) | Certificats d'essai, conditions de garantie, rapports d'intervention | [Pourquoi deux mesures pour un même numéro de coulée ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-electrical) |
| [Juridique et contrats](legal-and-contracts.md) | Contrats et avenants, résiliations, modèles de contrat, directives | [Quand faut-il laisser la date de fin vide ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-legal-and-contracts) |
| [Chimie](chemicals.md) | Fiches de données de sécurité, certificats de lot, rapports de contrôle, spécifications | [Pourquoi deux teneurs en eau pour un même lot ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-chemicals) |
| [Sciences de la vie](life-sciences.md) | Rapports d'audit, accords qualité, extraits de directives, documents fournisseurs | [Le rapport est-il encore valable ?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/5312e1b0c2cf2e6c/index.html?v=company-brain-life-sciences) |

## Ce que tous les modèles ont en commun

* **Désactivé tant que vous ne l'activez pas.** Seuls les administrateurs voient l'onglet **Organisation** avec **Industry templates**. Désactiver un modèle supprime les assistants ; les bases de connaissances et les documents restent, et la réactivation ne crée aucun doublon.
* **Des réponses avec preuves.** Chaque réponse indique son document, et l'aperçu montre le passage. Si une information manque, la réponse est « pas dans les documents ».
* **Vos propres documents.** Les modèles sont fournis avec des bases de connaissances vides. Rien n'est rempli à votre place.
* **Aperçu hebdomadaire.** Un assistant par modèle peut compiler ce qui arrive à échéance. Il est désactivé par défaut et livre son résultat dans l'historique de l'assistant, pas par e-mail. Voir [Tâches et où les trouver](../tasks-and-where-to-find-them.md#apercu-hebdomadaire-automations).

## Planifier un pilote

Pour savoir dans quelle mesure un modèle vous convient, chargez 30 à 50 de vos propres documents pour un processus où un enregistrement manquant ou erroné coûte de l'argent, un délai ou un audit. Posez dix questions dont vous connaissez les réponses, et deux sur des informations qui n'existent pas. Comparez ensuite le temps nécessaire pour obtenir une réponse avec preuve, et le nombre de réponses que vous confirmez après avoir ouvert la source.
