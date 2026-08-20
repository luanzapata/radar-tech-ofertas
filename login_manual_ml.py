from playwright.sync_api import sync_playwright

ARQUIVO_SESSAO = "sessao_ml.json"


def fazer_login_manual():
    with sync_playwright() as p:
        navegador = p.chromium.launch(
            headless=False,
            channel="chrome",
            args=["--disable-blink-features=AutomationControlled"],
        )
        contexto = navegador.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
        )
        contexto.add_init_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )
        pagina = contexto.new_page()

        pagina.goto("https://www.mercadolivre.com.br/afiliados")

        print("=" * 60)
        print("Uma janela do navegador foi aberta.")
        print("Faça login normalmente na sua conta do Mercado Livre.")
        print("Depois de logar e conseguir ver o painel de afiliados,")
        print("volte aqui no terminal e aperte ENTER.")
        print("=" * 60)
        input("Pressione ENTER depois de logar com sucesso...")

        contexto.storage_state(path=ARQUIVO_SESSAO)
        print(f"\nSessão salva em '{ARQUIVO_SESSAO}'! Pode fechar o navegador.")

        navegador.close()


if __name__ == "__main__":
    fazer_login_manual()