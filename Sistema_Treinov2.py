import json
import os

ARQUIVO_TREINOS = 'treinos.json'
ARQUIVO_USUARIOS = 'usuarios.json'

# --- Funções de Utilitário para JSON ---

def carregar_dados(nome_arquivo):
    """Carrega dados do arquivo JSON especificado."""
    if os.path.exists(nome_arquivo):
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    else:
        return []

def salvar_dados(dados, nome_arquivo):
    """Salva os dados no arquivo JSON especificado."""
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
    print(f"\nDados salvos em {nome_arquivo} com sucesso!")

# --- Funcionalidades de Usuário ---

def listar_usuarios(usuarios):
    """Exibe todos os usuários cadastrados."""
    print("\n--- LISTA DE USUÁRIOS ---")
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return
    
    for user in usuarios:
        print(f"ID: {user['id']} | Nome: {user['nome']} | Idade: {user['idade']} | Objetivo: {user['objetivo']}")
    print("-" * 30)

def cadastrar_usuario(usuarios):
    """Permite ao usuário cadastrar uma nova pessoa."""
    print("\n--- CADASTRO DE NOVO USUÁRIO ---")
    
    novo_id = usuarios[-1]['id'] + 1 if usuarios else 1
    
    nome = input("Nome do Usuário: ")
    
    while True:
        try:
            idade = int(input("Idade: "))
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite a idade como um número.")

    objetivo = input("Objetivo (Ex: Hipertrofia, Emagrecimento, etc.): ")

    novo_usuario = {
        'id': novo_id,
        'nome': nome,
        'idade': idade,
        'objetivo': objetivo
    }
    
    usuarios.append(novo_usuario)
    salvar_dados(usuarios, ARQUIVO_USUARIOS)
    print(f"\nUsuário '{nome}' (ID: {novo_id}) cadastrado com sucesso!")
    return novo_id # Retorna o ID para uso imediato, se necessário

# --- Funcionalidades de Treino (Modificadas) ---

def cadastrar_treino(treinos, usuarios):
    """Permite ao usuário cadastrar um novo treino e vinculá-lo a um usuário."""
    if not usuarios:
        print("\nERRO: Você precisa cadastrar um usuário primeiro!")
        return

    print("\n--- CADASTRO DE NOVO TREINO ---")
    listar_usuarios(usuarios)

    # 1. Escolher o Usuário
    usuario_escolhido = None
    while not usuario_escolhido:
        try:
            user_id = int(input("Digite o ID do Usuário para este treino: "))
            for user in usuarios:
                if user['id'] == user_id:
                    usuario_escolhido = user
                    break
            
            if not usuario_escolhido:
                print(f"Usuário com ID {user_id} não encontrado. Tente novamente.")
        except ValueError:
            print("ID inválido. Por favor, digite um número.")

    print(f"\nCadastrando treino para: {usuario_escolhido['nome']} (Objetivo: {usuario_escolhido['objetivo']})")
    
    # 2. Cadastro do Treino em si
    novo_id = treinos[-1]['id'] + 1 if treinos else 1
    
    nome = input("Nome do Treino (Ex: Treino A): ")
    
    exercicios = []
    print("\nAdicionar exercícios (digite 'fim' no nome para terminar):")
    while True:
        nome_exercicio = input(f"Nome do Exercício (ou 'fim'): ")
        if nome_exercicio.lower() == 'fim':
            break
        
        series = input(f"Séries para {nome_exercicio}: ")
        repeticoes = input(f"Repetições/Tempo de Descanso: ")
        
        exercicios.append({
            'nome': nome_exercicio,
            'series': series,
            'repeticoes': repeticoes
        })

    novo_treino = {
        'id': novo_id,
        'usuario_id': usuario_escolhido['id'], # Chave de ligação
        'nome': nome,
        'exercicios': exercicios
    }
    
    treinos.append(novo_treino)
    salvar_dados(treinos, ARQUIVO_TREINOS)
    print(f"\nTreino '{nome}' (ID: {novo_id}) cadastrado e vinculado a {usuario_escolhido['nome']}!")


def listar_treinos(treinos, usuarios):
    """Exibe todos os treinos, mostrando a quem pertence."""
    print("\n--- LISTA DE TREINOS CADASTRADOS ---")
    if not treinos:
        print("Nenhum treino cadastrado.")
        return
    
    # Cria um mapeamento rápido (ID -> Nome) para evitar loops
    mapa_usuarios = {user['id']: user['nome'] for user in usuarios}

    for treino in treinos:
        nome_usuario = mapa_usuarios.get(treino.get('usuario_id'), "Usuário Não Encontrado")

        print(f"\nID Treino: {treino['id']} | Nome: {treino['nome']}")
        print(f" -> Para Usuário: {nome_usuario}")
        print("   Exercícios:")
        if treino.get('exercicios'):
            for i, exercicio in enumerate(treino['exercicios'], 1):
                print(f"     {i}. {exercicio['nome']} - {exercicio['series']} séries de {exercicio['repeticoes']}")
        else:
            print("     Nenhum exercício cadastrado.")
    print("-" * 40)

# A função de buscar e excluir treino/usuário podem ser implementadas de forma semelhante.
# Por simplicidade, vou manter apenas as principais para a demonstração.

# --- Menu Principal ---

def menu():
    """Exibe o menu principal e processa a escolha do usuário."""
    
    # Carrega ambos os conjuntos de dados
    usuarios = carregar_dados(ARQUIVO_USUARIOS)
    treinos = carregar_dados(ARQUIVO_TREINOS)
    
    while True:
        print("\n==================================")
        print("  SISTEMA DE TREINOS v2")
        print("==================================")
        print("1. Cadastrar NOVO USUÁRIO (Nome, Idade, Objetivo)")
        print("2. Listar Usuários")
        print("3. Cadastrar NOVO TREINO e Vincular ao Usuário")
        print("4. Listar Todos os Treinos")
        print("5. Sair")
        print("----------------------------------")
        
        escolha = input("Escolha uma opção: ")
        
        if escolha == '1':
            cadastrar_usuario(usuarios)
        elif escolha == '2':
            listar_usuarios(usuarios)
        elif escolha == '3':
            cadastrar_treino(treinos, usuarios)
        elif escolha == '4':
            listar_treinos(treinos, usuarios)
        elif escolha == '5':
            print("Saindo do sistema Franguinho? Vá com Deus!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()