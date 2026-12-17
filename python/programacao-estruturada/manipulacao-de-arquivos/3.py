import os
os.system("cls")

arquivo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teste.txt"), "w")

arquivo.write("\ni ")
arquivo.write("\nj ")
arquivo.write("\nk ")
arquivo.write("\nl ")

arquivo.close()