# `mod`

Localiza uma janela ou componente pelo nome e atualiza suas propriedades dinamicamente em tempo de execução.

## Assinatura e Atributos

```python
mod(target_name, **properties)
```

- **`target_name`**: Nome da janela ou elemento registrado que será modificado.
- **`**properties`**: Pares de `propriedade=valor` aplicados diretamente ao alvo via `setattr`. Se o objeto possuir o método `.update()`, ele é chamado automaticamente após alterar os atributos.

## Exemplos de Uso

### Alterando o texto de um label em resposta a um evento

```python
from White_Rectangle import set, mod, start

def confirmar_acao():
    mod("StatusLabel", content="Ação concluída com sucesso!")

with set.window(name="Home"):
    set.label(name="StatusLabel", content="Aguardando ação...")
    set.button(name="BtnConfirmar", content="Confirmar", on_click=confirmar_acao)

start("Home")
```

### Atualizando múltiplas propriedades de uma vez

```python
from White_Rectangle import set, mod, start

def destacar_aviso():
    mod("Aviso", content="Atenção: verifique os dados", size=18)

with set.window(name="Home"):
    set.label(name="Aviso", content="Tudo certo", size=14)
    set.button(name="BtnDestaque", content="Destacar", on_click=destacar_aviso)

start("Home")
```