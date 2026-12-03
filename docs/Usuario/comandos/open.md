# `open`

Localiza uma janela já declarada, aplica ajustes opcionais (`mode`, `height`, `width`) e empilha uma nova `ft.View` (com rota `/<nome_em_minusculo>`, `AppBar` e `SafeArea`) sobre a página ativa, configurando também o tratamento nativo de `on_view_pop`.

## Assinatura e Atributos

```python
open(window_name, mode=None, **kwargs)
```

- **`window_name`** (`str`): Nome da janela declarada que será aberta como nova view na pilha.
- **`mode`** (`str | None`, padrão `None`): Modo atribuído à janela alvo (`target_window.mode`), caso informado.
- **`**kwargs`**: Aceita `height` (`int`) e `width` (`int`) para atualizar as dimensões da janela alvo antes da abertura.

## Exemplos de Uso

### Abrindo uma janela secundária a partir da janela principal

```python
from White_Rectangle import set, open, start

def abrir_formulario():
    open("Formulario")

with set.window(name="Home"):
    set.label(name="TituloHome", content="Painel Principal - White Rectangle")
    set.button(name="BtnAbrir", content="Abrir Formulário de Cadastro", on_click=abrir_formulario)

with set.window(name="Formulario"):
    set.label(name="TituloForm", content="Cadastro de Registro")

start("Home", height=800, width=800)
```

### Navegação encadeada por etapas

```python
from White_Rectangle import set, open, start

def abrir_etapa_1():
    open("Etapa1")

def abrir_etapa_2():
    open("Etapa2")

with set.window(name="Home"):
    set.button(name="Btn1", content="Abrir Etapa 1", on_click=abrir_etapa_1)

with set.window(name="Etapa1"):
    set.button(name="Btn2", content="Avançar para Etapa 2", on_click=abrir_etapa_2)

with set.window(name="Etapa2"):
    set.label(name="TitEtapa2", content="Etapa Final - Conclusão")

start("Home", height=800, width=800)
```