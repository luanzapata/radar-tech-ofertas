from playwright.sync_api import sync_playwright
 
ARQUIVO_SESSAO = "sessao_ml.json"
URL_GERADOR = "https://www.mercadolivre.com.br/afiliados/linkbuilder"
 
 
def gerar_link_afiliado(pagina, url_produto: str) -> str | None:
 
    pagina.goto(URL_GERADOR)
 
    campo_url = pagina.locator("#url-0")
    campo_url.fill(url_produto)
 
    botao_gerar = pagina.get_by_role("button", name="Gerar")
    botao_gerar.click()
 
    pagina.wait_for_selector("#textfield-copyLink-1", timeout=15000)
 
    opcao_link_curto = pagina.locator("#link-corto")
    opcao_link_curto.click()
 
    pagina.wait_for_timeout(1000)
 
    campo_resultado = pagina.locator("#textfield-copyLink-1")
    link_gerado = campo_resultado.input_value()
 
    return link_gerado if link_gerado else None
 
 
def gerar_links_para_ofertas(ofertas):
    resultados = {}
 
    with sync_playwright() as p:
        navegador = p.chromium.launch(headless=False, channel="chrome")
        contexto = navegador.new_context(storage_state=ARQUIVO_SESSAO)
        pagina = contexto.new_page()
 
        for oferta in ofertas:
            print(f"Gerando link de afiliado para: {oferta.titulo[:50]}...")
            try:
                link_afiliado = gerar_link_afiliado(pagina, oferta.link)
                if link_afiliado:
                    resultados[oferta.link] = link_afiliado
                    print(f"  OK: {link_afiliado}")
                else:
                    print("  Falhou: nenhum link retornado.")
            except Exception as e:
                print(f"  Erro ao gerar link: {e}")
 
        navegador.close()
 
    return resultados
 
 
if __name__ == "__main__":
    
    class OfertaFake:
        def __init__(self, titulo, link):
            self.titulo = titulo
            self.link = link
 
    ofertas_teste = [
        OfertaFake(
            "Produto de teste", 
            "https://www.mercadolivre.com.br/tablet-huawei-matepad-se-11-wifi-6128gb-tela-huawei-fullview-de-11-para-conforto-visual-superbateria-de-7700-mah-225w-camera-traseira-8-mp-camera-frontal-5-mp-cinza-nebula/p/MLB43534397"
        )
    ]
 
    resultado = gerar_links_para_ofertas(ofertas_teste)
    print("\nResultado final:", resultado)