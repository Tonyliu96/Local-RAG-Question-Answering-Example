# RAG Sample with LangChain, OpenAI and Redis

This is a local RAG (Retrieval-Augmented Generation) question-answering example project based on LangChain. The script reads a dataset of Word documents, writes the content to a Redis vector library, and uses an OpenAI model to retrieve and enhance the answers to the user's input questions.

## Function

- Read .docx documents as a knowledge base

- Generate text vectors using OpenAI Embeddings

- Store and retrieve vector data using Redis

- Build a RAG question-answering chain using LangChain

- Support interactive question asking via command line

- Prompt the user that the text does not contain relevant information when there is no answer in the knowledge base

## Project Structure

```text
.
├── EmbeddingRag_LLM.py       # RAG Question and Answer Main Program
├── my_error_dataset.docx     # Example Knowledge Base Documentation
└── README.md                 # Project Description Document
```

## Environmental requirements

- Python 3.10+
- Redis Server
- OpenAI API Key

## Install dependencies

It is recommended to create a virtual environment first:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the required Python packages：

```bash
pip install langchain langchain-community langchain-core langchain-openai langchain-redis langchain-text-splitters python-dotenv loguru docx2txt redis
```

## Configure environment variables

Create a `.env` file in the project root directory:

```env
ChatGPT_KEY=your_openai_api_key_here
```

The script will automatically load this environment variable via `python-dotenv`.

## Start Redis

If Redis is already installed locally, you can run:

```bash
redis-server
```

The default connection address is:
```text
redis://localhost:6379
```

## How to Use

Run the main program:

```bash
python EmbeddingRag_LLM.py
```

After starting, enter the following question in the command line:

```text
Input your question:
```

Enter any of the following commands to exit the program:：

```text
q
quit
exit
```

## Notes

The document path in the current script is an absolute path on the local machine:

```python
loader = Docx2txtLoader("my_error_dataset.docx")
```


Additionally, the script passes the following when creating the vector library: `documents`：

```python
vector_store = RedisVectorStore.from_documents(
    documents=documents,
    embedding=embeddingsModel,
    redis_url="redis://localhost:6379",
    index_name="embeddings_doc",
)
```

If you want to use the segmented text blocks, you can change `documents=documents` to:

```python
documents=texts
```

## Example Question

You can ask questions based on the content of `my_error_dataset.docx`, for example:


```
text D1089 and R1198 mean respectively?
```

The model will generate answers based solely on the retrieved document content.

## Technology Stack

- LangChain

- OpenAI GPT-4o

- OpenAI text-embedding-3-small

- Redis Vector Store

- Python dotenv

- Loguru


