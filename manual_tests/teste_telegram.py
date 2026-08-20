import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID") 

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

payload = {
    "chat_id": CHAT_ID,
    "text": "🔥 Teste do bot Radar Tech Ofertas! Se você está vendo essa mensagem, deu certo. 🚀"
}

response = requests.post(url, data=payload)

print("Status:", response.status_code)
print("Resposta:", response.json())