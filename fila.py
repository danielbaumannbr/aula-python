#Implementa fila
from collections import deque
fila=deque()
contador=0
opcao=""
while opcao!="0":
    print("-"*50)
    print("SISTEMA DE SENHA")
    print("1 - Gerar nova")
    print("2 - Atender próxima pessoa")
    print("3 - Mostrar fila")
    print("0 - Sair")
    opcao=input("Escolha uma opção!")
    if opcao == "1":
        contador+=1
        senha=f"SENHA--{contador:03d}"
        fila.append(senha)
        print("\n",senha, "adicionada à fila.")
   

