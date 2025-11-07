from models.ContaBancaria import ContaBancaria

contas = [] # lista para armazenar as contas bancárias


# \ para quebrar as linhas
menu =  "Digite:\n" + \
        "1 - para CADASTRAR uma nova conta.\n" + \
        "2 - para depositar.\n" + \
        "3 - para sacar.\n" + \
        "4 - para transferir.\n" + \
        "5 - para atualizar conta.\n" + \
        "6 - para deletar conta.\n" + \
        "7 - para listar contas e infos.\n" + \
        "8 - para SAIR.\n" + \
        "Comando selecionado: "

def encontrar_conta(titular):
    for conta in contas:
        # Acessa o atributo privado __titular da classe ContaBancaria
        if conta._ContaBancaria__titular.upper() == titular.upper():
            return conta
    return None

def cadastrar():
    titular = str(input("Digite o nome do titular: ").upper())
    saldo = float(input("Digite o saldo inicial: "))
    limite = float(input("Digite o limite da conta: "))
    nova_conta = ContaBancaria(titular, saldo, limite)
    contas.append(nova_conta)
    print(f"Conta de {titular} cadastrada com sucesso! saldo de R$ {saldo} e limite de R$ {limite}")
   

def realizar_saque(): 
    titular = str(input("Digite o nome do titular: ").upper())
    conta = encontrar_conta(titular)
    
    if conta:
        valor = float(input("Digite o valor a ser sacado: "))
        if conta.sacar(valor):
            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
            conta.exibir_saldo()
            conta.exibir_historico()
        else:
            print("Saque não realizado. Verifique o valor e o saldo/limite.")
    else:
        print("Conta não encontrada!")
     # valor, titular


def realizar_deposito():  
    titular = str(input("Digite o nome do titular para o depósito: ").upper())
    conta = encontrar_conta(titular)
    
    if conta:
        valor = float(input("Digite o valor a ser depositado: "))
        if valor > 0:
            if conta.depositar(valor):
                print(f"Depósito de R$ {valor:.2f} realizado com sucesso na conta de {titular}!")
                conta.exibir_saldo()
                conta.exibir_historico()
            else:
                print("Valor inválido para depósito. O valor deve ser maior que zero.")
        else:
            print("Valor inválido para depósito. O valor deve ser maior que zero.")
    else:
        print("Conta não encontrada!")  # valor, titular

def realizar_transferencia():
    titular_origem = input("Digite o nome do titular da conta de origem: ").upper()
    conta_origem = encontrar_conta(titular_origem)
    
    if not conta_origem:
        print("Conta de origem não encontrada!")
        return

    titular_destino = input("Digite o nome do titular da conta de destino: ").upper()
    conta_destino = encontrar_conta(titular_destino)

    if not conta_destino:
        print("Conta de destino não encontrada!")
        return
    
    if titular_origem == titular_destino:
        print("Não é possível transferir para a mesma conta!")
        return
    
    valor = float(input("Digite o valor a ser transferido: "))
    
    if conta_origem.transferir(valor, conta_destino):
        print(f"Transferência de R$ {valor:.2f} realizada com sucesso para a conta de {titular_destino}!")
        print("\n--- Saldo da conta de origem ---")
        conta_origem.exibir_saldo()
        print("\n--- Saldo da conta de destino ---")
        conta_destino.exibir_saldo()
    else:
        print("Transferência não realizada. Verifique o saldo ou limite da conta de origem.")

def atualizar_conta():
    titular = input("Digite o nome do titular da conta a ser atualizada: ").upper()
    conta = encontrar_conta(titular)

    if not conta:
        print("Conta não encontrada!")
        return

    print(f"Conta de {titular} encontrada. Saldo atual: R$ {conta._ContaBancaria__saldo:.2f}, Limite atual: R$ {conta._ContaBancaria__limite:.2f}")

    # Pede o novo saldo
    novo_saldo_str = input("Digite o novo saldo (deixe em branco para não alterar): ")
    if novo_saldo_str: # Se o usuário digitou algo
        novo_saldo = float(novo_saldo_str)
        conta._ContaBancaria__saldo = novo_saldo

    # Pede o novo limite
    novo_limite_str = input("Digite o novo limite (deixe em branco para não alterar): ")
    if novo_limite_str: # Se o usuário digitou algo
        novo_limite = float(novo_limite_str)
        conta._ContaBancaria__limite = novo_limite

    print(f"Conta de {titular} atualizada com sucesso!")
    conta.exibir_saldo()
    print(f"Limite atualizado: R$ {conta._ContaBancaria__limite:.2f}")
   

def apagar_conta():
    titular = input("Digite o nome do titular da conta a ser apagada: ").upper()
    conta = encontrar_conta(titular)
    
    if conta:
        confirmacao = input(f"Tem certeza que deseja apagar a conta de {titular}? (S/N): ").upper()
        if confirmacao == 'S':
            contas.remove(conta)
            print(f"Conta de {titular} apagada com sucesso!")
        else:
            print("Operação cancelada.")
    else:
        print("Conta não encontrada!")
    pass # titular

def listar_contas():
    if not contas:
        print("Não há contas cadastradas.")
        return

    print("=" * 30)
    print("      LISTA DE CONTAS")
    print("=" * 30)
    
    for conta in contas:
        titular = conta._ContaBancaria__titular
        saldo = conta._ContaBancaria__saldo
        limite = conta._ContaBancaria__limite
        
        print(f"Titular: {titular}")
        print(f"Saldo: R$ {saldo:.2f}")
        print(f"Limite: R$ {limite:.2f}")
        print("-" * 20) # Acessa os atributos privados para exibir as informações

print('#'*72)
print('-'*5 + 'Programa de cadastro de contas bancárias iniciado com sucesso!' + '-'*5)
print('#'*72)

while True:
    operacao = input(menu).upper()
    if operacao == '1':
        cadastrar()
    elif operacao == '2':
        realizar_deposito()
    elif operacao == '3':
        realizar_saque()
    
    elif operacao == '4':
        realizar_transferencia()
   
    elif operacao == '5':
        atualizar_conta()
    
    elif operacao == '6':
        apagar_conta()
    
    elif operacao == '7':
        listar_contas()
    
    elif operacao == '8':
        print("Programa encerrado!!")
        break
    else:
        print("Comando inválido!!!")