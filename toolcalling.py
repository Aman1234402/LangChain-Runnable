from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain.tools import tool

from rich import print

#1 creating a tool

@tool
def get_text_length(text: str)-> str:
    """Returns the number of character in a given text"""
    return len(text)

llm = ChatGroq(model="openai/gpt-oss-120b")

# tool binding
llm_with_tool = llm.bind_tools([get_text_length])

result = llm.invoke("hello")
result2 = llm_with_tool.invoke("hello ")

print(result)
print()
print()
print()
print()
print(result2)