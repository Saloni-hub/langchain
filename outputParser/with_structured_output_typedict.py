from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional,Literal

load_dotenv()

# Initialize model
model = ChatOpenAI(
    model="gpt-4o-mini",
)


#schema
class Review(TypedDict):
    key_themses:Annotated[list[str],"Write down all the key themes discussed in the review in a list"]
    summary:Annotated[str,"A breif summary of the review"]
    sentiment:Annotated[Literal["pos","neg"],"Return sentiment of the review either negative,positive"]
    pros:Annotated[Optional[list[str]],"Write down all the pros on the list"]
    cons:Annotated[Optional[list[str]],"Write down all the cons on the list"]
    name:Annotated[Optional[str],"Write the name of the reviewer"]


structured_model=model.with_structured_output(Review)

result = structured_model.invoke("""
The Samsung Galaxy S24 Ultra is a powerful premium smartphone offering excellent performance, an impressive 200MP camera, long battery life, and useful S-Pen functionality. However, its bulky design, pre-installed apps (bloatware), and high price are notable drawbacks.

Sentiment: Positive (with some concerns)

Pros:
 Powerful Snapdragon 8 Gen 3 processor.
 Excellent 200MP camera with impressive zoom and night photography.
 Longlasting 5000mAh battery with fast charging.
 Useful SPen integration for productivity and creativity.
Cons:
 Heavy and bulky, making onehanded use uncomfortable.
 Unnecessary preinstalled Samsung apps (bloatware).
 Expensive compared to competitors. 
 
 Review by saloni""")

print(result["name"])