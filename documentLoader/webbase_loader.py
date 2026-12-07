from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()


model = ChatOpenAI(
    model="gpt-4o-mini",
)

url = 'https://www.flipkart.com/apple-macbook-air-m5-2026-m5-16-gb-512-gb-ssd-tahoe-mdh74hn-a/p/itm7780abdd2be7d?pid=COMHZQX4GXGGJHDY&lid=LSTCOMHZQX4GXGGJHDYEWXLB8&marketplace=FLIPKART&q=macbook+air+m5&store=6bo%2Fb5g&srno=s_1_2&otracker=AS_QueryStore_OrganicAutoSuggest_2_8_na_na_na&otracker1=AS_QueryStore_OrganicAutoSuggest_2_8_na_na_na&fm=organic&iid=81be82bd-fd28-4e9a-a50b-45adb202ec79.COMHZQX4GXGGJHDY.SEARCH&ppt=dynamic&ppn=Login%3ACategory_List&ssid=d20es76l5c0000001794375225458&qH=63d10def9d97a2d3&ov_redirect=true'

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)

parser = StrOutputParser()

loader = WebBaseLoader(url)



docs = loader.load()

# print(len(docs))

# print(docs[0].page_content)

chain = prompt | model | parser

print(chain.invoke({'question':'What is the prodcut that we are talking about? and what is the price?', 'text':docs[0].page_content}))