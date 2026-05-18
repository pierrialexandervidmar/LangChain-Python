# Importa a classe usada para conversar com o modelo da OpenAI via LangChain
from langchain_openai import ChatOpenAI
# Importa a classe que ajuda a montar prompts com variáveis
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if api_key is None:
    raise ValueError("A chave da API não foi definida no .env")

numero_dias = 7
numero_criancas = 3
atividade = "praia"

# Cria um modelo de prompt com espaços reservados para receber valores depois
modelo_de_prompt = PromptTemplate(
    template = 
    '''
        Crie um roteiro de viagens de {dias} dias,
        para uma família com {numero_crianca} crianças,
        que gostam de {atividade}
    '''
)

# Preenche o template com os valores definidos nas variáveis
prompt = modelo_de_prompt.format(
    dias=numero_dias,
    numero_crianca=numero_criancas,
    atividade=atividade
)

print("Prompt: \n", prompt)

# Cria o modelo de chat que será usado para gerar a resposta
modelo = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.5,
    api_key=api_key
)

# Envia o prompt para o modelo e recebe a resposta
resposta = modelo.invoke(prompt)
print(resposta.content)