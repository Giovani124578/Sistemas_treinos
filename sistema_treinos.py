# ================================
# Sistema de Gerenciamento de Treinos
# ================================

treinos = []  # Lista de treinos


def adicionar_treino(exercicios):
    print("\n=== Adicionar Novo Treino ===")
    nome = input("Nome do treino: ").strip()

    if not exercicios:
        print("❌ Nenhum exercício cadastrado. Cadastre exercícios primeiro.")
        return

    treino_exercicios = []

    while True:
        print("\nExercícios disponíveis:")
        for i, ex in enumerate(exercicios, start=1):
            print(f"{i}. {ex['nome']} ({ex['musculo']})")

        escolha = input("Escolha o número do exercício para adicionar (ou 0 para finalizar): ")

        if escolha == "0":
            break

        try:
            indice = int(escolha) - 1
            if 0 <= indice < len(exercicios):
                series = input("Número de séries: ")
                repeticoes = input("Número de repetições: ")
                treino_exercicios.append({
                    "nome": exercicios[indice]['nome'],
                    "musculo": exercicios[indice]['musculo'],
                    "tipo": exercicios[indice]['tipo'],
                    "series": series,
                    "repeticoes": repeticoes
                })
                print(f"✅ Exercício '{exercicios[indice]['nome']}' adicionado ao treino!")
            else:
                print("❌ Índice inválido.")
        except ValueError:
            print("❌ Entrada inválida.")

    if treino_exercicios:
        treino = {"nome": nome, "exercicios": treino_exercicios}
        treinos.append(treino)
        print(f"✅ Treino '{nome}' adicionado com sucesso!")
    else:
        print("❌ Nenhum exercício adicionado ao treino.")


def listar_treinos():
    print("\n=== Lista de Treinos ===")
    if not treinos:
        print("Nenhum treino cadastrado.")
        return

    for i, treino in enumerate(treinos, start=1):
        print(f"\n{i}. Treino: {treino['nome']}")
        for ex in treino['exercicios']:
            print(f"   - {ex['nome']} | {ex['musculo']} | {ex['tipo']} | {ex['series']}x{ex['repeticoes']}")


def buscar_treino():
    print("\n=== Buscar Treino pelo Nome ===")
    if not treinos:
        print("❌ Nenhum treino cadastrado.")
        return

    nome_busca = input("Digite parte ou o nome completo do treino: ").strip().lower()
    encontrados = [t for t in treinos if nome_busca in t['nome'].lower()]

    if encontrados:
        print(f"\n✅ {len(encontrados)} treino(s) encontrado(s):")
        for t in encontrados:
            print(f"\nTreino: {t['nome']}")
            for ex in t['exercicios']:
                print(f"   - {ex['nome']} | {ex['musculo']} | {ex['tipo']} | {ex['series']}x{ex['repeticoes']}")
    else:
        print("❌ Nenhum treino encontrado com esse nome.")


def atualizar_treino():
    print("\n=== Atualizar Treino ===")
    listar_treinos()
    if not treinos:
        return

    try:
        indice = int(input("Número do treino a atualizar: ")) - 1
        if 0 <= indice < len(treinos):
            treino = treinos[indice]

            # Alterar nome do treino
            novo_nome = input(f"Novo nome do treino ({treino['nome']}): ").strip()
            if novo_nome:
                treino['nome'] = novo_nome
                print("✅ Nome do treino atualizado.")

            # Menu para adicionar ou remover exercícios
            while True:
                print("\nExercícios atuais do treino:")
                for i, ex in enumerate(treino['exercicios'], start=1):
                    print(f"{i}. {ex['nome']} | {ex['musculo']} | {ex['tipo']} | {ex['series']}x{ex['repeticoes']}")

                print("\nO que deseja fazer?")
                print("1. Adicionar exercício")
                print("2. Remover exercício")
                print("0. Finalizar atualização")

                opcao = input("Escolha uma opção: ")

                if opcao == "1":
                    from sistema_exercicios import exercicios as lista_exercicios
                    if not lista_exercicios:
                        print("❌ Nenhum exercício cadastrado para adicionar.")
                        continue

                    print("\nExercícios disponíveis:")
                    for i, ex in enumerate(lista_exercicios, start=1):
                        print(f"{i}. {ex['nome']} ({ex['musculo']})")

                    try:
                        escolha = int(input("Escolha o número do exercício para adicionar: ")) - 1
                        if 0 <= escolha < len(lista_exercicios):
                            series = input("Número de séries: ")
                            repeticoes = input("Número de repetições: ")
                            treino['exercicios'].append({
                                "nome": lista_exercicios[escolha]['nome'],
                                "musculo": lista_exercicios[escolha]['musculo'],
                                "tipo": lista_exercicios[escolha]['tipo'],
                                "series": series,
                                "repeticoes": repeticoes
                            })
                            print(f"✅ Exercício '{lista_exercicios[escolha]['nome']}' adicionado!")
                        else:
                            print("❌ Índice inválido.")
                    except ValueError:
                        print("❌ Entrada inválida.")

                elif opcao == "2":
                    try:
                        escolha = int(input("Número do exercício para remover: ")) - 1
                        if 0 <= escolha < len(treino['exercicios']):
                            removido = treino['exercicios'].pop(escolha)
                            print(f"🗑️ Exercício '{removido['nome']}' removido do treino!")
                        else:
                            print("❌ Índice inválido.")
                    except ValueError:
                        print("❌ Entrada inválida.")

                elif opcao == "0":
                    print("✅ Atualização do treino finalizada.")
                    break
                else:
                    print("❌ Opção inválida.")

        else:
            print("❌ Índice inválido.")
    except ValueError:
        print("❌ Entrada inválida.")


def remover_treino():
    print("\n=== Remover Treino ===")
    listar_treinos()
    if not treinos:
        return

    try:
        indice = int(input("Número do treino a remover: ")) - 1
        if 0 <= indice < len(treinos):
            removido = treinos.pop(indice)
            print(f"🗑️ Treino '{removido['nome']}' removido com sucesso!")
        else:
            print("❌ Índice inválido.")
    except ValueError:
        print("❌ Entrada inválida.")
