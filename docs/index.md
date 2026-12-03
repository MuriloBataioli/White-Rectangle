# White_Rectangle docs

## Introdução

Bem vindo dev, White_Rectangle é um projeto baseado no framework [Flet](https://github.com/flet-dev/flet) sendo uma abstração focada na forma como o desenvolvedor faz codigo 


<div class="grid cards" markdown>

-   :material-rocket-launch:{ .lg .middle } **Guia do Usuário**

    ---

    Instale, configure e comece a usar o White_Rectangle nos seus projetos em poucos minutos.

    [:octicons-arrow-right-24: Começar a usar](Usuario/Inicio.md)

-   :material-code-braces:{ .lg .middle } **Para Desenvolvedores**

    ---

    Entenda a arquitetura interna, configure o ambiente local e contribua com o projeto.

    [:octicons-arrow-right-24: Ver docs de dev](Devs/Inicio.md)

</div>

## Principais Recursos e Benefícios

* **Definição declarativa com `with set.window(...)`:** Organize janelas, rótulos e botões de forma limpa e legível usando blocos `with`, reduzindo código repetitivo na montagem da interface.
* **Navegação simples entre janelas (`open` e `close`):** Abra telas secundárias e feche fluxos de forma controlada a partir de eventos, como salvar um cadastro e voltar para a janela principal.
* **Encerramento em cascata (`close(all=True)`):** Feche várias etapas abertas de uma só vez e retorne direto para a tela inicial, ideal para fluxos em sequência.
* **Manipulação direta por nome (`name(...).mod(...)` e `name(...).get(...)`):** Localize componentes dentro de uma janela específica para atualizar propriedades ou ler valores sem depender de referências soltas.
* **Múltiplos eventos por elemento:** Associe comportamentos distintos a diferentes interações do usuário, como `on_click` e `on_long_press`.
* **Composição entre janelas e integrações (`integrations(...)`):** Consulte e conecte dados de integrações e outras janelas por meio de chamadas encadeadas.
* **Controle claro do ciclo de vida (`start` e `stop`):** Inicie a aplicação na janela raiz definindo dimensões como `width` e `height` e encerre a execução com comandos diretos.