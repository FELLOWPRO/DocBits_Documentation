# VESTA · Versão de dezembro V2612 (Prevista)

> **Disponível no ambiente de testes desde 8 de dezembro de 2026. A entrada em produção está prevista para quarta-feira, 16 de dezembro de 2026.**

Esta antevisão reflete o ambiente de testes em 11 de dezembro. A disponibilidade depende da versão final, dos módulos ativos e das permissões.

## Novas funcionalidades

### Company Brain

Faça perguntas sobre os documentos da sua organização e abra os excertos citados para confirmar as respostas. Por exemplo, compare uma ficha de produto com os certificados do fornecedor para identificar qual expira primeiro e qual não tem data de validade.

Os administradores podem ativar o Company Brain em **Definições → Módulos → Integração de documentos**. As equipas podem organizar documentos em bases de conhecimento, partilhar fontes e utilizar agentes para questões recorrentes.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** Veja por que motivo um documento exigiu intervenção manual. Filtre por fornecedor, período ou tipo de documento e abra os documentos em causa num painel lateral.
* **Fluxos de trabalho.** Pesquise os registos pelo ID do documento, abra-os numa janela separada e adicione notas aos cartões do fluxo.
* **Ordens de compra e faturas eletrónicas.** Compare o PDF com os dados da encomenda lado a lado. As regras e os scripts também podem verificar o conteúdo original da fatura eletrónica.

## Melhorias

O editor de esquemas permite anular, refazer e pré-visualizar alterações. As exportações do painel utilizam os formatos de número e de data do Excel para facilitar os cálculos e a ordenação.

## Desempenho

A aplicação obtém os dados das subscrições uma vez por sessão e carrega os saldos apenas quando necessário. Ao guardar um documento, o DocBits limpa apenas as entradas de cache afetadas e evita processar os valores extraídos duas vezes.

Num ensaio com um documento sintético de 10,02 MB no ambiente de testes, a preparação dos dados demorou **menos 54,8%**. A poupança total depende do tamanho do documento, das regras e da carga do sistema.

## Correções de erros

* Nas faturas CII, os acréscimos ao preço são incluídos nos encargos de cada linha e no total de encargos do cabeçalho.
* A opção de divisão por código de barras ou QR mantém-se depois de recarregar a página. A lista do filtro de responsáveis já não regressa ao início ao deslocar-se para baixo.
* Uma nova importação de uma encomenda de grande dimensão preserva as respetivas linhas. Quando um fluxo atinge o limite de aninhamento, é apresentada a razão da paragem.

## A versão em números

De 17 de novembro a 11 de dezembro, os históricos de versões abrangeram 1 804 pedidos de integração, incluindo 53 do pacote Company Brain. Os 16 repositórios de serviços registaram um aumento líquido de 12 864 definições de testes. Foram registados 1 855 novos identificadores de casos de teste e pelo menos 486 712 execuções automatizadas no ambiente de testes, incluindo repetições em diferentes versões.

[Notas de versão](README.md) · [VESTA · Versão de novembro V2611](vesta-hotfix-18-november-2026.md)
