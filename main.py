from src.mercado_livre.scraper_ml import buscar_ofertas_tech, top_ofertas_por_desconto
from src.mercado_livre.afiliado_ml import gerar_links_para_ofertas
from src.telegram_bot.sender import enviar_ofertas
from src.storage.historico import carregar_links_enviados, salvar_links_enviados, filtrar_novas


def main():
    print("Buscando ofertas de tecnologia...")
    ofertas = buscar_ofertas_tech()

    links_enviados = carregar_links_enviados()
    ofertas_novas = filtrar_novas(ofertas, links_enviados)
    print(f"{len(ofertas_novas)} ofertas novas (de {len(ofertas)} encontradas no total).")

    melhores = top_ofertas_por_desconto(ofertas_novas, quantidade=2)

    if not melhores:
        print("Nenhuma oferta nova para enviar dessa vez.")
        return

    print(f"\nGerando links de afiliado para {len(melhores)} ofertas...\n")
    links_afiliado = gerar_links_para_ofertas(melhores)

    links_originais = [oferta.link for oferta in melhores]

    for oferta in melhores:
        link_gerado = links_afiliado.get(oferta.link)
        if link_gerado and link_gerado.startswith("http"):
            oferta.link = link_gerado
        else:
            print(f"Aviso: não foi possível gerar link de afiliado para '{oferta.titulo[:40]}...', usando link original.")

    print(f"\nEnviando {len(melhores)} ofertas para o Telegram...\n")
    enviar_ofertas(melhores)

    for link_original in links_originais:
        links_enviados.add(link_original)
    salvar_links_enviados(links_enviados)

    print("\nHistórico atualizado.")


if __name__ == "__main__":
    main()