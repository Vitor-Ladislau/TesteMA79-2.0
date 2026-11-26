#Aqui desenvolverei meu código de teste para revisão  

# Sistema de Cadastro de Motores (Monolítico - Apenas para Testes)

def exibir_menu():
    print("\n" + "=" * 40)
    print("      SISTEMA DE CADASTRO DE MOTORES")
    print("=" * 40)
    print("1. Cadastrar novo motor")
    print("2. Listar todos os motores")
    print("3. Buscar motor por ID")
    print("4. Atualizar dados do motor")
    print("5. Excluir motor")
    print("6. Sair")
    print("=" * 40)

def cadastrar_motor(motores):
    print("\n--- Cadastro de Novo Motor ---")
    try:
        motor_id = int(input("ID do Motor (número inteiro): "))
        
        # Verificar se o ID já existe
        if any(m["id"] == motor_id for m in motores):
            print("Erro: Já existe um motor cadastrado com este ID!")
            return
            
        nome = input("Nome/Modelo do motor: ").strip()
        potencia_cv = float(input("Potência (em CV): "))
        tipo = input("Tipo (Elétrico, Combustão, Híbrido, etc.): ").strip()
        status = input("Status (Ativo / Em Manutenção / Inativo): ").strip()

        novo_motor = {
            "id": motor_id,
            "nome": nome,
            "potencia_cv": potencia_cv,
            "tipo": tipo,
            "status": status
        }
        
        motores.append(novo_motor)
        print("Motor cadastrado com sucesso!")
    except ValueError:
        print("Erro: Por favor, insira valores válidos para ID e Potência.")

def listar_motores(motores):
    print("\n--- Lista de Motores Cadastrados ---")
    if not motores:
        print("Nenhum motor cadastrado no momento.")
        return

    for m in motores:
        print(f"ID: {m['id']} | Nome: {m['nome']} | Potência: {m['potencia_cv']} CV | Tipo: {m['tipo']} | Status: {m['status']}")

def buscar_motor(motores):
    print("\n--- Buscar Motor ---")
    try:
        motor_id = int(input("Digite o ID do motor que deseja buscar: "))
        for m in motores:
            if m["id"] == motor_id:
                print(f"\nMotor encontrado:")
                print(f"ID: {m['id']}")
                print(f"Nome: {m['nome']}")
                print(f"Potência: {m['potencia_cv']} CV")
                print(f"Tipo: {m['tipo']}")
                print(f"Status: {m['status']}")
                return
        print("Motor não encontrado.")
    except ValueError:
        print("Erro: Digite um número inteiro válido para o ID.")

def atualizar_motor(motores):
    print("\n--- Atualizar Motor ---")
    try:
        motor_id = int(input("Digite o ID do motor que deseja atualizar: "))
        for m in motores:
            if m["id"] == motor_id:
                print(f"Motor atual: {m['nome']} ({m['status']})")
                m["nome"] = input("Novo nome (deixe em branco para manter): ").strip() or m["nome"]
                
                nova_potencia = input("Nova potência em CV (deixe em branco para manter): ").strip()
                if nova_potencia:
                    m["potencia_cv"] = float(nova_potencia)
                    
                m["tipo"] = input("Novo tipo (deixe em branco para manter): ").strip() or m["tipo"]
                m["status"] = input("Novo status (deixe em branco para manter): ").strip() or m["status"]
                
                print("Motor atualizado com sucesso!")
                return
        print("Motor não encontrado.")
    except ValueError:
        print("Erro: Valor inválido fornecido durante a atualização.")

def excluir_motor(motores):
    print("\n--- Excluir Motor ---")
    try:
        motor_id = int(input("Digite o ID do motor que deseja excluir: "))
        for i, m in enumerate(motores):
            if m["id"] == motor_id:
                removido = motores.pop(i)
                print(f"Motor '{removido['nome']}' removido com sucesso!")
                return
        print("Motor não encontrado.")
    except ValueError:
        print("Erro: Digite um número inteiro válido para o ID.")

def main():
    motores = [] # Lista principal (array) que armazena os dicionários de motores
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-6): ").strip()
        
        if opcao == "1":
            cadastrar_motor(motores)
        elif opcao == "2":
            listar_motores(motores)
        elif opcao == "3":
            buscar_motor(motores)
        elif opcao == "4":
            atualizar_motor(motores)
        elif opcao == "5":
            excluir_motor(motores)
        elif opcao == "6":
            print("\nSaindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida! Escolha um número entre 1 e 6.")

if __name__ == "__main__":
    main()
    