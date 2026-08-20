from src.utils import normalizar_link
import json
import os

CAMINHO_ARQUIVO = "enviados.json"


def carregar_links_enviados() -> set[str]:
    if not os.path.exists(CAMINHO_ARQUIVO):
        return set()

    with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
        return set(dados)


def salvar_links_enviados(links: set[str]) -> None:
    links_normalizados = {normalizar_link(link) for link in links}
    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(list(links_normalizados), arquivo, ensure_ascii=False, indent=2)


def filtrar_novas(ofertas, links_enviados: set[str]):
    return [oferta for oferta in ofertas if normalizar_link(oferta.link) not in links_enviados]