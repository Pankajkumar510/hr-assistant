import os
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_ollama import OllamaEmbeddings
from langchain_groq import ChatGroq
from pypdf import PdfReader

log = logging.getLogger(__name__)


class PolicyAgent:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.db = None
        self.retriever = None
        self.chain = None
        self.available = False
        self._ensure_store()

    def _load_text(self):
        text = ""
        reader = PdfReader(self.pdf_path)
        for p in reader.pages:
            t = p.extract_text()
            if t:
                text += t + "\n"
        return text

    def _ensure_store(self):
        persist = os.path.join("vectorstore", "hr")

        # Make sure persistence directory exists
        os.makedirs(persist, exist_ok=True)

        # If PDF is missing, do not attempt to build embeddings; mark as unavailable
        if not os.path.exists(self.pdf_path):
            log.warning("Policy PDF not found at %s; PolicyAgent disabled until document is provided.", self.pdf_path)
            self.available = False
            return

        try:
            # Use Ollama for embeddings (free, local)
            emb = OllamaEmbeddings(model="nomic-embed-text")
            
            # If persisted embeddings exist, load them; otherwise create from PDF
            if os.path.exists(persist) and os.listdir(persist):
                self.db = Chroma(persist_directory=persist, embedding_function=emb)
            else:
                text = self._load_text()
                splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=200)
                docs = splitter.split_text(text)
                self.db = Chroma.from_texts(docs, emb, persist_directory=persist)

            self.retriever = self.db.as_retriever(search_kwargs={"k": 3})
            
            # Use Groq LLM (FREE & fast cloud API)
            llm = ChatGroq(
                model="llama-3.1-8b-instant",
                temperature=0,
                api_key=os.getenv("GROQ_API_KEY")
            )
            
            prompt = ChatPromptTemplate.from_template("""Answer the question based only on the following context:

{context}

Question: {question}

Answer:""")
            
            def format_docs(docs):
                return "\n\n".join(doc.page_content for doc in docs)
            
            self.chain = (
                {"context": self.retriever | format_docs, "question": RunnablePassthrough()}
                | prompt
                | llm
                | StrOutputParser()
            )
            
            self.available = True
            log.info("PolicyAgent initialized successfully with Groq.")
            
        except Exception as e:
            log.exception("Error initializing PolicyAgent: %s", e)
            self.available = False

    def answer_question(self, q: str):
        if not self.available or self.chain is None:
            if not os.path.exists(self.pdf_path):
                return ("Policy document not available. Please add the PDF to `data/Corporate_IT_HR_Manual.pdf`.", [])
            return ("PolicyAgent is not available. Make sure GROQ_API_KEY is set in .env file.", [])
        try:
            result = self.chain.invoke(q)
            return result, []
        except Exception as e:
            log.exception("Error running QA chain: %s", e)
            return (f"Error answering question: {str(e)}", [])
