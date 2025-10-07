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
    elif opcao=="2":
        if len(fila)>0:
          atendendo=fila.popleft()
          print("Chamando ",atendendo)
        else:
          print("Nenhuma pessoa na fila")  
    elif opcao=="3":      
        if len(fila)>0:
          print("Fila Atual:")
          for i,senha in enumerate(fila,start=1):
            print(i,"-",senha)
        else:
          print("Nenhuma pessoa na fila") 
    elif opcao=="0":
      print("Encerrando o programa") 
      break
    else:
      print("Opção inválida.")  
   

