from langchain_core.prompts import ChatPromptTemplate

# Prompt template with system and human messages
chat_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that gives a one-line definition of the word entered by user"), # system msg sets context
        ("human", "{user_input}"),
    ]
)

messages = chat_template.format_messages(user_input="Sesquipedalian")
print("LOG1 :: ", messages)


from langchain_ollama import ChatOllama

# Define the LLM model to which we will send the messages
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

ai_msg = llm.invoke(messages)
print("LOG2 :: ",ai_msg)


# Complete chain with output parser 
from langchain_core.output_parsers import StrOutputParser
chain = chat_template | llm | StrOutputParser()

response = chain.invoke({"user_input": "Onomatopoeia"})
print("LOG3 :: ", response)