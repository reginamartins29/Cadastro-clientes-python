
cliente = []

def cadastrar_cliente():
    print("--- Cadastro de Cliente ---")
    nome = input("Digite o nome do cliente: ")
    email = input("Digite o email do cliente: ")
    telefone = input("Digite o telefone do cliente: ")

    cliente.append({
        "nome": nome,
        "email": email,
        "telefone": telefone
    })
   
    print("Cliente cadastrado com sucesso!")
    
def listar_clientes():
        print("--- Lista de Clientes ---")
        if not cliente:
            print("Nenhum cliente cadastrado.")
        else:
            print("Clientes cadastrados:")
            for idx, c in enumerate(cliente, start=1):
                print(f"{idx}. Nome: {c['nome']}, Email: {c['email']}, Telefone: {c['telefone']}")

def buscar_cliente():
        print("--- Buscar Cliente ---")
        nome_busca = input("Digite o nome do cliente para buscar: ")
        encontrados = [c for c in cliente if c['nome'].lower() == nome_busca.lower()]
        
        if encontrados:
            print("Cliente(s) encontrado(s):")
            for c in encontrados:
                print(f"Nome: {c['nome']}, Email: {c['email']}, Telefone: {c['telefone']}")
        else:
            print("Nenhum cliente encontrado com esse nome.")     


while True:
            print("\n--- Menu Principal ---")
            print("1. Cadastrar Cliente")
            print("2. Listar Clientes")
            print("3. Buscar Cliente")
            print("4. Sair")

            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                cadastrar_cliente()
            elif escolha == '2':
                listar_clientes()
            elif escolha == '3':
                buscar_cliente()
            elif escolha == '4':
                print("Saindo do programa...")
                break
            else:
                print("Opção inválida. Por favor, tente novamente.")          