"""Caderno de Estudos com IA, versão 0.2: anotações salvas em JSON."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from caderno.armazenamento import ArquivoCorrompidoError, carregar, salvar
from caderno.notas import adicionar, buscar, remover

PASTA_DO_APP = Path(__file__).parent
load_dotenv(PASTA_DO_APP / ".env")
ARQUIVO = PASTA_DO_APP / os.getenv("CADERNO_ARQUIVO", "notas.json")
NOME_DO_APP = os.getenv("APP_NOME", "Caderno de Estudos")


def mostrar_menu():
    print()
    print(f"=== {NOME_DO_APP} ===")
    print("1. Nova anotação")
    print("2. Listar anotações")
    print("3. Buscar por palavra ou tag")
    print("4. Apagar anotação")
    print("0. Sair")


def mostrar(nota):
    tags = ", ".join(nota["tags"]) or "sem tags"
    print(f"#{nota['id']} [{nota['criada_em']}] {nota['texto']} ({tags})")


def listar(notas):
    if not notas:
        print("Nenhuma anotação ainda.")
    for nota in notas:
        mostrar(nota)


def main():
    try:
        notas = carregar(ARQUIVO)
    except ArquivoCorrompidoError as erro:
        print(f"Não consegui abrir as anotações: {erro}")
        print("Corrija o arquivo ou renomeie-o para começar do zero.")
        sys.exit(1)

    print(f"{len(notas)} anotação(ões) carregada(s) de {ARQUIVO.name}.")
    while True:
        mostrar_menu()
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            nova = adicionar(
                notas, input("Texto: "), input("Tags (separe com vírgula): ")
            )
            if nova:
                salvar(ARQUIVO, notas)
                print(f"Anotação #{nova['id']} salva.")
        elif opcao == "2":
            listar(notas)
        elif opcao == "3":
            termo = input("Buscar: ")
            if not termo.strip():
                print("Digite uma palavra para buscar.")
            else:
                achadas = buscar(notas, termo)
                for nota in achadas:
                    mostrar(nota)
                print(f"{len(achadas)} encontrada(s).")
        elif opcao == "4":
            if remover(notas, input("Número (id) da anotação: ")):
                salvar(ARQUIVO, notas)
                print("Apagada.")
        elif opcao == "0":
            print("Até logo! Suas anotações estão salvas.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
