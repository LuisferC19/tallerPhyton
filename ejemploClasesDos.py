class Calculadora:
    def __init__(self):
        self.numero1 = int(input("Ingresa el primer número: "))
        self.numero2 = int(input("Ingresa el segundo número: "))
        print(f"Los números ingresados son: {self.numero1} y {self.numero2}")
        print("Los resultados de las operaciones a calcular son: ")

    def sumar(self):
        return self.numero1 + self.numero2

    def restar(self):
        return self.numero1 - self.numero2

    def multiplicar(self):
        return self.numero1 * self.numero2

    def dividir(self):
        if self.numero2 != 0:
            return self.numero1 / self.numero2
        else:
            return "Error: no se puede dividir entre cero."

# Creacion de objeto
calc = Calculadora()

print("EL resultado de la suma es: ", calc.sumar())
print("El resultado de la resta es: ", calc.restar())
print("El resultado de la multiplicación es: ", calc.multiplicar())
print("El resultado de la división es: ", calc.dividir())