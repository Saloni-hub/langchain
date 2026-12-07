from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint;
from dotenv import load_dotenv;

load_dotenv()

# create llm 
llm = HuggingFaceEndpoint(
    repo_id="Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled",
    task="text-generation",
)
model = ChatHuggingFace(llm=llm)

reult = model.invoke("What is the capital of india?")
print(reult)

