
tarefas_anotadas=[]
def insere_tarefa():
    tarefa = int(input("Quantas tarefas voce quer anotar?:"))
    tarefa02 = 1

    while tarefa02 <= tarefa:
            adicionar=input(f"Tarefa {tarefa02}:")
            tarefa02 = tarefa02 + 1
            tarefas_anotadas.append(adicionar)


def listar():
    print(tarefas_anotadas)


def concluido():
    while True:
        tarefa_concluida = input("Qual tarefa voce concluiu?")       
        if tarefa_concluida not in tarefas_anotadas:
            print("Não esta na lista")
        else:
            print("Concluido ✔️")
            tarefas_anotadas.remove(tarefa_concluida)
            break
    
def remover():
    while True:
        tarefa_remover = input("Qual tarefa voce deseja remover?")
        if tarefa_remover not in tarefas_anotadas:
            print("Não esta na lista")
        else:
            print("Removido ❌")
            tarefas_anotadas.remove(tarefa_remover) 
            break
def arquivo():
    with open("arquivo.txt", "w") as f:
        for tarefa in tarefas_anotadas:
            f.write(tarefa + "\n")

    with open("arquivo.txt") as f:
        print(f.read())                          