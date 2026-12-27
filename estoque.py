# Controle de estoque de uma farmácia (versão 1)
# Use somente dados fictícios.

import json
from pathlib import Path

# O arquivo fica na mesma pasta do programa
ARQUIVO = Path(__file__).with_name("estoque.json")


def carregar_estoque():
    """Lê o estoque salvo. Se o arquivo ainda não existe, começa vazio."""
    if ARQUIVO.exists():
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    return {}


def salvar_estoque():
    """Grava o estoque no arquivo."""
    texto = json.dumps(estoque, ensure_ascii=False, indent=4)
    ARQUIVO.write_text(texto, encoding="utf-8")


# O estoque é um dicionário: nome do item -> quantidade
estoque = carregar_estoque()


def ler_nome():
    """Pede o nome do item e padroniza o texto."""
    return input("Nome do item: ").strip().lower()


def ler_quantidade():
    """Pede uma quantidade até a pessoa digitar um número maior que zero."""
    while True:
        texto = input("Quantidade: ").strip()
        if texto.isdecimal() and int(texto) > 0:
            return int(texto)
        print("Digite um número inteiro maior que zero.")


def cadastrar_item():
    """Cadastra um item novo ou soma ao que já existe."""
    nome = ler_nome()
    if nome == "":
        print("O nome não pode ficar vazio.")
        return

    quantidade = ler_quantidade()

    if nome in estoque:
        estoque[nome] = estoque[nome] + quantidade
    else:
        estoque[nome] = quantidade

    salvar_estoque()
    print(f"Pronto! {nome}: {estoque[nome]} no estoque.")


def buscar_item():
    """Mostra a quantidade de um item."""
    nome = ler_nome()

    if nome in estoque:
        print(f"{nome}: {estoque[nome]} no estoque.")
    else:
        print("Item não encontrado.")


def listar_estoque():
    """Mostra todos os itens e suas quantidades."""
    if not estoque:
        print("O estoque está vazio.")
        return

    for nome, quantidade in estoque.items():
        print(f"- {nome}: {quantidade}")


def retirar_item():
    """Retira uma quantidade, sem deixar o estoque ficar negativo."""
    nome = ler_nome()
    if nome not in estoque:
        print("Item não encontrado.")
        return

    print(f"Disponível: {estoque[nome]}")
    quantidade = ler_quantidade()

    if quantidade > estoque[nome]:
        print("Não há quantidade suficiente.")
        return

    estoque[nome] = estoque[nome] - quantidade
    salvar_estoque()
    print(f"Retirada feita. Restam {estoque[nome]}.")


def menu():
    """Mostra as opções e chama a função escolhida."""
    while True:
        print("\n=== ESTOQUE DA FARMÁCIA ===")
        print("1 - Cadastrar item / dar entrada")
        print("2 - Ver estoque")
        print("3 - Retirar item")
        print("4 - Buscar item")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_item()
        elif opcao == "2":
            listar_estoque()
        elif opcao == "3":
            retirar_item()
        elif opcao == "4":
            buscar_item()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


menu()
