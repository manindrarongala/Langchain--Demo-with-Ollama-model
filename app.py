import os
from dotenv import load_dotenv
from langchain_community.llms import ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
    
load_dotenv()
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_PROJECT"]=os.getenv("LANGCHAIN_PROJECT")

#prompt template
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpful AI assistant that helps given answer  based on the question asked"),
        ("user","{question}")

        
    ]
)

##streamlit apps
st.title("langchain Demo with gemma model")
text_input=st.text_input("Enter your question here")
#llm model
llm=ollama.Ollama(model="gemma:2b",temperature=0.9)

#output parser
output_parser=StrOutputParser()
chain=prompt | llm | output_parser

if text_input:
    response=st.write(chain.invoke({"question":text_input}))
    