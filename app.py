"""Caderno de Estudos com IA, versão 0.2: anotações salvas em JSON."""
import os
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from armazenamento import ArquivoCorrompidoError, carregar, salvar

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


def proximo_id(notas):
    maior = 0
    for nota in notas:
        if nota["id"] > maior:
            maior = nota["id"]
    return maior + 1


def nova_anotacao(notas, texto, tags_digitadas):
    """Cria a anotação (um dicionário), põe na lista e devolve. None se vazia."""
    texto = texto.strip()
    if not texto:
        print("Anotação vazia não foi salva.")
        return None
    tags = set()  # conjunto: tags repetidas viram uma só
    for parte in tags_digitadas.split(","):
        parte = parte.strip().lower()
        if parte:
            tags.add(parte)
    nota = {
        "id": proximo_id(notas),
        "texto": texto,
        "tags": sorted(tags),  # JSON não conhece set: viramos lista ordenada
        "criada_em": datetime.now().isoformat(timespec="minutes"),
    }
    notas.append(nota)
    return nota


def mostrar(nota):
    tags = ", ".join(nota["tags"]) or "sem tags"
    print(f"#{nota['id']} [{nota['criada_em']}] {nota['texto']} ({tags})")


def listar(notas):
    if not notas:
        print("Nenhuma anotação ainda.")
    for nota in notas:
        mostrar(nota)


def buscar(notas, termo):
    termo = termo.strip().lower()
    if not termo:
        return []
    achadas = []
    for nota in notas:
        if termo in nota["texto"].lower() or termo in nota["tags"]:
            achadas.append(nota)
    return achadas


def apagar(notas, id_digitado):
    """Remove pelo id. Devolve True se apagou."""
    try:
        id_procurado = int(id_digitado)
    except ValueError:
        print(f"'{id_digitado}' não é um número.")
        return False
    for posicao, nota in enumerate(notas):
        if nota["id"] == id_procurado:
            notas.pop(posicao)
            return True
    print(f"Não existe anotação #{id_procurado}.")
    return False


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
            nova = nova_anotacao(notas, input("Texto: "), input("Tags (separe com vírgula): "))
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
            if apagar(notas, input("Número (id) da anotação: ")):
                salvar(ARQUIVO, notas)
                print("Apagada.")
        elif opcao == "0":
            print("Até logo! Suas anotações estão salvas.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()