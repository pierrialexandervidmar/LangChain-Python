from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

numero_dias = 7
numero_crianças = 3
atividade = "praia"

prompt = f"Crie um roteiro de viagens para um período de {numero_dias} dias, para uma família com {numero_crianças} crianças, que busca atividades relacionadas a {atividade}"

modelo = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.5,
    api_key=api_key
)

resposta = modelo.invoke(prompt)
print(resposta.content)