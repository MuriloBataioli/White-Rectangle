from White_Rectangle.Comands.Set import set
from White_Rectangle.Comands.Mod import mod
from White_Rectangle.Comands.Name import name
from White_Rectangle.Comands.Get import get
from White_Rectangle.Comands.Integrations import integrations
from White_Rectangle.Comands.Open import open
from White_Rectangle.Comands.Close import close
from White_Rectangle.Comands.Start import start
from White_Rectangle.Comands.Stop import stop

def fechar():
    stop("homem")

def abrir():
    open("Mapa")

def teste():

    name("homem", "Amém").mod(content="alo")

def teste2():
    conteudo = name("homem", "Amém").get("content")
    print(conteudo)

with set.window(name="homem"):
    set.label(name="Meu Pau", content="HELLO WORLD")
    set.button(name="Amém", content="teste", on_click=teste, on_long_press=teste2)
    set.button(name="tchau", content="fechar", on_click=abrir, on_long_press=fechar)

    texto = integrations("teste_Integrations").name("Mapa", "mapeamento").get("content")

    set.label(name="olha la", content=texto)

start("homem", height=1000, width=1000)
