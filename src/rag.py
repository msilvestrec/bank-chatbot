from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_anthropic import ChatAnthropic
from langchain_voyageai import VoyageAIEmbeddings
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

def build_rag():
    loader = TextLoader('data/bank_info.txt')
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    embeddings = VoyageAIEmbeddings(
        voyage_api_key=os.getenv('VOYAGE_API_KEY'),
        model='voyage-3-lite'
    )
    vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory='chroma_db')

    retriever = vectorstore.as_retriever()

    llm = ChatAnthropic(model='claude-haiku-4-5-20251001', anthropic_api_key=os.getenv('ANTHROPIC_API_KEY'))

    prompt = ChatPromptTemplate.from_template("""
    Eres un asistente del banco. Responde la pregunta del cliente basándote únicamente en la siguiente información:

    {context}

    Pregunta: {question}
    """)

    rag = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag

if __name__ == '__main__':
    rag = build_rag()
    answer = rag.invoke('¿Cuáles son las comisiones de la cuenta básica?')
    print(answer)
