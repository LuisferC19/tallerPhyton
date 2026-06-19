def MiRango(n:int):
    for i in range(n):
        if(i<5):
            yield i
        else: 
            return i

if __name__ == "__main__":
    res: int 
    MiListaR=[]
    for i in MiRango(10):
        MiListaR.append(i**2)
        
# Se mueven las partes de las lineas de codigos que normalmanete tiene un orden de ejecuion y cambia en Python Ejem:
# en un "IF" seria: "Mayor de Edad" if n>=18 else "Menor de edad"
#Lo mismo es con un un "FOR", # i**2 for i in range(10)
    Cuadrados = [i**2 for i in range(10)] #Esto   es un ejemplo de Comprehensions

    print(MiListaR)
    print(Cuadrados)
