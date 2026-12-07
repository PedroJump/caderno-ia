"""Ler e gravar as anotações do Caderno num arquivo JSON."""

import json


class ArquivoCorrompidoError(Exception):
    """O arquivo existe, mas não contém um JSON válido."""


def carregar(caminho):
    """Devolve a lista de anotações. Se o arquivo ainda não existe, devolve []."""
    try:
        with caminho.open(encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as erro:
        raise ArquivoCorrompidoError(
            f"{caminho.name} não é um JSON válido (linha {erro.lineno}): {erro.msg}"
        ) from erro


def salvar(caminho, notas):
    """Grava a lista inteira no arquivo, em UTF-8 e com indentação legível."""
    with caminho.open("w", encoding="utf-8") as arquivo:
        json.dump(notas, arquivo, ensure_ascii=False, indent=2)
