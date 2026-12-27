from rich import print
from rich.panel import Panel

class Caneta():
    def __init__(self, cor="azul"):
        match cor.lower().strip():
            case "azul":
                escolha = "[blue]"
            case "vermelho" | "vermelha":
                escolha = "[red]"
            case "branco":
                escolha = "[white]"
            case "verde":
                escolha = "[green]"
            case _:
                escolha = "[yellow]"
        self.cor = escolha
        self.tampada = True
    
    def escrever(self, msg):
        if self.tampada:
            print(f":prohibited: A {self.cor}caneta[/] esta tampada!")
        else:
            print(f"{self.cor} {msg}[/]")
    
    def quebrar_linha(self, qtd = 1):
        print("\n" * qtd, end='')
    
    def tampar(self):
        self.tampada = True
    
    def destampar(self):
        self.tampada = False
        
c1 = Caneta("azul")
c2 = Caneta("vermelho")
c3 = Caneta("verde")

c1.destampar()
c2.destampar()


c1.escrever("Olá Mundo!")
c2.quebrar_linha(2)
c2.escrever("Olá MUNDO Funciona")
c3.escrever("Deu certo")
c3.quebrar_linha(2)


