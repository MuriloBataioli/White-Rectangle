# `integrations`

Localiza e carrega um módulo Python externo (`<module_name>.py`) como integração—ativando `state.loading_integration = True` durante o carregamento para evitar renderização visual indevida—e retorna um seletor com `.name(...)`.

## Assinatura e Atributos

```python
integrations(module_name)
```

- **`module_name`** (`str`): Nome do arquivo `.py` (sem a extensão `.py`) buscado recursivamente a partir do diretório atual.

### Retorno e método disponível

- Retorna um seletor que expõe **`.name(*args)`**, delegando para `_NameResolver(*args)`.

## Exemplos de Uso

### Carregando um módulo externo e acessando elementos via `.name(...)`

Suponha que exista um arquivo `acoes_cadastro.py` no projeto:

```python
# acoes_cadastro.py
def registrar_log():
    print("Integração de cadastro acionada.")
```

Você pode carregar o módulo e usar o seletor de nomes na sua aplicação:

```python
from White_Rectangle import set, integrations, start

def executar_integracao():
    seletor = integrations("acoes_cadastro")
    seletor.acoes_cadastro = getattr(seletor, "module_name")
    print("Módulo carregado:", seletor.module_name)
    seletor.name("Status").mod(content="Integração conectada")

with set.window(name="Home"):
    set.label(name="Status", content="Pronto")
    set.button(name="BtnIntegrar", content="Rodar integração", on_click=executar_integracao)

start("Home")
```