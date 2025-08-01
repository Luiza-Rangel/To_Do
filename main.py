from afazeres import insere_tarefa
from afazeres import listar
from afazeres import concluido
from afazeres import remover

while True:
    print("----------LISTA DE AFAZERES--------")
    print("1- Inserir tarefa -----------------")
    print("2- Listar Tarefas-------------------")
    print("3- Marcar como concluído-----------")
    print("4- Remover Tarefa------------------")
    print("0- SAIR-----------------------------")

    jogo = int(input("Jogo escolhido:"))
    #Verificando qual jogo foi escolhido 
    if jogo == 1: 
        insere_tarefa()
    elif jogo == 2:
        listar()
    elif jogo == 3:   
        concluido()
    elif jogo == 4:
        remover()
    elif jogo == 0:
        print("Espero que tenha gostado, até a proxima!!!")
        break