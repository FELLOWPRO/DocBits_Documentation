# Paramètres OCR

## Vue d’ensemble

L'OCR (reconnaissance optique de caractères) transforme les pages numérisées en texte. Ces paramètres déterminent avec quelle rigueur DocBits contrôle la qualité des numérisations, s'il lit le texte déjà intégré dans un PDF, quelle version d'OCR il utilise et comment les champs d'en-tête et les tableaux sont extraits. Ils s'appliquent à toute l'organisation et sont utilisés par les administrateurs lorsque des documents sont mal lus ou que les résultats d'extraction changent après une mise à jour de l'OCR. Les modifications concernent les documents traités ensuite.

## Quel paramètre pour quel problème ?

| Problème constaté | Paramètre à examiner | Ce qu'il modifie | Risque ou effet secondaire |
| --- | --- | --- | --- |
| Des numérisations de mauvaise qualité sont traitées et donnent de mauvaises valeurs | Seuil **Qualité OCR** et traitement des faibles qualités | Les documents sous le seuil sont traités quand même, attendent votre confirmation ou s'arrêtent avec une erreur | Un seuil élevé avec **Lancer une erreur** arrête complètement les documents concernés ; ils ne sont pas traités davantage |
| Des numérisations inclinées sont mal lues | **Utiliser DESKEW s'il est disponible** | Redresse les pages numérisées avant leur lecture | Modifie la lecture des numérisations ; les résultats de documents renumérisés ou retraités peuvent légèrement différer |
| Des PDF numériques sont lents ou lus autrement que prévu | **Utiliser l'E-Texte s'il est disponible** | Les pages avec texte intégré utilisent ce texte ; les autres pages sont lues par OCR | Le désactiver envoie toutes les pages à l'OCR, ce qui est plus lent et peut modifier les valeurs |
| Les colonnes ou les montants des tableaux sont faux | **Utiliser les données de l'IA pour les tableaux si elles sont disponibles** | Les cellules de tableau des documents lus par OCR sont remplies avec le texte reconnu par l'IA | Le contenu des tableaux peut changer pour les documents lus par OCR ; sans effet sur les documents lus à partir du texte intégré |
| Des champs d'en-tête manquent ou sont faux | **Utiliser l'extraction par règles** et **Utiliser l'extraction de l'IA** | Méthodes qui trouvent les champs d'en-tête, dans l'ordre : règles d'abord, puis IA | Désactiver une option retire cette méthode de l'extraction d'en-tête |
| Des règles d'extraction existantes ne correspondent plus après une mise à jour de l'OCR, ou vous configurez une nouvelle organisation | **Version AI OCR** (**Nexus** ou **Nexus Classic**) | Façon dont un texte comme `D-64372` est découpé en éléments ; voir l'explication sous [Paramètres généraux de l'OCR](#parametres-generaux-de-locr) | Changer de version peut modifier les valeurs des documents traités ensuite |

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR & E-Text expliqués : paramètres, qualité et extraction d'en-tête
{% endembed %}

## Accéder aux paramètres OCR

Ouvrez **Paramètres → Traitement des documents → Paramètres OCR**.

<figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207-fr.png" alt="Barre latérale des paramètres avec le groupe Traitement des documents déplié et Paramètres OCR en surbrillance"><figcaption><p>Paramètres OCR dans le groupe Traitement des documents de la barre latérale des paramètres.</p></figcaption></figure>

## Qualité OCR

Réglez le curseur pour définir la qualité minimale requise pour le traitement OCR. Déplacez-le vers la gauche pour réduire le seuil ou vers la droite pour l’augmenter.

Lorsque la qualité du document est inférieure au seuil sélectionné, choisissez le comportement souhaité :

* **Exécuter quand même** : le document est traité malgré sa qualité inférieure au seuil. De mauvaises numérisations peuvent alors donner de mauvaises valeurs.
* **Exécuter à nouveau après confirmation** : DocBits demande une confirmation avant de poursuivre le traitement.
* **Lancer une erreur** : le traitement s’arrête (à utiliser avec prudence : les documents concernés ne sont plus traités) et un message indique que le seuil de qualité n’est pas atteint.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-fr.png" alt="Qualité OCR : seuil minimal et comportement lorsque la qualité du document est insuffisante."><figcaption><p>Le curseur de qualité et le traitement des documents sous le seuil.</p></figcaption></figure>

## Paramètres généraux de l’OCR

<figure><img src="../../../.gitbook/assets/ocr-general-20261207-fr.png" alt="Paramètres généraux de l’OCR avec les interrupteurs Utiliser l’E-Texte s’il est disponible et Utiliser DESKEW s’il est disponible et la liste Version AI OCR"><figcaption><p>Les paramètres généraux de l’OCR : E-Texte, DESKEW et version AI OCR.</p></figcaption></figure>

* **Utiliser l’E-Texte s’il est disponible** : l'E-Texte est le texte déjà intégré dans les PDF créés numériquement (« born-digital »). Lorsque l'option est activée, DocBits contrôle chaque page : les pages contenant du texte intégré utilisent ce texte au lieu de l'OCR, tandis que les pages numérisées ou basées sur des images sont toujours lues par OCR. C'est généralement plus rapide, car le texte numérique n'a pas besoin d'être reconnu. Si le texte intégré d'un PDF est inutilisable (par exemple des caractères illisibles), DocBits lit le document par OCR. Ce paramètre est activé par défaut. Le désactiver envoie toutes les pages à l'OCR.
* **Utiliser DESKEW s’il est disponible** : DocBits redresse automatiquement les images numérisées inclinées, ce qui peut améliorer la reconnaissance du texte. Il ne concerne que les pages numérisées et peut légèrement modifier leur lecture.
*   **Version AI OCR**\
    Détermine quelle version de la reconnaissance de texte par IA de DocBits lit vos documents. Outre les versions numérotées (**1\_2**, **2\_0**, **2\_1**), vous pouvez choisir **Nexus** ou **Nexus Classic**.

    * **Nexus** est la nouvelle version d’OCR. Elle lit le texte tel qu’il est imprimé. Un numéro de document comme `D-64372` est reconnu comme un seul élément.
    * **Nexus Classic** lit les mêmes documents, mais traite la ponctuation, comme les traits d’union, comme des éléments distincts : `D-64372` devient alors `D - 64372`.

    **Laquelle choisir ?** Utilisez **Nexus** pour les nouvelles configurations. Si vous avez déjà des règles d’extraction créées avec une version d’OCR antérieure, sélectionnez **Nexus Classic**. Vos règles existantes continuent alors de fonctionner exactement comme avant et vous n’avez pas à les recréer.

    Vous pouvez aussi changer de version si les résultats ne correspondent pas à vos attentes ou pendant l’analyse de la qualité de l’OCR. Survolez l’icône d’aide à côté de **Version AI OCR** pour afficher une courte explication dans l’application. Le changement de version s'applique aux documents traités ensuite et peut modifier les valeurs trouvées par les règles d'extraction.

<figure><img src="../../../.gitbook/assets/ocr-version-nexus-fr.png" alt="Paramètres généraux de l’OCR avec la liste de la version AI OCR ouverte : 1_2, 2_0, 2_1, Nexus et Nexus Classic"><figcaption><p>Paramètres généraux de l’OCR avec la liste de la version AI OCR ouverte : 1_2, 2_0, 2_1, Nexus et Nexus Classic</p></figcaption></figure>

## Paramètres OCR pour les tableaux

* **Utiliser les données de l’IA pour les tableaux si elles sont disponibles** : lorsque l'option est activée, le contenu des cellules de tableau (colonnes et montants) provient de la reconnaissance de texte par IA du document, et non du texte trouvé par la détection de tableaux. Elle s'applique aux documents que DocBits a lus par OCR, comme les numérisations. Pour les documents dont le texte a été lu à partir de l'E-Texte intégré, DocBits continue d'utiliser le texte intégré pour les tableaux. Le paramètre est activé par défaut. Si les valeurs de tableau semblent fausses sur des numérisations, comparez le résultat avec le paramètre activé et désactivé sur quelques documents typiques.

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-fr.png" alt="Paramètres OCR pour les tableaux : utilisation des données de l’IA lorsqu’elles sont disponibles."><figcaption><p>Paramètres OCR pour les tableaux : utilisation des données de l’IA lorsqu’elles sont disponibles.</p></figcaption></figure>

## Paramètres OCR pour les champs d’en-tête

* **Utiliser l’extraction par règles** : DocBits applique les règles d’extraction prédéfinies pour identifier les champs d’en-tête. Ne le désactivez que si vous ne voulez pas que des règles entraînées déterminent les valeurs.
* **Utiliser l’extraction de l’IA** : DocBits utilise l’IA pour détecter et extraire les champs d’en-tête. Ne le désactivez que si les valeurs de l'IA ne doivent pas être utilisées pour les champs d'en-tête.

Lorsque les deux options sont activées, l’ordre d’exécution est le suivant : **extraction par règles → extraction de l’IA**.

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-fr.png" alt="Paramètres OCR pour les champs d’en-tête : extraction par règles et extraction de l’IA."><figcaption><p>Paramètres OCR pour les champs d’en-tête : extraction par règles et extraction de l’IA.</p></figcaption></figure>

{% hint style="info" %}
Pour obtenir de meilleurs résultats et un comportement cohérent, activez les deux options. DocBits combine alors les méthodes basées sur des règles et sur l'IA lors de l'extraction d'en-tête.
{% endhint %}

## Extraction Insights

En bas de la page des paramètres OCR, la section **Extraction Insights** contient un seul interrupteur, **Show extraction insights panel**. Il est désactivé par défaut et s'applique à toute l'organisation.

Lorsque vous l'activez, la page de validation des champs reçoit une icône supplémentaire (info-bulle **Show extraction insights**) qui ouvre le panneau **Extraction insights**. Le panneau explique comment chaque champ du document ouvert a été extrait, afin que les utilisateurs voient pourquoi DocBits a choisi une valeur :

* **Extraction method** : une étiquette sur chaque champ indique comment la valeur a été trouvée : **Trained rule**, **AI extracted**, **Calculated** (calculée à partir de la recherche fournisseur) ou **From e-invoice** (lue directement dans le XML d'un document électronique).
* **Confidence** : chaque champ affiche un niveau de confiance, de **Low confidence** et **Worth checking** jusqu'à **Likely correct**, **Confident** et **Highly confident**. Utilisez **Sort by → Needs attention** pour lister en premier les champs qui méritent un second regard.
* **Technical details** : **Show technical details** révèle la règle utilisée, son score et les composantes correspondantes (**Label match**, **Context pattern**, **Coordinates**, **Final confidence**), l'historique d'entraînement et les règles candidates concurrentes.
* **Filter and sort** : saisissez du texte dans **Filter fields…** pour réduire la liste, et triez par ordre du document, nom du champ, besoin d'attention ou confiance la plus élevée.
* **Refresh** : recharge les insights du document courant.
* **Clean up duplicates** : apparaît lorsque des champs ont plus d'une règle. Après votre confirmation, DocBits conserve la règle gagnante de chaque champ et supprime les doublons. Un administrateur peut restaurer les règles supprimées.

Si un document n'a pas encore de données d'extraction, le panneau affiche **No extraction data available**.

{% hint style="info" %}
Le panneau ne fait qu'expliquer une extraction déjà effectuée. L'activer ou le désactiver ne modifie pas le traitement des documents.
{% endhint %}

La limite du nombre de pages soumises à l'OCR ne fait pas partie de cette page. Il s'agit du paramètre **Pages to process** dans [Classification et extraction](classification-and-extraction/README.md#document-processing).
