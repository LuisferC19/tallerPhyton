class ParesImpares:
    def ExtraerPares(self, lista):
        nuevaLista = []
        for elemento in lista:
            if elemento % 2 == 0:
                nuevaLista.append(elemento)
        return nuevaLista

    def ExtraerImpares(self, lista: list) -> list:
        nuevaLista = []
        for elemento in lista:
            if elemento % 2 == 1:
                nuevaLista.append(elemento)
        return nuevaLista
        
    def ExtraerParesCuadrado(self, lista):
            nuevaLista = []
            for elemento in lista:
                if elemento % 2 == 0:
                    nuevaLista.append(elemento*elemento)
            return nuevaLista

    def ExtraerImparesCubo(self, lista: list) -> list:
            nuevaLista = []
            for elemento in lista:
                if elemento % 2 == 1:
                    nuevaLista.append(elemento*elemento*elemento)
            return nuevaLista

if __name__ == "__main__":
    lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    obj = ParesImpares()
    print("Los numeros Pares son: ", obj.ExtraerPares(lista))
    print("Los nuemeros Impares son: ", obj.ExtraerImpares(lista))
    print(obj.ExtraerParesCuadrado(lista))
    print(obj.ExtraerImparesCubo(lista))
