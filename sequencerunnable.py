from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# Prompt
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple words."
)


# Groq model
model = ChatGroq(
    model="openai/gpt-oss-120b"
)


# Output parser
parser = StrOutputParser()


# Format prompt
formatted_prompt = prompt.format(
    topic="quantum computing"
)

chain=prompt | model | parser
# Get response
response = chain.invoke( "machine learning")



print(response)
