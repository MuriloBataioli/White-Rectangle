<p align="center">
  <img src="assets/White_Rectangle.png" alt="Logo White Rectangle" width="300" />
  <h1 align="center"> White_Rectangle </h1>
</p>

# Introdução:

White_Rectangle é um projeto baseado no framework [Flet](https://github.com/flet-dev/flet) sendo uma abstração focada na forma como o desenvolvedor faz codigo 

---

# Instalação:

- Instale a ultima versão do [White_Rectangle](https://github.com/MuriloBataioli/White-Rectangle/releases)

- ```python
    # Passe o caminho correto do arquivo .whl
    pip install white_rectangle.whl
    ```
---

# Primeiros passos:

Importação e exemplo:

```python

from White_Rectangle import set, mod, get, name, integrations, start, stop, open, close

with set.window(name="Meu primeiro app"):

    set.label(name="texto", content="Olha só, funciona")

start("Meu primeiro app")
```

Conceitos:

- set: criação de qualquer coisa 

- mod: modificação de qualquer coisa

- get: pega qualquer informação de qualquer coisa

- name: identifica qual objeto criado

- integrations: conecta a qualquer arquivo criado para integrações

- start: inicia a aplicação e a passada janela vira a principal

- stop: para a aplicação

- open: abre uma janela empilhando em cima da janela principal

- close: fecha uma janela especifica ou todas com `all=True`

---

# Progresso do projeto

| Funcionalidade / Módulo | Status | Observações |
| :--- | :---: | :--- |
| **Empacotamento e instalação (`.whl`)** | ✅ Pronto | Instalável via `pip` com estrutura unificada em `White_Rectangle` |
| **Declaração de janelas e componentes (`set`)** | ✅ Pronto | Suporte a contexto `with set.window(...)` e elementos básicos (`label`, botões etc.) |
| **Navegação entre telas (`open` / `close`)** | ✅ Pronto | Empilhamento de telas (`ft.View`) e fechamento individual ou total (`all=True`) |
| **Ciclo de vida da aplicação (`start` / `stop`)** | ✅ Pronto | Inicialização da janela principal e encerramento da execução |
| **Integrações externas (`integrations`)** | 🚧 Em teste | Conexão com arquivos externos para lógica e eventos |
| **Modificação e leitura dinâmica (`mod` / `get`)** | 🚧 Em desenvolvimento | Alteração e consulta de propriedades em tempo de execução |
| **Catálogo completo de componentes Flet** | 🚧 Em desenvolvimento | Expansão de inputs, layouts, containers e controles avançados |
| **Redimensionamento dinâmico no `open()`** | 📋 Planejado | Aplicar `width` e `height` em tempo real ao trocar de tela |
| **Documentação detalhada (`docs/`)** | 🚧 Em desenvolvimento | Guias aprofundados por comando e exemplos completos |
| **Personalização dos Objetos** | 📋 Planejado | Personalização para cada objeto para deixar o projeto a sua cara
