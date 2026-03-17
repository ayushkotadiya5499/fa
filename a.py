from langchain_core.prompts import PromptTemplate
from langchain_openai.chat_models import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv()


model=ChatOpenAI(model="gpt-4o-mini", temperature=0.8)

prompt=PromptTemplate(template="""
               
    give me answer of this question: {question} in less than 50 words.""",
    input_variables=["question"],
    validate_template=True)

parser=StrOutputParser()

chain=prompt | model | parser

result=chain.invoke({"question":"What is the capital of India?"})
print(result)