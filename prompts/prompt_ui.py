from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import load_prompt

load_dotenv()

model = ChatOpenAI(model="gpt-5.4-nano"); # paid version need token for it

st.header("Reasearch Tool")

paper_input = st.selectbox("select Research Paper Name",["select...",
 "Attention Is All You Need","BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding",
 "GPT-3: Language Models are Few-shot Learners","Diffusion Models Beat GANs on Image Synthesis","DALL·E: Creating Images from Text","CLIP: Connecting Text and Images","AlphaFold: Using AI for scientific discovery","NeRF: Representing Scenes as Neural Radiance Fields"
])

style_input = st.selectbox("select Summarization Style",["select...","Beginner-Friendly","Technical","Code-Oriented","Mathematical"])

length_input = st.selectbox("select Explanation Length",["select...","Short(1-2 paragraphs)","Medium(3-5 paragraphs)","Long(detailed explanation)"])

#load template

template = load_prompt("template.json")

# fill the placeholder

prompt = template.invoke({"paper_input": paper_input, "style_input": style_input, "length_input": length_input})






if st.button("Summarize"):
   result = model.invoke(prompt)
   st.write(result.content)