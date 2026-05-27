name = "Bruno" #String
idade = 39 #Int
altura = 1.73 #Float
aluno = False #Bool True/False

print("Nome: ", name)
print(idade)
print(f"Altura: {altura}")#atual
print("Aluno:\n%s"%(aluno))#antigo

print("-----------------------------------------")
print(type(name))
print(type(idade))
print(type(altura))
print(type(aluno))

print("-----------------------------------------")

print(f"Nome:{name}\t Idade: {idade} \n altura: {altura}\t Aluno: {aluno}")