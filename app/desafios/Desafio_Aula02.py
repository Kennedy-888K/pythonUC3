import os
palavra = "foca"
descoberta = ["_"] * len(palavra)

tentativas = 0

while "_" in descoberta:

    print("\nPalavra:", " ".join(descoberta))

    letra = input("Digite uma letra: ")
    tentativas += 1

    if letra in palavra:
        print(letra)

        for i in range(len(palavra)):
            if palavra[i] == letra:
                descoberta[i] = letra

    else:
        print("*")

print("\nVocê encontrou a palavra:", palavra)
print("Quantidade de tentativas:", tentativas)