# Primeiro e Adjacente

Esta política destina-se a cadeias de aprovação baseadas num centro de custo e num requisitante. Devolve dois resultados: o resultado da primeira regra cujas condições são verdadeiras e o resultado de uma segunda regra que está ligada à primeira através do **requisitante** (requisitioner).

Como funciona:

1. As regras são verificadas de cima para baixo. A primeira regra cujas condições são todas verdadeiras fornece o primeiro resultado, normalmente um utilizador.
2. O DocBits procura então uma regra que tenha uma condição sobre o campo **requisitioner** cujo valor seja o utilizador devolvido pela primeira regra e cujas restantes condições também sejam verdadeiras. O seu resultado passa a ser o segundo resultado, por exemplo o aprovador seguinte na cadeia.
3. Se nenhuma regra corresponder no passo 1, a árvore de decisão indica que não foram encontradas condições correspondentes para o centro de custo e o utilizador.

Como a política depende dos campos **requisitioner** e de centro de custo, use-a apenas para árvores deste tipo, de cadeias de aprovadores. Para todas as outras decisões, use [Primeiro](first-policy.md), [Ordem das Regras](rule-order-policy.md) ou outra política.

Para obter a primeira correspondência e simplesmente a regra imediatamente abaixo, use antes a política **First & Next**.
