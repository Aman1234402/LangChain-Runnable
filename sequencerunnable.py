from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq  
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# 1. Prompt Template
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple words"
)

# 2. Model (Using a popular, fast model on Groq like Llama 3)
model = ChatGroq(model="openai/gpt-oss-120b")

# 3. Output Parser
parser = StrOutputParser()

# Chain remains the same!
chain = prompt | model | parser

result = chain.invoke("Machine Learning")
print(result)