class persona:
    def __init__(self):#esto es un constructor, se ejecuta al crear un objeto de la clase
            
        self.nombre = "juan"
        self.apellidos = "flores lopez"
        self.edad = 20
        self.sexo = "masculino"
        self.estadoCivil = "soltero"
        self.domicilio = "calle 123"

    #Def es para definir un metodo o funcion dentro de una clase
    def saludar(self):
        print("Hola me llamo", self.nombre, self.apellidos)

if __name__ == "__main__":#esto es el main principal
    obj=persona()
    print("El nombre de la persona es:", obj.nombre)
    print("Los apellidos de la persona son:", obj.apellidos)
    print("La edad de la persona es:", obj.edad)
    print("El sexo de la persona es:", obj.sexo)
    print("El estado civil de la persona es:", obj.estadoCivil)
    print("El domicilio de la persona es:", obj.domicilio)
    obj.saludar()
