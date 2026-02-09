import json
from pathlib import Path
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

DATA_PATH = Path("app/data/schools.json")


class SchoolChatbot:
    def __init__(self):
        self.vectorstore = self._build_vectorstore()
        self.chain = self._build_chain()

    # 1️⃣ Load school data and create embeddings
    def _build_vectorstore(self):
        with open(DATA_PATH, "r") as f:
            schools = json.load(f)

        documents = []
        for school in schools:
            text = (
                f"School Name: {school['name']}\n"
                f"Location: {school['location']}\n"
                f"Type: {school['type']}\n"
                f"Curriculum: {school['curriculum']}\n"
                f"Boarding: {school['boarding']}\n"
                f"Fees: {school['fees_range']}\n"
                f"Description: {school['description']}"
            )
            documents.append(Document(page_content=text))

        embeddings = OpenAIEmbeddings()
        return FAISS.from_documents(documents, embeddings)

    # 2️⃣ Build RAG chain (Retriever → Prompt → LLM)
    def _build_chain(self):
        retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})

        prompt = ChatPromptTemplate.from_template(
            """
            You are a helpful assistant that answers questions about schools in Uganda.

            Use ONLY the information provided in the context.
            If the answer is not in the context, say:
            "I don't have information about that yet."

            Context:
            {context}

            Question:
            {question}
            """
        )

        llm = ChatOpenAI(temperature=0)

        return (
            {
                "context": retriever,
                "question": RunnablePassthrough(),
            }
            | prompt
            | llm
        )

    # 3️⃣ Public method used by FastAPI
    def ask(self, question: str) -> str:
        response = self.chain.invoke(question)
        return response.content
