# ================================
# Sistema de Gerenciamento de Exercícios
# ================================

exercicios = []


def adicionar_exercicio():
    print("\n=== Adicionar Novo Exercício ===")
    nome = input("Nome do exercício: ").strip()
    tipo = input("Tipo (ex: força, cardio, mobilidade...): ").strip()
    musculo = input("Músculo alvo (ex: peito, costas, bíceps...): ").strip()

    exercicio = {
        "nome": nome,
        "tipo": tipo,
        "musculo": musculo
    }

    exercicios.append(exercicio)
    print(f"✅ Exercício '{nome}' adicionado com sucesso!")


def listar_exercicios():
    print("\n=== Lista de Exercícios ===")
    if not exercicios:
        print("Nenhum exercício cadastrado.")
        return

    for i, ex in enumerate(exercicios, start=1):
        print(f"{i}. Nome: {ex['nome']} | Tipo: {ex['tipo']} | Músculo Alvo: {ex['musculo']}")


def buscar_exercicio():
    print("\n=== Buscar Exercícios por Músculo Alvo ===")

    if not exercicios:
        print("❌ Nenhum exercício cadastrado ainda.")
        return

    musculos_disponiveis = sorted(list(set(ex["musculo"].capitalize() for ex in exercicios)))

    print("Músculos disponíveis:")
    for i, musculo in enumerate(musculos_disponiveis, start=1):
        print(f"{i}. {musculo}")

    try:
        escolha = int(input("Escolha o número do músculo: ")) - 1
        if 0 <= escolha < len(musculos_disponiveis):
            musculo_escolhido = musculos_disponiveis[escolha].lower()
            encontrados = [ex for ex in exercicios if ex["musculo"].lower() == musculo_escolhido]

            print(f"\nExercícios para o músculo '{musculo_escolhido.capitalize()}':")
            for ex in encontrados:
                print(f"✅ {ex['nome']} | Tipo: {ex['tipo']}")
        else:
            print("❌ Opção inválida.")
    except ValueError:
        print("❌ Entrada inválida. Digite o número do músculo.")


def atualizar_exercicio():
    print("\n=== Atualizar Exercício ===")
    listar_exercicios()
    if not exercicios:
        return

    try:
        indice = int(input("Número do exercício a atualizar: ")) - 1
        if 0 <= indice < len(exercicios):
            print("Deixe em branco caso não queira alterar o campo.")
            novo_nome = input(f"Novo nome ({exercicios[indice]['nome']}): ").strip()
            novo_tipo = input(f"Novo tipo ({exercicios[indice]['tipo']}): ").strip()
            novo_musculo = input(f"Novo músculo alvo ({exercicios[indice]['musculo']}): ").strip()

            if novo_nome:
                exercicios[indice]['nome'] = novo_nome
            if novo_tipo:
                exercicios[indice]['tipo'] = novo_tipo
            if novo_musculo:
                exercicios[indice]['musculo'] = novo_musculo

            print("✅ Exercício atualizado com sucesso!")
        else:
            print("❌ Índice inválido.")
    except ValueError:
        print("❌ Entrada inválida.")


def remover_exercicio():
    print("\n=== Remover Exercício ===")
    listar_exercicios()
    if not exercicios:
        return

    try:
        indice = int(input("Número do exercício a remover: ")) - 1
        if 0 <= indice < len(exercicios):
            removido = exercicios.pop(indice)
            print(f"🗑️ '{removido['nome']}' removido com sucesso!")
        else:
            print("❌ Índice inválido.")
    except ValueError:
        print("❌ Entrada inválida.")
