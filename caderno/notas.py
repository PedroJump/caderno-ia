from datetime import datetime


def proximo_id(notas):
    maior = 0
    for nota in notas:
        maior = max(maior, nota["id"])
    return maior + 1


def adicionar(notas, texto, tags_digitadas):
    texto = texto.strip()
    if not texto:
        return None

    tags = set()
    for parte in tags_digitadas.split(","):
        parte = parte.strip().lower()
        if parte:
            tags.add(parte)

    nota = {
        "id": proximo_id(notas),
        "texto": texto,
        "tags": sorted(tags),
        "criada_em": datetime.now().isoformat(timespec="minutes"),
    }
    notas.append(nota)
    return nota


def buscar(notas, termo):
    termo = termo.strip().lower()
    if not termo:
        return []

    achadas = []
    for nota in notas:
        if termo in nota["texto"].lower() or termo in nota["tags"]:
            achadas.append(nota)
    return achadas


def remover(notas, id_digitado):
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
