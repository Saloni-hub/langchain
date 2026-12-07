from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import Annotated,Optional,Literal
from pydantic import BaseModel, Field
load_dotenv()

# Initialize model
model = ChatOpenAI(
    model="gpt-4o-mini",
)


#schema
class Review(BaseModel):

    key_themses: list[str] = Field(description="Write down all the key themes discussed in the review in a list")
    summary:str = Field(description="A breif summary of the review")
    sentiment: Literal["pos","neg"] = Field(description="Return sentiment of the review either negative,positive")
    pros: Optional[list[str]] = Field(default=None,description="Write down all the pros on the list")
    cons: Optional[list[str]] = Field(default=None,description="Write down all the cons on the list")
    name: Optional[str] = Field(default=None,description="Write the name of the reviewer")
    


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

print(result.name)