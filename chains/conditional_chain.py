from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch,RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field
from typing import Literal

load_dotenv()

model = ChatOpenAI(
    model="gpt-4o-mini",
)

parser = StrOutputParser()

# we need to structure prompt1 output we only need Posititve or Negative not anything elese text so we need pydantic

class Feedback(BaseModel):
    sentiment: Literal['positive','negative'] = Field(
        description='Give the sentiment of the Feedback'
    )
parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template='Classify the sentiment of the following feedback text into postive or negative \n {feedback} \n {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction':parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser2

prompt2 = PromptTemplate(
    template='Write an appropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template='Write an appropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

# use Runnablebranch for condition
branch_chain = RunnableBranch(
    (lambda x:x.sentiment == 'positive', prompt2 | model | parser),
    (lambda x:x.sentiment == 'negative', prompt3 | model | parser),
    RunnableLambda(lambda x: "could not find sentiment")
)


chain = classifier_chain | branch_chain

print(chain.invoke({'feedback': 'This is a best smartphone'})) #return output -> could not find sentiment

# result = chain.invoke({
#     'feedback':"The OnePlus 15 5G has completely changed how I use my phone. The 165Hz screen feels impossibly smooth for gaming and scrolling, and the battery genuinely lasts through a full day of heavy usage without needing a top-up. The camera takes crystal-clear shots day and night, and OxygenOS with its AI tools makes multitasking effortless. Easily one of the best smartphones I've ever owned!"
# })
# print(result)
chain.get_graph().print_ascii()