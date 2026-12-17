import os
os.system("cls")

arquivo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "qualquercoisa.txt"), "r")
lista = arquivo.readlines()

#print (lista)

for n in lista:
    print (n)

arquivo.close