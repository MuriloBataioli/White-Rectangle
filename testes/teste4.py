from White_Rectangle import set, mod, get, name, stop, start, open, close, integrations

def teste():
    set.label(name="achei", content="bem aqui", locate="teste")
    print("Executou")

def teste2():
    set.label(name="olha", content="diferente", locate="teste/frame")
    print("Executou")

with set.window(name="teste"):

    set.button(name="botao", content="conteudo", on_click=teste)
    set.button(name="botao2", content="conteudo2", on_click=teste2)
    with set.frame(name="frame"):
        set.label(name="nada aqui", content="nada mesmo")

start("teste")