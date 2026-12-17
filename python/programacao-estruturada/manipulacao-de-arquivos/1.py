import os
os.system('cls')

arquivo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "qualquercoisa.txt"), "r")
#print(arquivo.readable()) # para verificar se o arquivo pode ser lido
#print(arquivo.read())

print (arquivo.readline())
print (arquivo.readline())
print (arquivo.readline())
print (arquivo.readline())
print (arquivo.readline())
print (arquivo.readline())
print (arquivo.readline())
print (arquivo.readline())

arquivo.close()