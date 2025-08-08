from afazeres import insere_tarefa
from afazeres import listar
from afazeres import concluido
from afazeres import remover
from afazeres import arquivo

while True:
    print("----------LISTA DE AFAZERES---------")
    print("1- Abra o Bloco de Notas (aperte 5)-")
    print("1- Inserir tarefa ------------------")
    print("2- Listar Tarefas-------------------")
    print("3- Marcar como concluído------------")
    print("4- Remover Tarefa-------------------")
    print("5- Abra o bloco de notas------------")
    print("0- SAIR-----------------------------")

    jogo = int(input("Escolha:"))
    #Verificando qual jogo foi escolhido 
    if jogo == 1: 
        insere_tarefa()
    elif jogo == 2:
        listar()
        arquivo()
    elif jogo == 3:   
        concluido()
        arquivo()
    elif jogo == 4:
        remover()
        arquivo()
    elif jogo == 5:
        arquivo()
    elif jogo == 0:
        arquivo()
        print("Espero que tenha gostado, até a proxima!!!")
        break

    