# Modèles et étiquettes

### Aperçu

Le paramètre **Models & Labels** déverrouille la zone **AI Models** dans DocBits. Lorsqu'il est activé, un onglet supplémentaire **AI Models** apparaît sur la page de paramètres **Classify & Extract**, où vous pouvez gérer les modèles d'IA personnalisés utilisés pour reconnaître et extraire les données de vos documents.

Un **modèle** désigne ici un modèle d'IA personnalisé que votre organisation utilise pour reconnaître et extraire des données de ses propres types de documents, en plus des modèles intégrés. Pour les autres paramètres d'extraction, voir [Classification et extraction](../classification-and-extraction/README.md) et [Modèle d'IA](../classification-and-extraction/ai-model.md).

Ce paramètre est **désactivé par défaut**.

### Que fait ce paramètre ?

* **Activé** — Un onglet **AI Models** s'affiche sur la page Classify & Extract (Paramètres → Traitement des documents → Classify & Extract). Vous pouvez y consulter et gérer les modèles personnalisés de votre organisation.
* **Désactivé** — L'onglet AI Models est masqué et la gestion des modèles personnalisés n'est pas disponible.

{% hint style="info" %}
Ce paramètre contrôle l'accès à la **gestion des modèles d'IA personnalisés**. Il est destiné aux organisations qui entraînent ou maintiennent leurs propres modèles d'extraction.
{% endhint %}

### Utilisation

1. Allez dans **Paramètres**.
2. Sélectionnez **Traitement des documents**.
3. Sélectionnez **Module** et ouvrez **Document Integration**.
4. Ouvrez la section **Type de document**.
5. Repérez **Models & Labels** et activez le commutateur.
6. L'onglet **AI Models** apparaît alors sur la page **Classify & Extract** (**Paramètres → Traitement des documents → Classify & Extract**), où vous pouvez gérer vos modèles personnalisés.

Seuls les administrateurs peuvent modifier les paramètres des modules.

### Quand utiliser cette fonction

* **Modèles d'IA personnalisés** : Lorsque votre organisation utilise ses propres modèles entraînés pour la classification ou l'extraction.
* **Configurations avancées** : Lorsqu'une équipe maintient et ajuste des modèles dans le cadre du traitement des documents.
* **Laissez-le désactivé** pour les configurations standard qui n'utilisent que les modèles intégrés.
