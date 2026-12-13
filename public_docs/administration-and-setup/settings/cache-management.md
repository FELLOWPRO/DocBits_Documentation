# Gestion du cache

DocBits conserve temporairement certaines données dans un cache afin que les pages se chargent plus vite. La **Gestion du cache** permet à un administrateur de vider ce cache pour l'organisation. Utilisez-la lorsqu'une page continue d'afficher des informations obsolètes après la modification des données ou des paramètres sous-jacents, ou lorsque le support DocBits vous le demande.

Ouvrez **Paramètres → Système et administration → Licences système → Gestion du cache**. La page est disponible pour les administrateurs.

<figure><img src="../../.gitbook/assets/site-complete-cache-context-fr.png" alt="Page Gestion du cache avec le bouton Effacer le cache"><figcaption><p>Gestion du cache avec le bouton Effacer le cache.</p></figcaption></figure>

## Effacer le cache

1. Sélectionnez **Effacer le cache** en haut à droite du panneau **Gestion du cache**.
2. Attendez le message de confirmation **Cache cleared successfully**. Si le vidage échoue, un message d'erreur s'affiche à la place.
3. Rechargez la vue qui affichait des données obsolètes et vérifiez qu'elle affiche maintenant les valeurs attendues.

Le vidage du cache ne supprime ni documents ni paramètres. Les données qui étaient en cache doivent être rechargées ensuite ; les premières vues après le vidage peuvent donc être un peu plus lentes.

{% hint style="info" %}
**Effacer le cache** est la seule action de cette page. Il n'existe ni commutateurs ni limites de durée pour des caches individuels.
{% endhint %}

**Guides associés** · [Infrastructure](infrastructure.md)
