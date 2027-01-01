# Incluir documentos anteriores

O DocBits registra um resultado Touchless **enquanto um documento percorre o processamento**. Um documento concluído antes da ativação do Touchless Intelligence ainda não tem resultado e, por isso, falta em todos os números do relatório. A digitalização descrita aqui reconstrói esses resultados a partir do histórico dos documentos, de modo que o relatório também abranja o período anterior à ativação da função.

Você só precisa disso uma vez. Depois da digitalização, cada novo documento recebe o seu resultado em tempo real.

## Iniciar a digitalização

Um administrador a inicia nas configurações, não no relatório:

1. Abra **Settings → Document Processing → Module → Dashboards & Analytics**.
2. Verifique se **Analytics dashboard** está ligado. O cartão da digitalização só aparece enquanto ele estiver ligado.
3. No cartão **Inclua documentos anteriores no relatório Touchless**, selecione **Digitalize documentos anteriores**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-status-pt.png" alt="Digitalização de documentos anteriores com o estado Ainda não foi executado"><figcaption><p>A digitalização ainda não começou. Se apenas vir o estado, peça a um administrador que inicie a digitalização nas definições do módulo.</p></figcaption></figure>

A digitalização abrange os **últimos 12 meses**. Ela apenas lê o histórico dos documentos e acrescenta dados ao relatório. Não altera nenhum documento nem nenhuma configuração. Se você não tiver permissão para iniciar a digitalização, o DocBits responde com a mensagem **Você não tem permissão para iniciar a verificação.**

## O que você vê durante a execução

| Exibição | Significado |
| --- | --- |
| **Ainda não foi executado** | A digitalização nunca foi iniciada. |
| **Analisando…** | Os documentos estão sendo lidos. Uma barra e uma porcentagem mostram o progresso, e uma linha como **1.200 de 4.000 documentos digitalizados** informa os números. |
| **Escaneado – calculando os resultados** | Todos os documentos foram lidos. A linha **Os documentos 120 ainda estão sendo calculados.** faz a contagem regressiva enquanto os números do relatório são derivados. |
| **Concluído** | Pronto. A linha **4.000 documentos anteriores fazem parte do relatório** informa quantos foram acrescentados. |
| **Cancelado – os documentos já digitalizados serão mantidos.** | Você selecionou **Cancelar digitalização**. Nada do que já foi digitalizado se perde. |
| **Parou de responder – você pode iniciá-lo novamente.** | A digitalização parou, por exemplo porque um serviço foi reiniciado. Selecione **Continuar a digitalização**. |
| **Reprovado** | Não foi possível concluir a digitalização. Selecione **Continuar a digitalização** para tentar de novo. |

**Cancelar digitalização** fica disponível enquanto a digitalização está em execução. **Continuar a digitalização** aparece depois de um cancelamento, de uma falha ou de uma parada, enquanto ainda faltarem documentos, e retoma de onde a digitalização terminou. Quando todos os documentos dos 12 meses têm o seu resultado, não há mais nada para iniciar.

Se aparecer a linha **Os documentos 3 não puderam ser digitalizados.**, o DocBits não conseguiu reconstruir o resultado desses documentos. Eles são contados à parte e não interrompem a digitalização. Se o número for grande, entre em contato com o suporte do DocBits e informe o número.

## Como um resultado é reconstruído

O DocBits reproduz o histórico registrado de cada documento segundo **as mesmas regras que avaliam um documento em tempo real**. Um documento reconstruído e um documento em tempo real são, portanto, classificados nos resultados (Pure touchless, apenas aprovação, AP assisted, Process exception) por um único conjunto de regras. O DocBits armazena um resultado reconstruído com a marca de reconstruído, para que ele possa ser distinguido de uma observação em tempo real.

### O que o histórico não consegue mostrar

* **Uma correção que nunca alterou o status.** Se uma pessoa corrigiu um campo ou uma tabela e o status do documento não mudou, o histórico não guarda nenhum vestígio. Esse documento pode parecer touchless sem que tenha sido.
* **Documentos sem um histórico utilizável.** Para eles, o DocBits usa o usuário que salvou o documento por último. Um palpite errado aqui só pode contar um documento como tocado, nunca como touchless.

Trate os números do período reconstruído como uma **boa estimativa, não como uma contagem exata**. Os números do período posterior à digitalização são exatos, porque são registrados em tempo real. Ao comparar um período anterior e outro posterior à ativação da função, mencione que a parte anterior é reconstruída.

## Ler o relatório depois

Depois de **Concluído**, selecione **90D** no relatório. Os documentos anteriores são incluídos nos indicadores principais e na tendência. Um documento concluído há muito tempo e contado como **Process exception** com o motivo **Preso no pipeline** é explicado em [Preso no pipeline](touchless-dashboard.md), no guia Usar o painel.

## Páginas relacionadas

* [Touchless Intelligence](.)
* [Usar o painel](touchless-dashboard.md)
* [Métricas e cálculo](touchless-metrics.md)
