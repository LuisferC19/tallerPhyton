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
   

    
    verifPar =lambda n: n%5 ==0 #El uso de pablabras reseverdad y del metodo de Lambda es que este no permite acortar linaeas de codigos 
    positivo =lambda n: n>0
    negativo =lambda n: n<0
    mayorDos =lambda a,b: a>b


    print(f"El numero es positivo? {positivo(120)}")
    print(f"EL valor de a es mayor que b? {mayorDos(15,26)}")

    MinuevaLista=list(filter( lambda n: n%2==0,lista))# esto es programacion funcional usando la palabras reservadas Lambda y la funcion filter para hacer mas corta las linaeas de codigos
    print(MinuevaLista)#con filter, filtra solo los datos que nosotros queramos y definamos en la lambda

    ListaAlCuadrado=list(map(lambda n: n**2,MinuevaLista))#Con Map lo que hace es que deja hacer operaciones para todos los valores que tan dentro de la lista
    print(f"La nueva lista de los numeros al cuadrado son: {ListaAlCuadrado}")#Con Map nos permite hacer operaciones con valores que ya estan en la lista

    #Para poder unir los dos ultimos conceptos seria:
    ListaCorta=list(map(lambda n: n**2,list(filter(lambda n: n%2==0,lista))))
    print(ListaCorta)


    print("Lista de edades es: ")
    edades = [4,10,25,70,12,85,31]
    ListaEdadesN = list(map(lambda edad: "Eres mayor de edad" if (edad>=18) else "Eres un menor de edad",edades))

    ListaEdadesM=list(map(lambda n: n/2,list(filter(lambda n: n%2==0,edades))))
    ListaEdadesMitad=list(map(lambda Edad: "el numero es par y su mitad es" if (Edad/2) else "El numero no es par",list(filter(lambda Edad: Edad%2==0,edades))))

    print(ListaEdadesMitad)

    print("La Lista de edades pares y solo su mitda son: " )
    print(ListaEdadesM)

    print(edades)
    print(ListaEdadesN)


