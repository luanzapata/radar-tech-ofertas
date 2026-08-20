"""
Scraper de ofertas do Mercado Livre - categoria Tecnologia/Eletrônicos.

Faz scraping da página pública de ofertas do ML e extrai:
título, preço, preço original, desconto, link, categoria e imagem.

Seletores confirmados via inspeção manual do HTML (ago/2026):
- Título: a.poly-component__title
- Imagem: img.poly-component__picture
- Preço:  span.andes-money-amount__fraction (dentro de span.andes-money-amount)
"""

import requests
from bs4 import BeautifulSoup
from dataclasses import dataclass
from src.utils import normalizar_link


@dataclass
class Oferta:
    titulo: str
    preco: str
    preco_original: str | None
    desconto: int | None
    link: str
    imagem: str | None
    categoria: str


URL_OFERTAS = "https://www.mercadolivre.com.br/ofertas"

CATEGORIAS_TECH = {
    "Celulares e Telefones": "MLB1051",
    "Eletrônicos, Áudio e Vídeo": "MLB1000",
    "Informática": "MLB1648",
    "Games": "MLB1144",
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "pt-BR,pt;q=0.9",
}

MAX_NIVEIS_SUBIDA = 10  # quantos elementos pai tentar subir até achar o card completo


def _achar_card_pai(titulo_tag):
    elemento = titulo_tag
    for _ in range(MAX_NIVEIS_SUBIDA):
        elemento = elemento.parent
        if elemento is None:
            return None
        tem_preco = elemento.select_one(".andes-money-amount__fraction")
        tem_imagem = elemento.select_one("img")
        if tem_preco and tem_imagem:
            return elemento
    return None


def _buscar_ofertas_categoria(codigo_categoria: str, nome_categoria: str) -> list[Oferta]:
    """
    Busca ofertas na página de ofertas do Mercado Livre.

    categoria: parâmetro opcional para filtrar (ex: "eletronicos", "informatica").
    """
    params = {"category": codigo_categoria}

    response = requests.get(URL_OFERTAS, headers=HEADERS, params=params, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    ofertas = []
    titulos = soup.select("a.poly-component__title")

    for titulo_tag in titulos:
        card = _achar_card_pai(titulo_tag)
        if card is None:
            continue

        preco_container = card.select_one(".poly-component__price")
        imagem_tag = card.select_one("img.poly-component__picture")

        preco_tag = None
        preco_original_tag = None
        desconto_tag = None

        if preco_container:
            preco_atual_div = preco_container.select_one(".poly-price__current")
            if preco_atual_div:
                preco_tag = preco_atual_div.select_one(".andes-money-amount__fraction")
                desconto_tag = preco_atual_div.select_one(".polylabel-pill")

            preco_original_tag = preco_container.select_one(
                ".andes-money-amount--previous .andes-money-amount__fraction"
            )

        desconto = None
        if desconto_tag:
            texto_desconto = desconto_tag.get_text(strip=True)
            numeros = "".join(c for c in texto_desconto if c.isdigit())
            if numeros:
                desconto = int(numeros)

        preco_original = preco_original_tag.get_text(strip=True) if preco_original_tag else None

        if len(ofertas) >= 3:
            break

        ofertas.append(
            Oferta(
                titulo=titulo_tag.get_text(strip=True),
                preco=preco_tag.get_text(strip=True) if preco_tag else "N/A",
                preco_original=preco_original,
                desconto=desconto,
                link=titulo_tag.get("href", ""),
                imagem=imagem_tag.get("src") if imagem_tag else None,
                categoria=nome_categoria,
            )
        )
            
    

    return ofertas

def buscar_ofertas_tech() -> list[Oferta]:
    todas_ofertas = []
    links_vistos = set()

    for nome_categoria, codigo in CATEGORIAS_TECH.items():
        print(f"Buscando categoria: {nome_categoria} ({codigo})...")
        ofertas = _buscar_ofertas_categoria(codigo, nome_categoria)

        for oferta in ofertas:
            link_normalizado = normalizar_link(oferta.link)
            if link_normalizado not in links_vistos:
                links_vistos.add(link_normalizado)
                todas_ofertas.append(oferta)

    return todas_ofertas


def filtrar_por_desconto(ofertas: list[Oferta], desconto_minimo: int = 40) -> list[Oferta]:
    return [oferta for oferta in ofertas if oferta.desconto and oferta.desconto >= desconto_minimo]

def top_ofertas_por_desconto(ofertas: list[Oferta], quantidade: int = 10) -> list[Oferta]:
    ofertas_com_desconto = [o for o in ofertas if o.desconto is not None]
    ofertas_ordenadas = sorted(ofertas_com_desconto, key=lambda o: o.desconto, reverse=True)
    return ofertas_ordenadas[:quantidade]

if __name__ == "__main__":
    ofertas = buscar_ofertas_tech()
    print(f"\nTotal bruto: {len(ofertas)} ofertas únicas de tecnologia.")

    melhores_ofertas = top_ofertas_por_desconto(ofertas, quantidade=10)
    print(f"Top {len(melhores_ofertas)} ofertas por desconto:\n")

    for o in melhores_ofertas:
        print(f"- {o.titulo[:60]}... | R$ {o.preco} | {o.desconto}% OFF | {o.link[:70]}...")