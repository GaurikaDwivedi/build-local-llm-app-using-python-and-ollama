from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_ollama import ChatOllama

raw_documents = TextLoader("/Users/gaurikadwivedi/Desktop/Build-local-llm-app-using-python-and-ollama/mediumblog.txt").load()
print("LOG1 :: ",raw_documents)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=20)
documents = text_splitter.split_documents(raw_documents)

print("LOG2 :: ",len(documents))

print("LOG3 :: ",documents[0])
print("LOG4 :: ",documents[1])


oembed = OllamaEmbeddings(base_url="http://localhost:11434", model="nomic-embed-text")

db = Chroma.from_documents(documents, embedding=oembed)

query = "what is Pinecone in machine learning?"
docs = db.similarity_search(query)
print("LOG5 :: ",len(docs))
print("LOG6 :: ",docs[3].page_content)



from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

template = """Answer the question based only on the following context:

{context}

Question: {question}
"""
prompt = ChatPromptTemplate.from_template(template)
model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

retriever = db.as_retriever()


def format_docs(docs):
    return "\n\n".join([d.page_content for d in docs])

chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | model
    | StrOutputParser()
)

response = chain.invoke("what is Pinecone in machine learning?")
print("LOG7 :: ", response)