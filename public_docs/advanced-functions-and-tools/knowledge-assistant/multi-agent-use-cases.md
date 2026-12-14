# 12 casos práticos com vários agentes

Que tarefa consome tempo da sua equipa todas as semanas? Escolha um caso e experimente-o primeiro com os dados fictícios do pedido. Não precisa de ficheiros próprios.

## Que tarefa pretende resolver?

Selecione abaixo o seu domínio. Os casos breves funcionam diretamente no chat. Nas páginas de exercícios ligadas encontra ficheiros, funções e perguntas de controlo para o trabalho com bases de conhecimento próprias.

| Oficina prática | Pergunta | Grandeza medida |
| --- | --- | --- |
| [Compras](multi-agent-use-cases/supplier-change.md) | Que componentes teríamos de reavaliar numa mudança? | Artigos sem comprovação correspondente |
| [Manutenção](multi-agent-use-cases/maintenance-handover.md) | Qual das duas bombas de aspeto igual foi convertida? | Perguntas do substituto até à escolha correta da peça |
| [Vendas](multi-agent-use-cases/tender-check.md) | Que posição ainda não podemos oferecer de forma vinculativa? | Requisitos em aberto antes da entrega da proposta |
| [Serviço](multi-agent-use-cases/service-diagnosis.md) | O novo defeito tem a mesma causa do último? | Casos com solução comprovada na primeira conversa |
| [Escritório de advogados](multi-agent-use-cases/legal-offers.md) | Que valores foram efetivamente oferecidos? | Minutas classificadas incorretamente como oferta |
| [Imobiliário](multi-agent-use-cases/property-charges.md) | Que prestação foi contabilizada duas vezes? | Posições registadas em duplicado para reverificação |
| [Recursos humanos](multi-agent-use-cases/onboarding.md) | Como reconhece uma nova colega que o processo padrão aqui não chega? | Exceções corretamente reconhecidas num teste às cegas |
| [Construção](multi-agent-use-cases/construction-changes.md) | Que prestação mudou em relação ao estado encomendado? | Alterações sem encomenda associada |
| [Logística](multi-agent-use-cases/freight-handover.md) | Em que ponto de transmissão está documentada a primeira divergência? | Tempo até ao processo de comprovativos completo |
| [TI](multi-agent-use-cases/it-instructions.md) | Que instrução de trabalho temos de rever após a atualização? | Passos desatualizados após a atualização |
| [Qualidade](multi-agent-use-cases/quality-check.md) | A medida corretiva foi verificada no lote seguinte? | Medidas sem reverificação documentada |
| [Atendimento ao cliente](multi-agent-use-cases/customer-promises.md) | Que compromissos da última conversa estão ainda em aberto? | Compromissos com estado não esclarecido |

[Todos os doze pacotes de exercícios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/Company-Brain-pt-144.zip) · [Tempo necessário e projeto-piloto](multi-agent-use-cases/pilot.md)

## Início com dois agentes

1. Abra um novo chat no Company Brain. Selecione abaixo do campo de entrada o agente para pesquisa aprofundada. Copie todo o pedido de um exemplo para o campo de entrada e envie-o.
2. Abra as chamadas de ferramentas e verifique se ambas as subtarefas estão concluídas. Dois parágrafos sozinhos não provam delegação. Se a função faltar, execute as duas verificações em chats separados e compare os resultados você mesmo.

As imagens mostram o pedido ou parte dele. Copie o texto completo do bloco de código. A mudança de fornecedor inclui ainda uma resposta real do ambiente de teste. Compare os resultados com as respostas de referência. A sua equipa decide o que aprovar.

[Como funciona a colaboração dos agentes](multi-agent.md) · [Configurar base de conhecimento com ficheiros de exemplo](knowledge-transfer.md)

## 1. Compras · Mudança de fornecedor

Que componentes teríamos de reavaliar numa mudança?

**Documentos para o teste prático** · Lista de materiais, comunicação de alteração, lista de aprovações

**Pedido para copiar**

