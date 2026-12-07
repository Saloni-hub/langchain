from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import requests

load_dotenv()

# tool create

@tool
def multiply(a:int,b:int) -> int:
    """Given 2 numbers a and b this tool returns their product """
    return a*b

res = multiply.invoke({'a':4,'b':3})

# tool binding
llm = ChatOpenAI(model="gpt-5.4-nano")
llm_with_tools = llm.bind_tools([multiply])

# print(llm_with_tools.invoke('hi how are you')) # not calling tool because llm know not need to call tool for this

# print(llm_with_tools.invoke('multiply 3 to 5')) # call too witjh key name check tool_calls


query = HumanMessage('can you multiply 3 with 1000')
messages = [query]

result = llm_with_tools.invoke(messages)
messages.append(result)

tool_result = multiply.invoke(result.tool_calls[0])

messages.append(tool_result)

# print(messages) # contains all history ai message ,humamessgae,tool message

print(llm_with_tools.invoke(messages).content)
