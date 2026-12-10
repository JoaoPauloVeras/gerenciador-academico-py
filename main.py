from Modelos import SistemaAcademico


def main() -> None:
    sistema = SistemaAcademico()

    while True:
        print("\n[1] Cadastrar  [2] Lançar Nota  [3] Buscar  [4] Listar  [0] Sair")
        opcao = input("Escolha: ").strip()

        try:
            if opcao == "1":
                mat = input("Matrícula: ")
                nome = input("Nome: ")
                sistema.cadastrarEstudante(mat, nome)
                print("Estudante cadastrado com sucesso!")

            elif opcao == "2":
                mat = input("Matrícula: ")
                nota = float(input("Nota (0 a 10): "))
                sistema.registrarNota(nota, mat)
                print("Nota registrada!")

            elif opcao == "3":
                mat = input("Matrícula: ")
                print(sistema.buscar_por_matricula(mat))

            elif opcao == "4":
                estudantes = sistema.listarEstudantes()
                if not estudantes:
                    print("Nenhum estudante cadastrado.")
                for est in estudantes:
                    print(est)

            elif opcao == "0":
                break
            else:
                print("Opção inválida.")

        except ValueError as erro:
            print(f"Erro de validação: {erro}")
        except LookupError as erro:
            print(f"Erro de busca: {erro}")


if __name__ == "__main__":
    main()
