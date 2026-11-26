from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableLambda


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
short_prompt=ChatPromptTemplate.from_template(
  "Explain {topic} in 1-2 words."
)

detailed_prompt=ChatPromptTemplate.from_template(
  "Explain {topic} in detail.")

topic="machine learning"

chain=RunnableParallel({
    "short": RunnableLambda(lambda x:x['short'])|short_prompt|model|parser,
    "detailed": RunnableLambda(lambda x: x['detailed'])|detailed_prompt|model|parser
})

result=chain.invoke({"short": {"topic": "machine learning"}, "detailed": {"topic": "machine learning"}})
print(result['short'])
print(result['detailed'])
