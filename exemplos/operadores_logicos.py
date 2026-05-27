"""
   op 1        logico         op2
operando1        >         operando2
operando1        >=        operando2       
operando1        <         operando2
operando1        <=        operando2
operando1        ==        operando2
operando1        !=       operando2
"""
valor1 = float(input("Digite um número: "))
valor2 = float(input("Digite um segundo número: "))

print("-------------------------------------------")

print(f"{valor1} > {valor2} = {valor1 > valor2}")
print(f"{valor1} >= {valor2} = {valor1 >= valor2}")
print(f"{valor1} < {valor2} = {valor1 < valor2}")
print(f"{valor1} <= {valor2} = {valor1 <= valor2}")
print(f"{valor1} == {valor2} = {valor1 == valor2}")
print(f"{valor1} != {valor2} = {valor1 != valor2}")