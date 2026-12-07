# Mises en page par origine

{% embed url="https://youtu.be/-m45XGiIeig" %}
Paramètre Origin de DocBits expliqué : Normes de pays pour les formats de date et de nombre
{% endembed %}

DocBits excelle dans l'adaptation des mises en page de documents en fonction de leurs origines géographiques tout en standardisant des éléments tels que les formats de devise en fonction des paramètres du navigateur de l'utilisateur. Explorons comment vous pouvez utiliser le Layout Builder pour personnaliser les mises en page pour différentes origines, comme les États-Unis et l'Allemagne.

{% hint style="info" %}
Cette page décrit le builder basé sur l'origine. Il est utilisé pour les types de documents dont **Manage Layouts** est désactivé : le lien **Layouts** sur la carte du type de document ouvre **Layouts & Selection Rules**, et les mises en page s'ouvrent dans ce builder, avec un sélecteur d'origine en haut à gauche. Si **Manage Layouts** est activé, les règles de sélection choisissent la mise en page et l'origine n'est qu'une condition parmi beaucoup d'autres ; voir [Règles de sélection de mise en page](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md).
{% endhint %}

<figure><img src="../../../.gitbook/assets/s150-origin_layout_1-fr.png" alt="Générateur de mise en page avec les commandes françaises."><figcaption><p>Générateur de mise en page avec les commandes françaises.</p></figcaption></figure>

## **Comprendre la personnalisation basée sur l'origine**

* Standardisation de la devise et du format : Quelle que soit la devise ou le format du document original, DocBits convertit ces éléments en un format ISO standardisé sur le serveur, conformément aux paramètres du navigateur de l'utilisateur.
* Personnalisation de la mise en page géographique : Le système permet la personnalisation des mises en page de documents en fonction de leur origine géographique. Cela signifie que vous pouvez définir des champs et des formats spécifiques pour des documents de différents pays.

## **Exemple : Mises en page États-Unis vs Allemagne**

* Mise en page États-Unis : Pour une facture américaine, vous pourriez inclure des champs pour la taxe municipale (city tax), conformément à la structure fiscale courante aux États-Unis.
* Mise en page Allemagne : En revanche, une mise en page de facture allemande peut omettre le champ de taxe municipale, car ce n'est pas une charge standard en Allemagne.

## **Utilisation du Layout Builder**

* Sélectionner l'Origin Layout : Dans le Layout Builder, choisissez l'origine dans le sélecteur en haut à gauche. Cela charge la mise en page de cette origine ; s'il n'y en a pas encore, DocBits la crée. DocBits demande d'abord une confirmation si vous avez des modifications non enregistrées.
* Personnaliser les champs : Adaptez la mise en page en ajoutant ou en supprimant des champs. Par exemple, incluez 'City Tax' pour une mise en page américaine.
* Appliquer et tester : Une fois personnalisé, appliquez la mise en page à vos documents et testez pour garantir l'exactitude.

<figure><img src="../../../.gitbook/assets/origin_layout_2.svg" alt="Processus en quatre étapes : sélectionner l'Origin Layout, personnaliser les champs, appliquer la mise en page, tester l'exactitude"><figcaption></figcaption></figure>

## **Conseils pour une personnalisation efficace**

* Comprendre les différences régionales : Familiarisez-vous avec les nuances fiscales et de format des différentes régions.
* Mises à jour cohérentes : Mettez régulièrement à jour vos mises en page pour refléter tout changement dans les réglementations régionales.
* Retours des utilisateurs : Utilisez les retours des utilisateurs de différentes régions pour affiner davantage les mises en page.

## Appliquer la mise en page par défaut à plusieurs Origins

Lorsque vous souhaitez appliquer la mise en page par défaut à plusieurs origines, sélectionnez l'icône **Apply Default layout to Origins** dans l'en-tête du builder.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_3-fr.png" alt="Sélection d’origine ; les noms d’origine configurés restent inchangés."><figcaption><p>Sélection d’origine ; les noms d’origine configurés restent inchangés.</p></figcaption></figure>

Une fenêtre contextuelle apparaîtra où vous pouvez sélectionner les origines auxquelles vous souhaitez appliquer la mise en page par défaut. Vous pouvez utiliser **Tout sélectionner** ou **Tout désélectionner** pour gérer rapidement votre sélection. La fenêtre contextuelle affiche le nombre d'origines actuellement sélectionnées.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_4-fr.png" alt="Dialogue d’application de la mise en page par défaut aux origines."><figcaption><p>Dialogue d’application de la mise en page par défaut aux origines.</p></figcaption></figure>

Après avoir fait votre sélection, cliquez sur **Appliquer aux Origins**. Un message de succès confirmera que les origines ont été mises à jour.
