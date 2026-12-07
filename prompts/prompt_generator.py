from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
   template = """
   Please summarize the research paper titled "{paper_input}" with the following specifications:
   Explanation Style: "{style_input}"
   Explanation Length: "{length_input}"
   1 Mathematical Details:
       - Include relevant mathematical equations if persent in the paper.
       - Explain mathematical concepts using simple,intutive code snippets where applicable.
    2 Analogies
     - Use relatable analogies to simplify comples ideas.
     If certain information is not avilable in ther paper responde with: "Insufficant information avilable" instead of guessing
     Ensure the summary is clear,accurate,and aligned with the provided style and length.
""",
input_variables=["paper_input","style_input","length_input"],
# input_variables=["paper_input","style_input"],  # misisng one parameter check valiadte template 
validate_template=True
)

template.save("template.json")