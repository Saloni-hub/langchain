from langchain_openai import ChatOpenAI;
from dotenv import load_dotenv;

load_dotenv();

model = ChatOpenAI(model="gpt-5.4-nano"); # paid version need token for it

result = model.invoke("What is the capital of india?");
print(result);
