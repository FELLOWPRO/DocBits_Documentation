# Première et adjacente

Cette politique est destinée aux chaînes d'approbation fondées sur un centre de coûts et un demandeur. Elle renvoie deux résultats : le résultat de la première règle dont les conditions sont vraies, et le résultat d'une seconde règle liée à la première par le **demandeur** (*requisitioner*).

Fonctionnement :

1. Les règles sont vérifiées de haut en bas. La première règle dont toutes les conditions sont vraies fournit le premier résultat, généralement un utilisateur.
2. DocBits cherche ensuite une règle qui comporte une condition sur le champ **requisitioner** dont la valeur est l'utilisateur renvoyé par la première règle, et dont les autres conditions sont également vraies. Son résultat devient le second résultat, par exemple l'approbateur suivant de la chaîne.
3. Si aucune règle ne correspond à l'étape 1, l'arbre de décision signale qu'aucune condition correspondante n'a été trouvée pour le centre de coûts et l'utilisateur.

Comme la politique dépend des champs **requisitioner** et centre de coûts, utilisez-la uniquement pour des arbres de chaîne d'approbateurs de ce type. Pour toutes les autres décisions, utilisez [Première](first-policy.md), [Ordonnance sur les règles](rule-order-policy.md) ou une autre politique.

Pour obtenir la première correspondance et simplement la règle située juste en dessous, utilisez plutôt la politique **First & Next**.
