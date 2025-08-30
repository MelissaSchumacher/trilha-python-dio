import textwrap


def menu():
    menu = """\n

    [d] Depositar
    [s] Sacar
    [e] Extrato
    [nc] Nova conta
    [nu] Novo usuário
    [q] Sair

    => """
    return input(textwrap.dedent(menu))



def depositar(saldo, valor, extrato, /): # O / no final indica que a função só pode receber argumentos posicionais
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: \tR$ {valor:.2f}\n"
        print("\n Depósito realizado com sucesso!")
    else:
        print("\n Operação falhou! O valor informado é inválido")

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques): # O * indica que tudo que vier a seguir precisa ser nomeado
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques > limite_saques

    if excedeu_saldo:
        print("\n Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("\n Operação falhou! O valor do saque excede o limite diário.")

    elif excedeu_saques:
        print("\n Operação falhou! Número máximo de saques por dia excedido")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque:\t\tR$ {valor:.2f}\n"
        numero_saques += 1
        print("\n Saque realizado com sucesso!")

    def exibir_extrato(saldo, /, *, extrato):
        print("\n ===== Extrato ======")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo:\t\tR$ {saldo:.2f}")

    def criar_usuario(usuarios):
        cpf = input("Informe o CPF (Somente números): ")
        usuario = filtrar_usuario(cpf, usuarios)

        if usuario:
            print("\n Usuário já cadastrado com esse cpf!")
            return
        
        nome = input("Informe o nome completo: ")
        data_nascimento = input("Informe a sua data de nascimento (dd-mm-aaaa): ")
        endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")
        usuarios.append({"nome" : nome, "data_nascimento" : data_nascimento, "cpf" : cpf, "endereco" : endereco})

        print ("Usuário criado com sucesso!")

    def criar_conta(agencia, numero_conta, usuarios):
        cpf = input("Informe o CPF do usuário: ")
        usuario = filtrar_usuario(cpf, usuários)

        if usuario:
            print("\n conta criada com sucesso!")
            return {"agencia" : agencia, "numero_conta" : {numero_conta}, "usuario" : usuario}
        print("\n usuario não encontrado, fluxo de criação de conta encerrado!")

    def listar_contas(contas):
        for conta in contas:
            linha = f""" \
            Agência: \t{conta{"agência"}}
            C/C: \t\t{conta ["numero_conta"]}
            Titular: \t{conta['usuario'] ["nome"]}
            """
            print("=" * 100)
            print(textwrap.dedent(linha))

        
                         

    def filtrar_usuario(cpf, usuarios):
        usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
        return usuarios_filtrados[0] if usuarios_filtrados else None
    
    def main():
        LIMITE_SAQUES = 3
        AGENCIA = "001"

        saldo = 0
        limite = 0
        extrato = ""
        numero_saques = 0
        usuarios = []
        contas = []


while True:
    opcao = menu()

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))

        saldo, extrato = depositar(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: " ))

        saldo, extrato = sacar(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=limite,
            numero_saques=numero_saques,
            limite_saques=LIMITE_SAQUES,
        )
    elif opcao == "e":
        exbir_extrato(saldo, extrato=extrato)

    elif opcao == "e":
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "nu":
        criar_usuario(usuarios)

    elif opcao == "nc":
        numero_conta = len(contas) + 1
        conta = criar_conta(AGENCIA, numero_conta, usuarios)
