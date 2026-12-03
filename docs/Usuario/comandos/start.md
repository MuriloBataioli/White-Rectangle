# `start`

Localiza uma janela previamente declarada, aplica configurações opcionais (`mode`, `height`, `width`) e inicia a aplicação no Flet com `ft.run(...)`.

## Assinatura e Atributos

```python
start(window_name, mode=None, **kwargs)
```

- **`window_name`** (`str`): Nome da janela raiz que será iniciada.
- **`mode`** (`str | None`, padrão `None`): Modo atribuído à janela alvo (`target_window.mode`), caso informado.
- **`**kwargs`**: Aceita `height` (`int`) e `width` (`int`) para definir ou sobrescrever as dimensões da janela antes de iniciar.

## Exemplos de Uso

### Iniciando a janela com dimensões personalizadas

```python
from White_Rectangle import set, start

with set.window(name="Home"):
    set.label(name="TitHome", content="Painel Raiz - Início do Fluxo")

start("Home", height=800, width=800)
```

### Iniciando uma janela simples com os valores padrão

```python
from White_Rectangle import set, start

with set.window(name="teste"):
    set.label(name="nada aqui", content="nada mesmo")

start("teste")
```