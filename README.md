# 🔥📉🛒 Radar Tech Ofertas

Automação em Python que encontra as melhores promoções de tecnologia e eletrônicos no Mercado Livre, gera links de afiliado automaticamente e publica as ofertas em um grupo do Telegram — várias vezes ao dia, sem intervenção manual.

📲 **Entre no grupo:** [Radar Tech](https://t.me/+6KVJl0ix9uozY2Vh)

---

## 💡 Sobre o projeto

O Mercado Livre não oferece uma API pública para busca de ofertas nem para geração de links de afiliado. Este projeto contorna essas limitações combinando **web scraping** (para encontrar as ofertas) com **automação de navegador via Playwright** (para gerar os links de afiliado através do painel oficial, reaproveitando uma sessão de login salva).

### Fluxo da automação

1. **Busca** ofertas em múltiplas categorias de tecnologia (Celulares, Eletrônicos, Informática, Games)
2. **Filtra** duplicatas e seleciona as melhores ofertas por percentual de desconto
3. **Gera o link de afiliado** de cada produto automaticamente, via Playwright
4. **Envia** as ofertas para o grupo do Telegram, com foto, preço "de/por" e uma frase persuasiva por categoria
5. **Registra** o histórico de envios, para nunca repetir a mesma oferta
6. Repete esse ciclo automaticamente, 5x ao dia, via Agendador de Tarefas do Windows

---

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Requests** + **BeautifulSoup4** — coleta e parsing do HTML das páginas de ofertas
- **Playwright** — automação de navegador para geração de link de afiliado
- **python-dotenv** — gerenciamento seguro de credenciais
- **Telegram Bot API** — envio automatizado das mensagens
- **Agendador de Tarefas do Windows** — execução recorrente sem intervenção manual

---

## 📂 Estrutura do projeto

```
python-project/
├── src/
│   ├── mercado_livre/
│   │   ├── scraper_ml.py      # Busca e filtra ofertas
│   │   └── afiliado_ml.py     # Gera links de afiliado via Playwright
│   ├── telegram_bot/
│   │   └── sender.py          # Formata e envia mensagens ao Telegram
│   ├── storage/
│   │   └── historico.py       # Controle de ofertas já enviadas
│   └── utils.py                # Funções compartilhadas
├── main.py                     # Orquestra o fluxo completo
├── login_manual_ml.py          # Gera a sessão de login (rodar 1x)
└── requirements.txt
```

---

## ⚙️ Como rodar localmente

### 1. Clone o repositório e crie um ambiente virtual

```bash
git clone <url-do-repositorio>
cd python-project
python -m venv .venv
.venv\Scripts\activate
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
playwright install chromium
```

### 3. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```
TELEGRAM_TOKEN=seu_token_do_bot
TELEGRAM_CHAT_ID=id_do_seu_grupo
```

### 4. Gere a sessão de login do Mercado Livre (uma vez)

```bash
python login_manual_ml.py
```

Uma janela de navegador vai abrir — faça login manualmente na sua conta do Mercado Livre (com acesso ao Programa de Afiliados). A sessão fica salva localmente para reuso.

### 5. Rode a automação

```bash
python main.py
```

---

## 🔒 Segurança

- Credenciais do bot do Telegram ficam em `.env` (fora do controle de versão)
- A sessão do Mercado Livre é salva localmente e reaproveitada — a senha nunca é armazenada em nenhum arquivo do projeto
- Arquivos sensíveis (`.env`, `sessao_ml.json`, `enviados.json`) estão no `.gitignore`

---

## 🚧 Desafios técnicos e decisões de projeto

- **Sem API oficial de busca:** o endpoint público do Mercado Livre passou a retornar erro 403 para buscas — a solução foi fazer scraping direto das páginas de ofertas, com seletores CSS resistentes a pequenas mudanças de layout.
- **Sem API de afiliados:** não existe endpoint para gerar links de afiliado programaticamente — a solução foi automatizar o próprio painel via Playwright, reaproveitando uma sessão de login para evitar lidar com captcha a cada execução.
- **Detecção de bots:** o Mercado Livre bloqueia navegadores em modo headless na geração de link de afiliado — o script roda em modo visível (`headless=False`) para contornar essa limitação.
- **Deduplicação confiável:** URLs de produtos do Mercado Livre incluem parâmetros de rastreamento que mudam a cada carregamento de página; o projeto normaliza os links antes de compará-los, evitando duplicatas e falsos "produtos novos".

---

## 📌 Possíveis melhorias futuras

- Geração de frases personalizadas por produto via IA (atualmente usa frases pré-definidas por categoria)
- Hospedagem em nuvem, removendo a dependência do computador estar ligado
- Filtro por reputação do vendedor