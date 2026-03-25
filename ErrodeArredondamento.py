import sympy as sp

x_simbolo = sp.Symbol('x')
funcao = input("Digite a função: ")

expressao = sp.sympify(funcao)

intervaloA = (input("Digite o intervalo A: "))

interA = sp.sympify(intervaloA)

intervaloB = (input("Digite o intervalo B: "))

interB2 = sp.sympify(intervaloB)

trapezio = int(input("Digite o numero de trapezio: "))

decimal = int(input("Digite quantas casas decimais: "))

passo = (interB2 - interA) / trapezio

Fi = sp.lambdify(x_simbolo, expressao, "math")

print("\nValor do Passo: ", passo)
x_vals = []
f_vals = []

print("\nTabela de valores:")
print("x\t f(x)")

for i in range(trapezio + 1):
    Xi = interA + i * passo
    F = Fi(Xi) 

    Xi = round(Xi, decimal)
    F = round(F, decimal)

    x_vals.append(Xi)
    f_vals.append(F)

    print(f"{Xi}\t {F}")

print("\nCálculo da Área:")

parte_extremidades = f"({f_vals[0]} + {f_vals[trapezio]}) / 2"

parte_meio = ""
for i in range(1, trapezio):
    parte_meio += f" + {f_vals[i]}"

print(f"A = {passo} * [{parte_extremidades}{parte_meio}]")

soma = (f_vals[0] + f_vals[trapezio])/2

for i in range(1,trapezio):
    soma += f_vals[i]

resultado = passo * soma

Ea = trapezio * (5*10**-(decimal+1)) * passo

print("\nSoma das areas do trapézio: ", resultado)
print("\nErro de arredondamento <= ", Ea)
