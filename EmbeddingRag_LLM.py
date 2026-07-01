from langchain.chat_models  import  init_chat_model
import os
import sys
from langchain_community.document_loaders import Docx2txtLoader
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import CharacterTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import OpenAIEmbeddings
from langchain_redis import RedisVectorStore
from loguru import logger
from dotenv import load_dotenv
load_dotenv()

llm_model = init_chat_model(
    model="gpt-4o",
    api_key=os.getenv("ChatGPT_KEY")
)

prompt_template = """
    Answer the question using only the provided text.
    If the answer is not in the text, reply:
    "Sorry, the provided text does not contain this information."
    
    Text:
    {context}
    
    Question:
    {question}
    
    Answer:
    """

prompt = PromptTemplate(
    template = prompt_template,
    input_variables = ["context", "question"]
)

embeddingsModel = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=os.getenv("ChatGPT_KEY")
)

loader = Docx2txtLoader("my_error_dataset.docx")
documents = loader.load()


text_spliter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0, length_function=len)
texts = text_spliter.split_documents(documents)


vector_store = RedisVectorStore.from_documents(
    documents=documents,
    embedding=embeddingsModel,
    redis_url="redis://localhost:6379",
    index_name="embeddings_doc",
)

retriever = vector_store.as_retriever(search_kwargs={"k":2})

rag_chain = (
        {
            "context": retriever,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm_model
)



print("=== RAG answer sys has been started（input 'q', 'quit' or 'exit' quit） ===")

while True:
    try:
        # Get user input and remove leading and trailing spaces
        question = input("\nInput your question: ").strip()

        # 1. Exit condition check
        if question.lower() in ['quit', 'exit', 'q']:
            print("quit the system")
            break

        # 2. Check empty input
        if not question:
            print("input cannot be empty")
            continue

        # 3. Calling the RAG chain
        responses = rag_chain.invoke(question)

        # 4. Output to both the console and logs (depending on your needs).
        print(f"\n{responses.content}")
        # logger.info(f"Question: {question} | Response: {responses.content}")

    except KeyboardInterrupt:
        # Handling cases where users force quit by pressing Ctrl+C.
        print("\nProcess interrupted by user")
        sys.exit(0)
    except Exception as e:
        # To prevent a single error from causing the entire loop to crash
        logger.error(f"running error: {e}")
        print(f"Sorry, an error occurred while processing this issue:{e}")