```text
Que componentes teríamos de reavaliar numa mudança?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A lista de materiais S1 inclui D7/A. A alteração S2 substitui D7/A por D7/B. A aprovação S3 menciona apenas D7/A.
Agente A · Associe números de artigo antigos e novos. Marque associações não esclarecidas.
Agente B · Determine a que número de artigo e revisão se refere cada aprovação.
Aguarde por ambos. Combine os resultados através de Artigo e revisão. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-1.png" alt="Mudança de fornecedor · No chat antes do envio"><figcaption><p>Mudança de fornecedor · No chat antes do envio</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-pt-13.png" alt="Resposta obtida no teste de mudança de fornecedor. A aprovação menciona apenas D7/A."><figcaption><p>Resposta obtida no teste de mudança de fornecedor. A aprovação menciona apenas D7/A.</p></figcaption></figure>

**Resposta de controlo** · Falta a aprovação para D7/B. As compras pedem esclarecimento sobre a nova revisão antes de encomendar.

* Responsável · Compras e direção de qualidade
* Grandeza medida · Artigos sem comprovação correspondente

## 2. Manutenção · Preservar o conhecimento antes da reforma

Qual das duas bombas de aspeto igual foi convertida?

**Documentos para o teste prático** · Registo de transmissão, livro de manutenção, lista de peças sobresselentes

**Pedido para copiar**

```text
Qual das duas bombas de aspeto igual foi convertida?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A transmissão H1 indica P7-12 e P7-13. O livro de manutenção H2 regista a conversão de P7-13. Segundo H3, apenas a bomba convertida precisa de D8 em vez de D7.
Agente A · Procure alcunhas e números de série correspondentes. Indique casos duvidosos.
Agente B · Associe a cada número de série a última conversão documentada e a peça sobresselente adequada.
Aguarde por ambos. Combine os resultados através de Número de série. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-2.png" alt="Preservar o conhecimento antes da reforma · No chat antes do envio"><figcaption><p>Preservar o conhecimento antes da reforma · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · P7-13 precisa de D8. O substituto verifica o número de série no equipamento antes de encomendar a peça.

* Responsável · Chefe de turno
* Grandeza medida · Perguntas do substituto até à escolha correta da peça

## 3. Vendas · Concurso público

Que posição ainda não podemos oferecer de forma vinculativa?

**Documentos para o teste prático** · Mapa de medições, fichas de produto, adendas

**Pedido para copiar**

```text
Que posição ainda não podemos oferecer de forma vinculativa?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A posição 14 exige segundo T1 pelo menos 60 litros por minuto. A ficha técnica T2 comprova 55 litros por minuto. A adenda T3 altera apenas a cor.
Agente A · Extraia todos os requisitos obrigatórios com número de posição e unidade.
Agente B · Procure nas fichas de produto aprovadas o valor comprovado e a unidade.
Aguarde por ambos. Combine os resultados através de Posição e unidade. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-3.png" alt="Concurso público · No chat antes do envio"><figcaption><p>Concurso público · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · Faltam 5 litros por minuto para a posição 14. As vendas esclarecem uma alternativa antes de prometer o desempenho.

* Responsável · Direção de vendas
* Grandeza medida · Requisitos em aberto antes da entrega da proposta

## 4. Serviço · Reclamação

O novo defeito tem a mesma causa do último?

**Documentos para o teste prático** · Tickets de avaria, notas de versão, relatórios de intervenção

**Pedido para copiar**

```text
O novo defeito tem a mesma causa do último?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
O ticket F1 reporta E7 no modelo M4 com versão 3.2. O relatório F2 descreve E7 no M4 com versão 3.1 após uma rutura de cabo. Falta um teste para 3.2.
Agente A · Compare sintomas, série de construção e estado do software. Trate semelhanças como indicações.
Agente B · Verifique que medidas foram documentadas para exatamente este estado e se o defeito voltou.
Aguarde por ambos. Combine os resultados através de Série de construção e versão. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-4.png" alt="Reclamação · No chat antes do envio"><figcaption><p>Reclamação · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · O código de defeito coincide. Para a versão mais recente a causa está em aberto. O serviço solicita o registo de ensaio.

* Responsável · Direção de serviço
* Grandeza medida · Casos com solução comprovada na primeira conversa

## 5. Escritório de advogados · Preparar um acordo

Que valores foram efetivamente oferecidos?

**Documentos para o teste prático** · Carta do advogado, minuta e nota interna do mesmo processo

**Pedido para copiar**

