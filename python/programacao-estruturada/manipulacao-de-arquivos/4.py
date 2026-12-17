import os 
os.system("cls")

#arquivo = open ("teste2.txt", "w")
#arquivo.write("os coiso dos cara la ")
#arquivo.close

if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teste2.txt")):
    os.remove(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teste2.txt"))
else:
     print("O arquivo não existe")