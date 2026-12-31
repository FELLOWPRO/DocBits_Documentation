# Verificar a cache da PWA

Após uma atualização, o DocBits apresenta uma página em branco ou continua a carregar ficheiros antigos? Um administrador pode verificar a versão carregada, as caches e os registos de Service Workers no navegador afetado. Estas informações ajudam a identificar a causa do problema.

## Abrir o diagnóstico

Abra `/debug/pwa-cache-status` no ambiente afetado. Em produção, use `https://app.docbits.com/debug/pwa-cache-status`. A página não está na barra lateral. No painel também pode abrir a [pesquisa rápida global](../global-quick-search.md) com **Ctrl + K** (**Cmd + K** no macOS), procurar **PWA Cache Status** e premir **Enter** sobre o resultado.

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-pt-20261231.png" alt="Diagnóstico dos Service Workers, das versões e das caches com quatro botões de manutenção"><figcaption><p>Os comandos continuam em inglês com o perfil em português. Os nomes das caches estão ocultos. As versões e as contagens variam com o navegador e o ambiente.</p></figcaption></figure>

## Interpretar os valores

- Em **Service Worker**, **Available** indica se o navegador suporta a funcionalidade. **Registrations** conta os registos para a origem atual. **Yes** não confirma que a PWA esteja instalada, que um Service Worker controle a página ou que a aplicação funcione corretamente.
- **Version** compara a versão carregada (**Current**) com a referência guardada no navegador (**Stored**). **Mismatch** apresenta **Yes** apenas quando ambos os valores são conhecidos e diferentes. Se **Current** estiver vazio ou **Stored** indicar **Not set**, pode aparecer **No** mesmo com ficheiros antigos.
- **Cached Items** apresenta os nomes e o número de caches em CacheStorage para esta origem. **No caches found** refere-se apenas a esta lista. A contagem exclui os ficheiros individuais, a cache HTTP normal e os restantes dados do navegador.

Uma funcionalidade indisponível ou um erro de leitura também pode deixar um campo vazio ou uma contagem a zero.

## Escolher uma ação

**Atenção** — A origem é definida pelo protocolo, pelo nome do servidor e pela porta. A limpeza abrange todos os caminhos da mesma origem e pode remover recursos de outras aplicações disponíveis sem ligação à rede. O próximo carregamento pode demorar mais tempo e exigir uma ligação à rede.

| Comando | Efeito |
| --- | --- |
| **Reload Page** | Recarrega a página normalmente. O navegador pode continuar a usar as caches e os Service Workers. |
| **Clear All Caches** | Tenta eliminar todas as caches de CacheStorage para esta origem e atualiza o diagnóstico. |
| **Unregister Service Workers** | Tenta cancelar todos os registos de Service Workers desta origem e atualiza a vista. Volte a verificar o número de registos. |
| **Emergency Cleanup** | Tenta executar as duas operações e agenda um recarregamento normal. O DocBits só tenta guardar a nova referência se ambas as operações forem bem-sucedidas e a versão atual for conhecida. A gravação também pode falhar. Se a limpeza falhar, mantém-se a referência anterior. |

## Se a página continuar em branco

1. Anote os valores de **Current**, **Stored** e **Mismatch**, o número de registos e os nomes das caches.
2. Experimente primeiro **Reload Page**.
3. Se o problema persistir, verifique a origem e avalie o risco de perda de dados. Se for adequado eliminar os dados, selecione **Clear All Caches**, recarregue a página e compare os resultados.
4. Reserve **Emergency Cleanup** para os casos em que a página continua em branco. Confirme os valores mesmo após uma mensagem de sucesso ou um recarregamento automático.
5. Se a operação falhar, conserve a referência anterior para o diagnóstico. Abra o [Debug Collector](../debug-collector.md) com **Ctrl + Shift + P** e retire os dados confidenciais do relatório antes de o enviar ao suporte.
