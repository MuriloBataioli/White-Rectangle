# `close`

Fecha telas empilhadas na página ativa: pode fechar uma janela específica pelo nome, limpar todas as telas secundárias retornando à raiz (`all=True`) ou remover apenas a view no topo da pilha.

## Assinatura e Atributos

```python
close(window_name=None, all=False)
```

- **`window_name`** (`str | None`, padrão `None`): Quando informado (e `all=False`), procura na pilha uma view com rota `/<window_name.lower()>` e a remove.
- **`all`** (`bool`, padrão `False`): Quando `True`, mantém apenas a primeira view (`current_page.views[0]`, a raiz) e descarta todas as views secundárias de uma vez.

## Exemplos de Uso

### Fechando uma janela específica (`close("Formulario")`)

```python
from White_Rectangle import set, open, close, start

def abrir_formulario():
    open("Formulario")

def salvar_e_sair():
    print("[Engine] Dados salvos com sucesso! Fechando janela atual...")
    close("Formulario")

with set.window(name="Home"):
    set.label(name="TituloHome", content="Painel Principal - White Rectangle")
    set.button(name="BtnAbrir", content="Abrir Formulário de Cadastro", on_click=abrir_formulario)

with set.window(name="Formulario"):
    set.label(name="TituloForm", content="Cadastro de Registro")
    set.button(name="BtnSalvar", content="Salvar e Sair Automaticamente", on_click=salvar_e_sair)

start("Home", height=800, width=800)
```

### Retornando direto para a janela raiz em cascata (`close(all=True)`)

```python
from White_Rectangle import set, open, close, start

def abrir_etapa_1():
    open("Etapa1")

def abrir_etapa_2():
    open("Etapa2")

def salvar_e_voltar_tudo():
    print("[Engine] Salvando fluxo completo em cascata...")
    close(all=True)

with set.window(name="Home"):
    set.label(name="TitHome", content="Painel Raiz - Início do Fluxo")
    set.button(name="Btn1", content="Abrir Etapa 1", on_click=abrir_etapa_1)

with set.window(name="Etapa1"):
    set.label(name="TitEtapa1", content="Estamos na Etapa 1")
    set.button(name="Btn2", content="Avançar para Etapa 2", on_click=abrir_etapa_2)

with set.window(name="Etapa2"):
    set.label(name="TitEtapa2", content="Etapa Final - Conclusão")
    set.button(
        name="BtnSalvarTudo",
        content="Salvar Tudo e Retornar ao Início",
        on_click=salvar_e_voltar_tudo,
    )

start("Home", height=800, width=800)
```