```text
Que valores foram efetivamente oferecidos?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Processo L7 de 12 de maio. A carta L1 oferece 8200 EUR sob reserva de aceitação. A minuta L2 indica 9000 EUR. A nota interna L3 indica 9500 EUR.
Agente A · Liste apenas afirmações da parte contrária com valor, reserva, data e local da passagem.
Agente B · Associe cada valor a uma fonte. Separe quadro interno, minuta e carta recebida.
Aguarde por ambos. Combine os resultados através de Referência do processo e estado do documento. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-5.png" alt="Preparar um acordo · No chat antes do envio"><figcaption><p>Preparar um acordo · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · Apenas 8200 EUR provêm da carta da parte contrária. O escritório verifica a reserva e mantém o limite interno fora da resposta.

* Responsável · Advogada ou advogado responsável
* Grandeza medida · Minutas classificadas incorretamente como oferta

## 6. Imobiliário · Verificar despesas de condomínio

Que prestação foi contabilizada duas vezes?

**Documentos para o teste prático** · Contrato de manutenção, relatórios do administrador, faturas

**Pedido para copiar**

```text
Que prestação foi contabilizada duas vezes?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Edifício B em março. O contrato V1 inclui a deslocação para a manutenção W4. O relatório V2 confirma W4. A fatura V3 cobra adicionalmente 85 EUR de deslocação.
Agente A · Determine por imóvel as prestações incluídas na taxa fixa.
Agente B · Associe prestações adicionais faturadas aos relatórios de intervenção.
Aguarde por ambos. Combine os resultados através de Imóvel, período e prestação. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-6.png" alt="Verificar despesas de condomínio · No chat antes do envio"><figcaption><p>Verificar despesas de condomínio · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · A gestão pergunta ao prestador por que motivo cobrou 85 EUR pela deslocação para a manutenção W4. É preciso confirmar a duplicação antes de ajustar o valor.

* Responsável · Gestão de imóveis
* Grandeza medida · Posições registadas em duplicado para reverificação

## 7. Recursos humanos · Integração

Como reconhece uma nova colega que o processo padrão aqui não chega?

**Documentos para o teste prático** · Transmissão verificada, instrução de trabalho, casos de exceção anonimizados

**Pedido para copiar**

```text
Como reconhece uma nova colega que o processo padrão aqui não chega?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A instrução de trabalho A1 permite reenvio após verificação do endereço. A transmissão A2 exige consulta em caso de endereço de entrega divergente. O caso A3 indica um novo endereço de entrega.
Agente A · Crie a partir da instrução de trabalho em vigor os passos normais.
Agente B · Encontre nos registos de casos as características que desencadearam uma pergunta.
Aguarde por ambos. Combine os resultados através de Passo do processo. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-7.png" alt="Integração · No chat antes do envio"><figcaption><p>Integração · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · A nova colega reconhece a exceção e esclarece o endereço antes do envio. A chefia de equipa complementa a instrução de trabalho após verificação.

* Responsável · Chefe de equipa
* Grandeza medida · Exceções corretamente reconhecidas num teste às cegas

## 8. Construção · Verificar adenda

Que prestação mudou em relação ao estado encomendado?

**Documentos para o teste prático** · Mapa de medições, ordem de alteração, diário de obra

**Pedido para copiar**

```text
Que prestação mudou em relação ao estado encomendado?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Encomenda B8, posição 6. O mapa B1 indica 40 m. A ordem de alteração B2 aumenta para 45 m. O diário de obra B3 documenta a 14 de maio 48 m.
Agente A · Liste separadamente as quantidades originalmente encomendadas e as posições alteradas.
Agente B · Procure a execução efetivamente documentada com data. Marque comprovações em falta.
Aguarde por ambos. Combine os resultados através de Encomenda e posição. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-8.png" alt="Verificar adenda · No chat antes do envio"><figcaption><p>Verificar adenda · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · A direção de obra procura a encomenda para os 3 m adicionais. Os 40 m originalmente encomendados são a base errada para esta diferença.

* Responsável · Direção de projeto
* Grandeza medida · Alterações sem encomenda associada

## 9. Logística · Dano no transporte

Em que ponto de transmissão está documentada a primeira divergência?

**Documentos para o teste prático** · Lista de embalagem, carta de transporte, registo de receção de mercadorias, descrições de imagens

**Pedido para copiar**

