## Resumo dos Comandos

| Comando | Assinatura / Uso rápido | O que faz |
| :--- | :--- | :--- |
| **[`set`](comandos/set.md)** | `set.window(...)`<br>`set.frame(...)`<br>`set.label(...)`<br>`set.button(...)` | Cria janelas e componentes visuais (com suporte a blocos `with` e parâmetros como `name`, `locate` e `on_click`). |
| **[`mod`](comandos/mod.md)** | `mod(target_name, **prop)` | Localiza um alvo pelo nome, aplica propriedades dinamicamente (`setattr`) e chama `.update()` se disponível. |
| **[`get`](comandos/get.md)** | `get(target_name, prop)` | Resolve o alvo pelo nome e retorna o valor da propriedade solicitada (ou lança `AttributeError` se não existir). |
| **[`name`](comandos/name.md)** | `name(alvo)` ou `name(janela, elem)`<br>Encadeia `.mod(...)` / `.get(...)` | Resolve janelas ou elementos registrados em `state.windows` e permite modificar ou ler propriedades (mapeando `content`/`value` quando necessário). |
| **[`integrations`](comandos/integrations.md)** | `integrations(modulo).name(...)` | Localiza e carrega um arquivo `<modulo>.py` como integração (`state.loading_integration = True`) e retorna um seletor com `.name(...)`. |
| **[`start`](comandos/start.md)** | `start(window_name, mode=None, **kwargs)` | Busca a janela declarada, aplica ajustes opcionais (`mode`, `height`, `width`) e inicia a aplicação com `ft.run(...)`. |
| **[`stop`](comandos/stop.md)** | `stop(window_name)` | Localiza a janela ativa e agenda o fechamento da janela no Flet via `page.run_task(page.window.close)`. |
| **[`open`](comandos/open.md)** | `open(window_name, mode=None, **kwargs)` | Empilha uma nova `ft.View` (rota `/<nome_em_minusculo>`) na página ativa com `AppBar`, `SafeArea` e suporte a `view_pop`. |
| **[`close`](comandos/close.md)** | `close(window_name=None, all=False)` | Remove uma janela específica pela rota, fecha todas as views secundárias (`all=True`) ou desempilha a view do topo. |

---

### Detalhes rápidos por grupo

- **Criação e identificação:** [`set`](comandos/set.md) declara janelas e controles; [`name`](comandos/name.md) resolve referências no estado global para [`mod`](comandos/mod.md) e [`get`](comandos/get.md) alterarem ou consultarem valores.
- **Ciclo de vida da janela principal:** [`start`](comandos/start.md) sobe a janela raiz e [`stop`](comandos/stop.md) dispara o fechamento dela.
- **Navegação em pilha:** [`open`](comandos/open.md) adiciona views por cima da atual e [`close`](comandos/close.md) retorna ao anterior, a uma tela específica ou direto à raiz (`all=True`).
- **Módulos externos:** [`integrations`](comandos/integrations.md) carrega arquivos `.py` do projeto sem renderização visual direta durante o carregamento.