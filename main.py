# Importa a classe usada para conversar com o modelo da OpenAI via LangChain
from langchain_openai import ChatOpenAI

# Importa a classe que ajuda a montar prompts com variáveis
from langchain.prompts import PromptTemplate

# Importa o parser que transforma a resposta do modelo em texto puro
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if api_key is None:
    raise ValueError("A chave da API não foi definida no .env")

# Cria um template de prompt com uma variável chamada interesse
prompt_cidade = PromptTemplate(
    template = 
    '''
        Sugira uma cidade dado o meu interesse por {interesse}.
    ''',
    input_variables=["interesse"]
)

# Cria o modelo de chat que será usado para gerar a resposta
modelo = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.5,
    api_key=api_key
)

# Cria uma cadeia de execução:
# 1. monta o prompt
# 2. envia para o modelo
# 3. converte a resposta em texto puro
cadeia = prompt_cidade | modelo | StrOutputParser()

# Envia o prompt para o modelo e recebe a resposta
resposta = cadeia.invoke(
    {
        'interesse': 'praias'
    }
)

print(resposta)