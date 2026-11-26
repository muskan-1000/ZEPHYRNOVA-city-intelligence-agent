from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnablePassthrough


# -----------------------------
# Groq Model
# -----------------------------

model = ChatGroq(
    model="openai/gpt-oss-120b"
)


# -----------------------------
# Output Parser
# -----------------------------

parser = StrOutputParser()


# -----------------------------
# Code Prompt
# -----------------------------

code_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a code generator."),
    ("human", "{topic}")
])


# -----------------------------
# Explanation Prompt
# -----------------------------

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant who explains code."),
    ("human", "Explain the following code in simple words:\n\n{code}")
])


# -----------------------------
# Runnable Chain
# -----------------------------

seq = (
    code_prompt
    | model
    | parser
    )

seq2=RunnableParallel({
    "code": RunnablePassthrough(),
    "explanation": explain_prompt|model|parser
})

chain=seq|seq2

result=chain.invoke({"topic": "Write a Python function to calculate the factorial of a number."})


print(result['code'])
print(result['explanation'])
