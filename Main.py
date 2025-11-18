fila = []
chamados = []
finalizar = False

def adicionar():
   paciente = input("Digite o nome do paciente: ")
   fila.append(paciente)

def chamar():
   print(fila[0])
   chamados.append(fila[0])
   fila.pop(0)

def listar():
    for paciente in fila:
        print(paciente)

def listar_chamados():
    for paciente in chamados:
        print (paciente)

def menu():
    print("Digite uma das opções a seguir: ")
    print("1 - Adicionar paciente na fila")
    print("2 - Chamar próximo paciente na fila")
    print("3 - Listar pacientes na fila")
    print("4 - Listar pacientes na chamados")
    print("5 - Sair")

while (finalizar == False):
    try:    
        menu()
        opcao = int(input())
        match opcao:
            case 1:
                adicionar()
            case 2:
                chamar()
            case 3:
                listar()
            case 4:
                listar_chamados()
            case 5:
                finalizar = True
                print("Saindo...")
            case _:
                print("Digite uma opção válida!")
    except:
        print("Você não digitou uma opção válida!")                
 