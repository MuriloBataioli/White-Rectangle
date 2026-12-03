# `name`

Localiza janelas ou elementos registrados no estado da aplicação (`state.windows`) e permite encadear modificações (`.mod(...)`) ou leituras (`.get(...)`).

## Assinatura e Atributos

```python
name(*args)
```

- **`*args`** (`str`):
  - **1 argumento** (`name("alvo")`): Busca uma janela com esse nome ou um elemento com esse nome dentro das janelas registradas.
  - **2 argumentos** (`name("janela", "elemento")`): Busca explicitamente o `elemento` dentro da `janela` informada.

### Métodos encadeados disponíveis

- **`.mod(**properties)`**: Resolve o alvo e atualiza suas propriedades (mapeando `content` para `value` quando o componente usa `value` em vez de `content`), chamando `.update()` se disponível.
- **`.get(prop)`**: Resolve o alvo e retorna a propriedade solicitada (também traduzindo `content` para `value` quando aplicável), lançando `AttributeError` se não existir.

## Exemplos de Uso

### Buscando por nome único e encadeando `.mod()` e `.get()`

```python
from White_Rectangle import set, name, start

def atualizar_e_ler():
    name("Mensagem").mod(content="Texto atualizado via name()")
    valor = name("Mensagem").get("content")
    print("Valor atual:", valor)

with set.window(name="Principal"):
    set.label(name="Mensagem", content="Texto inicial")
    set.button(name="BtnAtualizar", content="Atualizar", on_click=atualizar_e_ler)

start("Principal")
```

### Especificando janela e elemento explicitamente

```python
from White_Rectangle import set, name, start

def alterar_label_da_janela():
    name("Principal", "Mensagem").mod(content="Alterado na janela Principal")

with set.window(name="Principal"):
    set.label(name="Mensagem", content="Antes")
    set.button(name="Btn", content="Executar", on_click=alterar_label_da_janela)

start("Principal")
```