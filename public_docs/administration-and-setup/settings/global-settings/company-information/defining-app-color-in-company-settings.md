# Définir la couleur de l’application

## Aperçu

Le paramètre **Couleur de l’application** permet à un administrateur de définir la couleur principale de l’interface DocBits pour l’organisation. Il sert surtout à distinguer les environnements, par exemple un environnement de test, de bac à sable et de production : lorsque chacun a un aspect différent, les utilisateurs voient immédiatement dans quel environnement ils travaillent et risquent moins d’effectuer une action critique dans le mauvais.

La couleur de l’application est une carte de la page **Apparence**. Apparence contrôle aussi le thème de couleurs complet, le rayon des angles, la densité, l’ombre et la police ; voir [Apparence](../../appearance.md). Cette page décrit uniquement la carte Couleur de l’application. Elle ne fait plus partie de la page Informations sur l’entreprise.

## Où la trouver

Ouvrez **Paramètres → Organisation et accès → Apparence** (réservé aux administrateurs de l’organisation) et repérez la carte **Couleur de l’application** (*Personnalisez les couleurs et l’identité visuelle de l’application pour différents environnements*). La carte se trouve sous **Modèles** et au-dessus de **Général**.

## Définir la couleur de l’application

1. Cliquez sur l’icône pipette à droite du champ **Couleur**. Un sélecteur de couleur s’ouvre. Vous pouvez aussi saisir une valeur hexadécimale dans le champ : trois ou six chiffres, avec ou sans `#` initial (par exemple `#2388AE` ou `2388ae`) ; majuscules et minuscules fonctionnent.
2. Choisissez la couleur. Le champ **Couleur** affiche la valeur hexadécimale de la couleur sélectionnée. Pendant que vous saisissez ou choisissez, DocBits applique la couleur en direct à l’application dans votre propre session de navigateur, afin que vous puissiez l’évaluer immédiatement. Les autres utilisateurs ne voient encore rien. Si vous quittez la page sans enregistrer, la couleur précédente est rétablie.
3. Cliquez sur le bouton **Enregistrer** dans la barre d’en-tête de la page Apparence. Il n’y a pas d’enregistrement distinct pour la couleur de l’application : le même bouton enregistre aussi les modifications de thème que vous avez effectuées. Après l’enregistrement, l’interface utilise la nouvelle couleur.

Pour revenir à la couleur par défaut **#2388AE**, cliquez sur **Réinitialiser** sur la carte Couleur de l’application. Cela place seulement la valeur par défaut dans le champ (le bouton est désactivé lorsque la valeur par défaut est déjà définie) ; la modification prend effet lorsque vous cliquez sur **Enregistrer**. Le bouton **Réinitialiser le thème** de l’en-tête de page n’affecte pas la couleur de l’application ; voir [Apparence](../../appearance.md).

<figure><img src="../../../../.gitbook/assets/appearance-app-color-20261207-fr.png" alt="Carte Couleur de l’application sur la page Apparence avec le sélecteur de couleur ouvert"><figcaption><p>La carte Couleur de l’application avec le sélecteur de couleur ouvert par l’icône pipette.</p></figcaption></figure>

Si l’avis « Les thèmes d’organisation ne sont pas disponibles pour cette organisation » s’affiche sur la page Apparence, seule la partie thème est verrouillée. La couleur de l’application peut toujours être modifiée et enregistrée.

## Choisir des couleurs qui distinguent les environnements

* Donnez à chaque environnement sa propre couleur nettement différente, par exemple une couleur chaude comme le jaune ou l’orange pour un environnement de test, le bleu pour un bac à sable et la couleur par défaut pour la production.
* Choisissez des couleurs offrant un contraste suffisant avec le texte blanc et les arrière-plans blancs. Une couleur très claire (blanc ou gris clair) peut rendre les boutons et le texte difficiles à lire.
* Convenez du schéma de couleurs avec votre équipe et consignez-le par écrit, afin que chaque nouvel environnement le suive.

## Pages associées

* [Apparence](../../appearance.md)
* [Informations sur l’entreprise](README.md)
