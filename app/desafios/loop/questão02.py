total = 0

while True:
    num = float(input("Digite um valor (0 para parar): "))
    
    if num == 0:
        break
    
    total += num

print("Soma total:", total)
