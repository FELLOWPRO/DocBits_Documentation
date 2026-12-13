---
description: Ligue o DocBits ao Claude para perguntar sobre os seus dados de ERP sincronizados, comparar ordens de compra com entregas e faturas e criar gráficos e relatórios.
---

# Os seus dados de ERP no Claude

Peça ao Claude para comparar o que encomendou, o que chegou e o que foi faturado. Utiliza os registos de ERP sincronizados com o DocBits, pelo que pode acompanhar uma diferença de quantidade, pedir os documentos de origem e transformar o resultado num gráfico.

## Ligar o DocBits ao Claude

1. Adicione o DocBits MCP como conector personalizado no Claude. O [Quick Connect](../quick-connect.md) indica o endpoint da sua região e do seu ambiente. Numa conta Claude de empresa, o administrador pode ter de adicionar o conector primeiro.
2. Ligue-se com as suas credenciais do DocBits e aprove o acesso.
3. Inicie uma nova conversa com o conector DocBits ativado. Pergunte ao Claude que dados pode ler e, em seguida, experimente uma pergunta sobre uma ordem de compra que conheça.

O Claude utiliza as permissões da sua conta DocBits. Os registos de ERP sobre os quais pode perguntar são os que estão disponíveis no DocBits.

## ERP Insights · Londres

Comece com uma ordem de compra e peça ao Claude para a comparar com as guias de entrega e as faturas. Pode acompanhar qualquer diferença na mesma conversa e perguntar quais os documentos que utilizou.

*Idioma do vídeo · inglês*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[Ver com legendas em inglês](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> Compare a ordem de compra [number] com as respetivas guias de entrega e faturas. Mostre as quantidades de cada linha num gráfico e explique quaisquer diferenças. Mantenha separadas as diferentes unidades de medida e liste os documentos que comparou.

## Procurar problemas recorrentes de fornecedores

Também pode perguntar sobre um padrão em várias ordens:

> Que fornecedores entregaram repetidamente menos do que encomendámos? Compare as ordens com os registos de entrega e as faturas. Mostre as diferenças por fornecedor e liste os registos que devo verificar.

Se os seus registos incluírem datas de entrega acordadas e datas de receção efetivas, experimente:

> Que fornecedores entregaram depois da data acordada? Mostre as entregas atrasadas num gráfico. Liste os registos em que faltam datas, para eu saber o que não conseguiu verificar.

## Infor insights e briefings matinais: explicação

*Idioma do vídeo · inglês*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[Abrir o leitor de vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## Experimente esta pergunta

> Que problemas de exportação da Infor devo analisar primeiro? Agrupe por motivo as respostas armazenadas no DocBits e mostre-as num gráfico. Diga-me o que fazer a seguir e indique quando os dados foram registados.

Verifique quando os dados foram registados ou sincronizados pela última vez antes de agir com base no resultado.

## Tornar o briefing uma rotina

Quando tiver um relatório de que goste, pode utilizar as mesmas perguntas para um briefing diário:

> Prepare um briefing para os dias úteis às 08:00 em [timezone]. Inclua diferenças de quantidade, entregas atrasadas que consiga verificar e as faturas que devo rever primeiro. Adicione gráficos e liste os documentos por detrás de cada problema.

Utilize as [tarefas agendadas do Claude](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) numa conta Cowork ou Claude suportada para configurar isto. Reveja o agendamento, o fuso horário e o acesso ao DocBits propostos antes de guardar. 08:00 é a hora de início prevista; o relatório final pode chegar mais tarde.

## Continue na documentação

- [Prompts de análise e relatórios](../examples.md#analytics-and-reporting)
- [Ligar o DocBits MCP](../setup-and-configuration.md)
- [Ver todos os exemplos em vídeo](README.md)
