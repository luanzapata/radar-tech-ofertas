import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

import random

FRASES_POR_CATEGORIA = {
    "Celulares e Telefones": [
        "PREÇO BOM DESSES NÃO É SEMPRE QUE APARECE 👀",
        "ESSE AQUI NÃO TEM ERRO",
        "QUEM SABE, SABE 😏",
        "TÁ ACESSÍVEL HEIN",
        "BOM E BARATO 💰",
        "MELHOR CUSTO-BENEFÍCIO DO MOMENTO",
        "CORRE QUE ESSE SOME RÁPIDO 🏃",
        "VALE MUITO A PENA ESSE AQUI 👇",
        "PREÇO CAMARADA NESSE 👀",
        "ACHADO DO DIA, SEM DÚVIDA 🔥",
    ],
    "Eletrônicos, Áudio e Vídeo": [
        "A QUALIDADE DESSE É ABSURDA PELO PREÇO 🔥",
        "ESSE AQUI NÃO TEM ERRO",
        "TÁ BEM EM CONTA ESSE 📉💰",
        "QUEM JÁ COMPROU RECOMENDA",
        "PREÇO BOM DESSES NÃO É SEMPRE 🏃",
        "BOM E BARATO, DIRETO AO PONTO",
        "VALE CADA CENTAVO ESSE AQUI 👇",
        "CORRE QUE A GALERA JÁ ACHOU 🏃",
        "ESSE TÁ COM UM PREÇO CAMARADA",
        "SIMPLESMENTE UM DOS MELHORES ACHADOS 👀",
    ],
    "Informática": [
        "CUSTO-BENEFÍCIO ABSURDO ESSE AQUI 👇",
        "PREÇO BOM DESSES É RARO 📉💰",
        "ESSE NÃO TEM ERRO",
        "TÁ BEM ACESSÍVEL HEIN 👀",
        "QUEM ENTENDE, APROVEITA 👀",
        "BOM E BARATO, SEM ENROLAÇÃO",
        "VALE MUITO A PENA PELO PREÇO",
        "ACHADO E TANTO ESSE AQUI 👇",
        "PREÇO CAMARADA NESSE",
        "CORRE QUE É BOM DEMAIS 🏃",
    ],
    "Games": [
        "ESSE AQUI NÃO TEM ERRO 👇",
        "PREÇO BOM DESSES É DIFÍCIL ACHAR",
        "QUEM É GAYMER SABE O VALOR DISSO 👀",
        "TÁ ACESSÍVEL PRA CARAMBA",
        "BOM E BARATO 😋",
        "ACHADO GAYMER DO DIA",
        "VALE MUITO ESSE AQUI 👇",
        "PREÇO CAMARADA NESSE",
        "CORRE QUE A GALERA GAYMER JÁ ACHOU",
        "CUSTO-BENEFÍCIO SEM IGUAL 🔥",
    ],
}

def enviar_oferta(oferta):
    frases = FRASES_POR_CATEGORIA.get(oferta.categoria, [])
    frase = random.choice(frases) if frases else ""

    texto = f"{frase}\n\n" if frase else ""
    texto += f"<b>{oferta.titulo}</b>\n\n"

    if oferta.preco_original:
        texto += f"De: <s>R$ {oferta.preco_original}</s>\n"

    texto += f"💰 Por: R$ {oferta.preco}"

    if oferta.desconto:
        texto += f" ({oferta.desconto}% OFF)"

    texto += f"\n\n🔗 {oferta.link}"

    if oferta.imagem:
        url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
        payload = {
            "chat_id": CHAT_ID,
            "photo": oferta.imagem,
            "caption": texto,
            "parse_mode": "HTML",
        }
    else:
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        payload = {
            "chat_id": CHAT_ID,
            "text": texto,
            "parse_mode": "HTML",
        }

    response = requests.post(url, data=payload)
    return response.status_code == 200


def enviar_ofertas(ofertas):
    enviadas = 0
    falhas = 0

    for oferta in ofertas:
        sucesso = enviar_oferta(oferta)
        if sucesso:
            enviadas += 1
            print(f"Enviada: {oferta.titulo[:50]}...")
        else:
            falhas += 1
            print(f"Falhou: {oferta.titulo[:50]}...")

        time.sleep(2)

    print(f"\nResumo: {enviadas} enviadas, {falhas} falharam.")