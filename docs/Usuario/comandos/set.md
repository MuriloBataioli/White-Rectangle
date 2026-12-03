# `set`

Cria janelas e componentes visuais da interface, permitindo organização declarativa com blocos `with`, identificação por `name` e posicionamento via `locate`.

## Métodos e Atributos

### `set.window(...)`
Declara uma janela e permite usar um bloco `with` para agrupar seus elementos.

- **`name`** (`str`, padrão `"White Rectangle"`): Nome identificador da janela.
- **`height`** (`int`, padrão `600`): Altura inicial da janela.
- **`width`** (`int`, padrão `400`): Largura inicial da janela.

### `set.frame(...)`
Cria um contêiner/agrupador de elementos (também compatível com bloco `with`).

- **`name`** (`str`): Identificador do frame.
- **`locate`** (`str | None`, padrão `None`): Caminho de destino (ex.: `"teste"` ou `"teste/frame"`).
- **`**kwargs`**: Argumentos extras repassados para `_Frame`.

### `set.label(...)`
Cria um rótulo de texto na interface.

- **`name`** (`str`): Identificador do label.
- **`content`** (`str`): Texto exibido no rótulo.
- **`size`** (`int`, padrão `16`): Tamanho da fonte.
- **`locate`** (`str | None`, padrão `None`): Caminho de destino onde o elemento será inserido.
- **`**kwargs`**: Argumentos extras repassados para `_Text`.

### `set.button(...)`
Cria um botão interativo.

- **`name`** (`str`): Identificador do botão.
- **`content`** (`str`): Texto exibido no botão.
- **`on_click`** (`callable | None`, padrão `None`): Função executada ao clicar no botão.
- **`locate`** (`str | None`, padrão `None`): Caminho de destino do botão.
- **`**kwargs`**: Argumentos extras repassados para `_Button`.

## Exemplos de Uso

### Janela, botões, frame e adição dinâmica com `locate`

```python
from White_Rectangle import set, start

def adicionar_na_janela():
    set.label(name="achei", content="bem aqui", locate="teste")

def adicionar_no_frame():
    set.label(name="olha", content="diferente", locate="teste/frame")

with set.window(name="teste"):
    set.button(name="botao", content="conteudo", on_click=adicionar_na_janela)
    set.button(name="botao2", content="conteudo2", on_click=adicionar_no_frame)

    with set.frame(name="frame"):
        set.label(name="nada aqui", content="nada mesmo")

start("teste")
```

### Múltiplas janelas em um fluxo

```python
from White_Rectangle import set, start, open

def ir_para_etapa_1():
    open("Etapa1")

with set.window(name="Home"):
    set.label(name="TitHome", content="Painel Raiz - Início do Fluxo", size=20)
    set.button(name="Btn1", content="Abrir Etapa 1", on_click=ir_para_etapa_1)

with set.window(name="Etapa1"):
    set.label(name="TitEtapa1", content="Estamos na Etapa 1")

start("Home", height=800, width=800)
```