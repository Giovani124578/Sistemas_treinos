from sistema_exercicios import (
    adicionar_exercicio,
    listar_exercicios,
    buscar_exercicio,
    atualizar_exercicio,
    remover_exercicio,
    exercicios
)

from sistema_treinos import (
    adicionar_treino,
    listar_treinos,
    buscar_treino,
    atualizar_treino,
    remover_treino
)


# ================================
# MENU DE EXERCÍCIOS
# ================================
def menu_exercicios():
    while True:
        print("\n===== MENU DE EXERCÍCIOS =====")
        print("1. Adicionar Exercício")
        print("2. Listar Exercícios")
        print("3. Buscar Exercício por Músculo")
        print("4. Atualizar Exercício")
        print("5. Remover Exercício")
        print("0. Voltar ao Menu Principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_exercicio()
        elif opcao == "2":
            listar_exercicios()
        elif opcao == "3":
            buscar_exercicio()
        elif opcao == "4":
            atualizar_exercicio()
        elif opcao == "5":
            remover_exercicio()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida. Tente novamente.")


# ================================
# MENU DE TREINOS
# ================================
def menu_treinos():
    while True:
        print("\n===== MENU DE TREINOS =====")
        print("1. Adicionar Treino")
        print("2. Listar Treinos")
        print("3. Buscar Treino pelo Nome")
        print("4. Atualizar Treino")
        print("5. Remover Treino")
        print("0. Voltar ao Menu Principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_treino(exercicios)
        elif opcao == "2":
            listar_treinos()
        elif opcao == "3":
            buscar_treino()
        elif opcao == "4":
            atualizar_treino()
        elif opcao == "5":
            remover_treino()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida. Tente novamente.")


# ================================
# MENU PRINCIPAL
# ================================
def menu_principal():
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Gerenciar Exercícios")
        print("2. Gerenciar Treinos")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_exercicios()
        elif opcao == "2":
            menu_treinos()
        elif opcao == "0":
            print("👋 Saindo do sistema...")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")


# ================================
# INÍCIO DO PROGRAMA
# ================================
if __name__ == "__main__":
    menu_principal()
