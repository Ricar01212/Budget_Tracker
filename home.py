class budget:
    def __init__(self, gasto, lista_de_gastos = {}):
        self.gasto = gasto
        self.lista_de_gastos = lista_de_gastos


    def addGastos(self, gasto):
        self.gasto += gasto

    def addLista_de_gastos(self, gastos):
        self.lista_de_gastos.append(gastos)



