a = int(input("Ingrese el valor de A: "))
b = int(input("Ingrese el valor de B: "))           
c = int(input("Ingrese el valor de C: "))
d = int(input("Ingrese el valor de D: "))

if (a>b and a>c and a>d):
    print("El mayor es A")
elif (b>a and b>c and b>d):
    print("El mayor es B")
elif (c>a and c>b and c>d):
    print("El mayor es C")
else:
    print("El mayor es D")