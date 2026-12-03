# `get`

Resolve um alvo pelo nome e retorna o valor de uma propriedade específica. Caso a propriedade não exista no alvo, lança `AttributeError`.

## Assinatura e Atributos

```python
get(target_name, prop)
```

- **`target_name`**: Nome da janela ou componente registrado.
- **`prop`** (`str`): Nome da propriedade a ser consultada no objeto alvo.

## Exemplos de Uso

### Consultando uma propriedade antes de fechar ou processar um fluxo

```python
from White_Rectangle import set, get, open, close, start

def abrir_formulario():
    open("Formulario")

def salvar_e_sair():
    titulo_atual = get("TituloForm", "content")
    print(f"[Engine] Salvando dados de: {titulo_atual}")
    close("Formulario")

with set.window(name="Home"):
    set.label(name="TituloHome", content="Painel Principal - White Rectangle")
    set.button(name="BtnAbrir", content="Abrir Formulário de Cadastro", on_click=abrir_formulario)

with set.window(name="Formulario"):
    set.label(name="TituloForm", content="Cadastro de Registro")
    set.button(name="BtnSalvar", content="Salvar e Sair Automaticamente", on_click=salvar_e_sair)

start("Home", height=800, width=800)
```