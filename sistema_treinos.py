import json
import os
import time

# CONFIGURAÇÕES E ARQUIVOS
ARQUIVO_EXERCICIOS = "exercicios.json"
ARQUIVO_TREINOS = "treinos.json"


# FUNÇÕES AUXILIARES DE ARQUIVO
def carregar_dados(arquivo):
    if not os.path.exists(arquivo):
        with open(arquivo, "w") as f:
            json.dump([], f)
        return []
    try:
        with open(arquivo, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def salvar_dados(arquivo, dados):
    with open(arquivo, "w") as f:
        json.dump(dados, f, indent=4)


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def pausa():
    input("\nPressione Enter para continuar...")


# GERENCIAMENTO DE EXERCÍCIOS


def menu_exercicios():
    while True:
        limpar_tela()
        print("=== GESTÃO DE EXERCÍCIOS ===")
        print("1. Adicionar Exercício")
        print("2. Listar Exercícios")
        print("3. Buscar Exercício por Nome")
        print("4. Atualizar Exercício")
        print("5. Remover Exercício")
        print("0. Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_exercicio()
        elif opcao == "2":
            listar_exercicios(pausa_final=True)
        elif opcao == "3":
            buscar_exercicio()
        elif opcao == "4":
            atualizar_exercicio()
        elif opcao == "5":
            remover_exercicio()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
            time.sleep(1)


def adicionar_exercicio():
    limpar_tela()
    print("--- Novo Exercício ---")
    nome = input("Nome do exercício: ").strip()
    tipo = input("Grupo Muscular/Tipo (ex: Peito, Cardio): ").strip()
    repeticoes = input("Repetições sugeridas (ex: 3x12): ").strip()

    exercicios = carregar_dados(ARQUIVO_EXERCICIOS)

    # Gerar ID único
    novo_id = 1 if not exercicios else max(e["id"] for e in exercicios) + 1

    novo_exercicio = {
        "id": novo_id,
        "nome": nome,
        "tipo": tipo,
        "repeticoes_padrao": repeticoes,
    }

    exercicios.append(novo_exercicio)
    salvar_dados(ARQUIVO_EXERCICIOS, exercicios)
    print("Exercício cadastrado com sucesso!")
    pausa()


def listar_exercicios(pausa_final=False):
    exercicios = carregar_dados(ARQUIVO_EXERCICIOS)
    print("\n--- Lista de Exercícios ---")
    print(f"{'ID':<5} | {'Nome':<20} | {'Tipo':<15} | {'Padrão'}")
    print("-" * 60)
    for ex in exercicios:
        print(
            f"{ex['id']:<5} | {ex['nome']:<20} | {ex['tipo']:<15} | {ex['repeticoes_padrao']}"
        )
    if pausa_final:
        pausa()
    return exercicios


def buscar_exercicio():
    termo = input("\nDigite o nome para buscar: ").lower()
    exercicios = carregar_dados(ARQUIVO_EXERCICIOS)
    encontrados = [ex for ex in exercicios if termo in ex["nome"].lower()]

    if encontrados:
        print(f"\nEncontrados {len(encontrados)} exercícios:")
        for ex in encontrados:
            print(f"ID: {ex['id']} | Nome: {ex['nome']} | Tipo: {ex['tipo']}")
    else:
        print("Nenhum exercício encontrado.")
    pausa()


def atualizar_exercicio():
    listar_exercicios()
    try:
        id_alvo = int(input("\nDigite o ID do exercício para atualizar: "))
        exercicios = carregar_dados(ARQUIVO_EXERCICIOS)

        for ex in exercicios:
            if ex["id"] == id_alvo:
                print(f"Atualizando: {ex['nome']}")
                ex["nome"] = input(f"Novo nome ({ex['nome']}): ").strip() or ex["nome"]
                ex["tipo"] = input(f"Novo tipo ({ex['tipo']}): ").strip() or ex["tipo"]
                ex["repeticoes_padrao"] = (
                    input(f"Novas repetições ({ex['repeticoes_padrao']}): ").strip()
                    or ex["repeticoes_padrao"]
                )

                salvar_dados(ARQUIVO_EXERCICIOS, exercicios)
                print("Atualizado com sucesso!")
                pausa()
                return
        print("ID não encontrado.")
    except ValueError:
        print("ID inválido.")
    pausa()


def remover_exercicio():
    listar_exercicios()
    try:
        id_alvo = int(input("\nDigite o ID do exercício para remover: "))
        exercicios = carregar_dados(ARQUIVO_EXERCICIOS)

        # Verifica se o exercício está em uso em algum treino antes de apagar
        treinos = carregar_dados(ARQUIVO_TREINOS)
        em_uso = any(
            any(item["id_exercicio"] == id_alvo for item in t["itens"]) for t in treinos
        )

        if em_uso:
            print(
                "ERRO: Este exercício está vinculado a um treino e não pode ser removido."
            )
        else:
            novos_exercicios = [ex for ex in exercicios if ex["id"] != id_alvo]
            if len(novos_exercicios) < len(exercicios):
                salvar_dados(ARQUIVO_EXERCICIOS, novos_exercicios)
                print("Removido com sucesso!")
            else:
                print("ID não encontrado.")
    except ValueError:
        print("ID inválido.")
    pausa()


# GERENCIAMENTO DE TREINOS


def menu_treinos():
    while True:
        limpar_tela()
        print("=== GESTÃO DE TREINOS ===")
        print("1. Criar Novo Treino")
        print("2. Listar Treinos")
        print("3. Detalhes do Treino (Relatório)")
        print("4. Atualizar Treino")
        print("5. Remover Treino")
        print("0. Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            criar_treino()
        elif opcao == "2":
            listar_treinos(pausa_final=True)
        elif opcao == "3":
            relatorio_treino()
        elif opcao == "4":
            atualizar_treino()
        elif opcao == "5":
            remover_treino()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
            time.sleep(1)


def criar_treino():
    limpar_tela()
    print("--- Novo Treino ---")
    nome = input("Nome do Treino (ex: Treino A - Hipertrofia): ").strip()
    descricao = input("Descrição/Objetivo: ").strip()

    itens_treino = []
    while True:
        limpar_tela()
        print(f"Adicionando exercícios ao: {nome}")
        print(f"Exercícios atuais: {len(itens_treino)}")
        print("-" * 30)
        exercicios_disponiveis = listar_exercicios()

        try:
            escolha = int(
                input(
                    "\nDigite o ID do exercício para adicionar (ou 0 para finalizar): "
                )
            )
            if escolha == 0:
                break

            # Verifica se existe
            exercicio_selecionado = next(
                (ex for ex in exercicios_disponiveis if ex["id"] == escolha), None
            )

            if exercicio_selecionado:
                series = input("Número de Séries: ")
                reps = input("Número de Repetições: ")
                carga = input("Carga (kg) ou 'Livre': ")

                itens_treino.append(
                    {
                        "id_exercicio": escolha,
                        "nome_exercicio": exercicio_selecionado["nome"],
                        "series": series,
                        "repeticoes": reps,
                        "carga": carga,
                    }
                )
                print("Exercício adicionado!")
                time.sleep(0.5)
            else:
                print("ID não encontrado.")
                time.sleep(1)
        except ValueError:
            print("Entrada inválida.")

    if not itens_treino:
        print("Treino vazio descartado.")
        pausa()
        return

    treinos = carregar_dados(ARQUIVO_TREINOS)
    novo_id = 1 if not treinos else max(t["id"] for t in treinos) + 1

    novo_treino = {
        "id": novo_id,
        "nome": nome,
        "descricao": descricao,
        "itens": itens_treino,
    }

    treinos.append(novo_treino)
    salvar_dados(ARQUIVO_TREINOS, treinos)
    print("Treino salvo com sucesso!")
    pausa()


def listar_treinos(pausa_final=False):
    treinos = carregar_dados(ARQUIVO_TREINOS)
    print("\n--- Treinos Cadastrados ---")
    for t in treinos:
        qtd_ex = len(t["itens"])
        print(f"ID: {t['id']} | Nome: {t['nome']} | Exercícios: {qtd_ex}")
    if pausa_final:
        pausa()
    return treinos


def relatorio_treino():
    listar_treinos()
    try:
        id_alvo = int(input("\nDigite o ID do treino para ver detalhes: "))
        treinos = carregar_dados(ARQUIVO_TREINOS)
        treino = next((t for t in treinos if t["id"] == id_alvo), None)

        if treino:
            limpar_tela()
            print(f"=== {treino['nome']} ===")
            print(f"Objetivo: {treino['descricao']}")
            print("-" * 50)
            print(f"{'Exercício':<20} | {'Séries':<8} | {'Reps':<8} | {'Carga'}")
            print("-" * 50)
            for item in treino["itens"]:
                print(
                    f"{item['nome_exercicio']:<20} | {item['series']:<8} | {item['repeticoes']:<8} | {item['carga']}"
                )
            print("-" * 50)
        else:
            print("Treino não encontrado.")
    except ValueError:
        print("ID inválido.")
    pausa()


def remover_treino():
    listar_treinos()
    try:
        id_alvo = int(input("\nDigite o ID do treino para remover: "))
        treinos = carregar_dados(ARQUIVO_TREINOS)

        novos_treinos = [t for t in treinos if t["id"] != id_alvo]

        if len(novos_treinos) < len(treinos):
            salvar_dados(ARQUIVO_TREINOS, novos_treinos)
            print("Treino removido!")
        else:
            print("ID não encontrado.")
    except ValueError:
        print("ID inválido.")
    pausa()


def atualizar_treino():
    listar_treinos()
    try:
        id_alvo = int(input("\nID do treino para editar cabeçalho: "))
        treinos = carregar_dados(ARQUIVO_TREINOS)

        for t in treinos:
            if t["id"] == id_alvo:
                t["nome"] = input(f"Novo nome ({t['nome']}): ").strip() or t["nome"]
                t["descricao"] = (
                    input(f"Nova descrição ({t['descricao']}): ").strip()
                    or t["descricao"]
                )
                salvar_dados(ARQUIVO_TREINOS, treinos)
                print("Treino atualizado!")
                pausa()
                return
        print("Treino não encontrado.")
    except ValueError:
        pass
    pausa()


# FUNCIONALIDADES ADICIONAIS


def menu_extras():
    while True:
        limpar_tela()
        print("=== FERRAMENTAS EXTRAS ===")
        print("1. Calculadora de IMC")
        print("2. Simular/Executar Treino (Modo Play)")
        print("0. Voltar")

        opcao = input("Escolha: ")

        if opcao == "1":
            calculadora_imc()
        elif opcao == "2":
            simular_treino()
        elif opcao == "0":
            break


def calculadora_imc():
    limpar_tela()
    print("--- Calculadora de IMC ---")
    try:
        peso = float(input("Digite seu peso (kg): "))
        altura = float(input("Digite sua altura (m): "))

        imc = peso / (altura**2)

        classificacao = ""
        if imc < 18.5:
            classificacao = "Abaixo do peso"
        elif imc < 24.9:
            classificacao = "Peso normal"
        elif imc < 29.9:
            classificacao = "Sobrepeso"
        else:
            classificacao = "Obesidade"

        print(f"\nSeu IMC é: {imc:.2f}")
        print(f"Classificação: {classificacao}")

    except ValueError:
        print("Valores inválidos. Use ponto para decimais (ex: 1.75).")
    pausa()


def simular_treino():
    listar_treinos()
    try:
        id_alvo = int(input("\nEscolha o treino para iniciar: "))
        treinos = carregar_dados(ARQUIVO_TREINOS)
        treino = next((t for t in treinos if t["id"] == id_alvo), None)

        if treino:
            limpar_tela()
            print(f"INICIANDO TREINO: {treino['nome'].upper()}")
            print("Prepare-se...")
            time.sleep(2)

            for i, item in enumerate(treino["itens"], 1):
                limpar_tela()
                print(f"Exercício {i}/{len(treino['itens'])}")
                print(f"Nome: {item['nome_exercicio']}")
                print(f"Séries: {item['series']} | Repetições: {item['repeticoes']}")
                print(f"Carga: {item['carga']}")
                print("\n[ENTER] Próximo exercício | [S] Sair")

                if input().lower() == "s":
                    print("Treino interrompido.")
                    break
            else:
                print("\nPARABÉNS! Treino concluído!")
        else:
            print("Treino inválido.")
    except ValueError:
        pass
    pausa()


# MENU PRINCIPAL


def main():
    while True:
        limpar_tela()
        print("=====================================")
        print("   SISTEMA DE GESTÃO DE TREINOS      ")
        print("=====================================")
        print("1. Gerenciar Exercícios")
        print("2. Gerenciar Treinos")
        print("3. Ferramentas Extras (IMC / Simulação)")
        print("0. Sair")
        print("=====================================")

        opcao = input("Opção: ")

        if opcao == "1":
            menu_exercicios()
        elif opcao == "2":
            menu_treinos()
        elif opcao == "3":
            menu_extras()
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida.")
            time.sleep(1)


if __name__ == "__main__":
    main()
