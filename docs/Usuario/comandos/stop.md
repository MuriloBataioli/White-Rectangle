# `stop`

Localiza a janela informada e, se ela estiver ativa com uma página Flet associada (`_page`), agenda o fechamento da janela via `page.run_task(page.window.close)`.

## Assinatura e Atributos

```python
stop(window_name)
```

- **`window_name`** (`str`): Nome da janela a ser encerrada.

## Exemplos de Uso

### Encerrando a aplicação a partir de um botão

```python
from White_Rectangle import set, start, stop

def encerrar_app():
    stop("Home")

with set.window(name="Home"):
    set.label(name="Titulo", content="Aplicação em execução")
    set.button(name="BtnSair", content="Encerrar aplicação", on_click=encerrar_app)

start("Home", height=600, width=800)
```