```text
Em que ponto de transmissão está documentada a primeira divergência?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Expedição S9. A lista de embalagem P1 indica às 08 horas 12 caixas. A carta de transporte P2 indica às 09 horas 12. A receção P3 conta às 14 horas 11. Falta um controlo intermédio.
Agente A · Crie uma cronologia por número de expedição com quantidade e estado.
Agente B · Verifique a primeira divergência e liste todas as lacunas na cadeia de transmissão. Não derive responsabilidade.
Aguarde por ambos. Combine os resultados através de Número de expedição e momento. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-9.png" alt="Dano no transporte · No chat antes do envio"><figcaption><p>Dano no transporte · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · Às 14 horas falta comprovivamente pela primeira vez uma caixa. A logística solicita o comprovativo de transmissão. O momento da perda permanece em aberto.

* Responsável · Equipa de reclamações
* Grandeza medida · Tempo até ao processo de comprovativos completo

## 10. TI · Mudança de versão

Que instrução de trabalho temos de rever após a atualização?

**Documentos para o teste prático** · Notas de versão, manuais internos, casos de suporte limpos

**Pedido para copiar**

```text
Que instrução de trabalho temos de rever após a atualização?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A versão R4 renomeia no aviso I1 a opção Envio imediato para Envio direto. O manual I2 usa no passo 3 Envio imediato. O ticket I3 remete para o passo 3.
Agente A · Liste as definições alteradas com a designação anterior e a nova.
Agente B · Procure manuais e casos com as designações antigas. Indique cada passo afetado.
Aguarde por ambos. Combine os resultados através de Versão e definição. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-10.png" alt="Mudança de versão · No chat antes do envio"><figcaption><p>Mudança de versão · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · A redação atualiza o passo 3 e verifica a referência no caso de suporte. Pede a uma pessoa nova que encontre a opção.

* Responsável · Responsáveis de produto
* Grandeza medida · Passos desatualizados após a atualização

## 11. Qualidade · Desvio recorrente

A medida corretiva foi verificada no lote seguinte?

**Documentos para o teste prático** · Registos de inspeção, lista de medidas, relatório de acompanhamento

**Pedido para copiar**

```text
A medida corretiva foi verificada no lote seguinte?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Lote Q8, medida M2. O relatório Q1 exige até 15 de junho uma troca de filtro. Q2 comunica a 12 de junho como concluído. Para o lote seguinte Q9 falta em Q3 um valor de medição.
Agente A · Determine por desvio a medida acordada e a data alvo.
Agente B · Procure no relatório de acompanhamento a comprovação de eficácia. Uma nota de fecho sozinha não basta.
Aguarde por ambos. Combine os resultados através de Lote e ID da medida. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-11.png" alt="Desvio recorrente · No chat antes do envio"><figcaption><p>Desvio recorrente · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · A troca de filtro está documentada. O controlo de qualidade exige para Q9 o valor de medição antes de confirmar a eficácia.

* Responsável · Direção de qualidade
* Grandeza medida · Medidas sem reverificação documentada

## 12. Atendimento ao cliente · Renovação de contrato

Que compromissos da última conversa estão ainda em aberto?

**Documentos para o teste prático** · Registo da conversa, contrato, adenda, relatório de prestação

**Pedido para copiar**

```text
Que compromissos da última conversa estão ainda em aberto?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Cliente K4. O registo K1 indica o desejo de suporte diário. A adenda K2 confirma relatórios semanais. A comprovação K3 contém apenas o relatório mensal.
Agente A · Distinga pedido do cliente, afirmação verbal e compromisso confirmado por escrito.
Agente B · Verifique a que compromissos escritos existe comprovação de prestação.
Aguarde por ambos. Combine os resultados através de Identificação do cliente e prestação. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pt-12.png" alt="Renovação de contrato · No chat antes do envio"><figcaption><p>Renovação de contrato · No chat antes do envio</p></figcaption></figure>

**Resposta de controlo** · O gestor de cliente pergunta pelos relatórios semanais. Para o suporte diário existe aqui apenas um desejo.

* Responsável · Responsáveis de cliente
* Grandeza medida · Compromissos com estado não esclarecido

## Do exemplo ao ensaio-piloto próprio

Crie a sua própria base de conhecimento para o teste. Inclua apenas documentos autorizados. Substitua no pedido os dados fictícios por uma referência a esta coleção. Peça para indicar em cada resultado o ficheiro e o local da passagem.

Remova numa cópia de teste uma comprovação. A lacuna é detetada? Compare também um caso com indicações contraditórias. Peça a uma segunda pessoa que verifique as afirmações face aos originais.

Meça os minutos por caso antes e depois do teste, incluindo verificação das fontes e retrabalho. Com 24 casos por mês e 15 em vez de 20 minutos por caso, a equipa poupa 120 minutos. Isto é um exemplo de cálculo. Registe também exceções não detetadas e falsos alarmes.

[Como funciona a colaboração dos agentes](multi-agent.md) · [Configurar base de conhecimento com ficheiros de exemplo](knowledge-transfer.md)
