# Configuration des propriétés de champ

Ouvrez **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Champs** sur la carte du type de document. Les images montrent les champs de la facture dans l’interface française ; les identifiants techniques comme `invoice_id` restent inchangés. Une modification s’applique uniquement à ce type de document.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-overview-fr.png" alt="Propriétés des champs : obligatoire, lecture seule, masqué et validation forcée."><figcaption><p>Propriétés des champs : obligatoire, lecture seule, masqué et validation forcée.</p></figcaption></figure>

## Trouver un champ et modifier ses propriétés

1. Dans **Recherche par nom**, saisissez le nom ou le libellé du champ. Cela filtre la liste ; cela ne modifie pas le champ.
2. Trouvez la ligne du champ. Par exemple, **Numéro de facture** a pour nom technique `invoice_id`.
3. Ajustez les contrôles de cette ligne, puis sélectionnez **Enregistrer les paramètres**. Le même bouton d’enregistrement est disponible au-dessus et en dessous du tableau.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-filtered-fr.png" alt="Champs filtrés par invoice_id avec les seuils OCR et Match Score."><figcaption><p>Champs filtrés par invoice_id avec les seuils OCR et Match Score.</p></figcaption></figure>

| Contrôle | À quoi il sert |
| --- | --- |
| **Obligatoire** | Marque les informations qui doivent être présentes pour la validation. Vérifiez le résultat de validation du document après avoir modifié ce paramètre. |
| **Lecture seule** | Affiche un champ sans permettre aux utilisateurs de modifier sa valeur. Cela ne verrouille pas les autres cases à cocher de la ligne. |
| **Masqué** | Garde le champ hors de la vue normale du document. L’activer désactive aussi **Obligatoire** et **Validation forcée** et verrouille ces deux cases à cocher. |
| **Validation forcée** | Exige un contrôle explicite du champ. Elle ne crée ni règle de comparaison ni expression régulière ; configurez les règles de validation personnalisées séparément. |
| **Counts as correction** | Lorsqu’il est désactivé, la modification de la valeur de ce champ n’est pas comptée comme correction manuelle dans le taux de traitement sans intervention (touchless). |
| **Utiliser l’IA** | **Par défaut** conserve le comportement intégré du champ, **Oui** demande l’extraction par IA pour ce champ et **Non** la désactive : le champ n’est alors pas renseigné par l’IA. La ligne indique si l’extraction est demandée. |
| **OCR** | Saisissez le seuil de confiance OCR du champ. Il s’agit d’un nombre, et non d’un interrupteur ni d’un paramètre de langue. Une nouvelle ligne démarre à 50. |
| **Score de correspondance** | Saisissez le seuil de correspondance du champ. Il s’agit d’un nombre, et non d’un interrupteur. Une nouvelle ligne démarre à 50. |

Les curseurs **OCR** et **Score de correspondance** sous **Paramètres de reconnaissance** inscrivent leur valeur dans chaque ligne de la liste des champs et remplacent toute valeur propre à un champ. Les cases à cocher situées directement sous les titres de colonnes appliquent **Obligatoire**, **Lecture seule**, **Masqué** ou **Validation forcée** à l’ensemble de la liste. Vérifiez les lignes concernées avant de sélectionner **Enregistrer les paramètres**.

{% hint style="warning" %}
**Restaurer les valeurs par défaut** réinitialise immédiatement tous les paramètres de champs du type de document (Obligatoire, Lecture seule, Masqué, Validation forcée, seuils, noms d’affichage, Utiliser l’IA et Counts as correction), sans confirmation et sans **Enregistrer les paramètres**. Les champs et groupes que vous avez créés sont conservés. N’y recourez que si vous souhaitez remplacer toutes vos modifications.
{% endhint %}

## Combiner des propriétés

**Masqué** et **Obligatoire** s’excluent mutuellement : activer **Masqué** désactive **Obligatoire** et **Validation forcée** pour la ligne. **Lecture seule** peut être combiné avec **Obligatoire** ; veillez à ce qu’un tel champ soit renseigné par l’extraction ou par un script, faute de quoi les utilisateurs ne peuvent pas terminer le document.

## Autres contrôles de cette vue

- **Créer un nouveau groupe** et **Créer un champ** ajoutent un groupe ou un champ. Voir [Ajouter et modifier des champs](adding-and-editing-fields.md).
- **Paramètres des données maîtres** ouvre la [configuration des données de base](master-data-settings.md).
- Les cases à cocher tout à gauche sélectionnent des champs. Le menu adjacent propose **Réaffecter le groupe de champ** pour les champs sélectionnés.
- L’icône d’**information** affiche les informations du champ. L’icône de corbeille supprime après confirmation un champ que vous avez créé et est verrouillée pour les champs standard. L’icône de traduction ouvre **Update translation key** pour le libellé du champ.
- Pour un sous-type, la page comporte un second onglet portant le nom du type de document parent et se terminant par **Fields (ReadOnly)**, qui affiche les champs du type de document parent.

Pour en savoir plus sur la validation et la correspondance, voir [Validation et Match Score](setting-validation-and-match-score.md).
