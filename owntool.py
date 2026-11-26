from langchain.tools import tool

@tool#decorator for creating a tool
def get_greetings(name:str) -> str:#type hinting for input and output
    """
    generate a greeting message for a user
    """#docstring for the function
    return f"Hello, {name}! Welcome to AI world."

result=get_greetings.invoke({"name":"Muskan"})

print(result)

print(get_greetings.name)
print(get_greetings.description)
print(get_greetings.args)
