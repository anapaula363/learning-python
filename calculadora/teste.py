def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:

     return a / b 
    
    else:
       return "Erro: divisao por zero"
    
# Exemplo de uso 
x = float(input("Digite o primeiro numero: "))
y = float(input("Digite o segundo numero: "))

print("Soma:",somar(x, y))
print("Subtracao:", subtrair(x, y))
print("Multiplicacao:", multiplicar(x, y))
print("Divisao:", dividir(x, y))

        










