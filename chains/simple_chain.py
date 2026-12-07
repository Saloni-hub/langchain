from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Step 1: Create prompt
prompt = PromptTemplate(
    template='Generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

# Step 2: Create LLM
model = ChatOpenAI(
    model="gpt-4o-mini",
)

# Step 3: Create output parser
parser = StrOutputParser()

# Step 4: Create chain
chain = prompt | model | parser

# Step 5: Execute chain
result = chain.invoke({'topic': 'cricket'})

print(result)

# Step 6: Visualize chain
# chain.get_graph().print_ascii()