import os

# Disable ChromaDB telemetry (fixes the error)
os.environ["ANONYMIZED_TELEMETRY"] = "False"

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import ConversationalRetrievalChain
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.memory import ConversationBufferMemory
from chromadb.config import Settings

# Load environment variables
load_dotenv()

class RAGChatbot:
    def __init__(self):
        """Initialize the RAG Chatbot with Google Gemini"""
        self.api_key = os.getenv("GOOGLE_API_KEY")
        
        # Initialize Gemini LLM - CORRECT MODEL
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=self.api_key,
            temperature=0.3
        )
        
        # Initialize Embeddings - CORRECT MODEL
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/gemini-embedding-001",
            google_api_key=self.api_key
        )
        
        # Vector store (will be created when documents are added)
        self.vector_store = None
        
        # Conversation memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )
        
        # QA Chain
        self.qa_chain = None
        
    def load_documents(self, file_path: str):
        """Load documents from PDF or TXT file"""
        if file_path.endswith('.pdf'):
            loader = PyPDFLoader(file_path)
        elif file_path.endswith('.txt'):
            loader = TextLoader(file_path)
        else:
            raise ValueError("Supported formats: .pdf, .txt")
        
        documents = loader.load()
        return documents
    
    def process_documents(self, documents):
        """Split documents into chunks"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        chunks = text_splitter.split_documents(documents)
        return chunks
    
    def create_vector_store(self, chunks):
        """Create vector store from document chunks"""
        # Initialize ChromaDB with telemetry disabled
        client_settings = Settings(
            anonymized_telemetry=False,
            allow_reset=True
        )
        
        self.vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory="./chroma_db",
            client_settings=client_settings
        )
        return self.vector_store
    
    def setup_qa_chain(self):
        """Setup the QA chain with retrieval"""
        if not self.vector_store:
            raise ValueError("Vector store not initialized. Add documents first.")
        
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.vector_store.as_retriever(search_kwargs={"k": 3}),
            memory=self.memory,
            return_source_documents=True,
            verbose=False
        )
        return self.qa_chain
    
    def add_documents(self, file_path: str):
        """Complete pipeline: load, process, and store documents"""
        print(f"📄 Loading document: {file_path}")
        documents = self.load_documents(file_path)
        
        print(f"✂️ Splitting into chunks...")
        chunks = self.process_documents(documents)
        print(f"   Created {len(chunks)} chunks")
        
        if len(chunks) == 0:
            raise ValueError("Document is empty or too small to process. Please use a larger document.")
        
        print(f"🧠 Creating vector embeddings...")
        self.create_vector_store(chunks)
        
        print(f"⛓️ Setting up QA chain...")
        self.setup_qa_chain()
        
        print(f"✅ Ready! You can now ask questions about your document.")
        return len(chunks)
    
    def chat(self, question: str):
        """Ask a question and get answer from documents"""
        if not self.qa_chain:
            return {
                "answer": "Please add documents first using add_documents()",
                "sources": []
            }
        
        response = self.qa_chain.invoke({"question": question})
        
        # Extract source information
        sources = []
        for doc in response.get("source_documents", []):
            sources.append({
                "content": doc.page_content[:200] + "...",
                "page": doc.metadata.get("page", "N/A")
            })
        
        return {
            "answer": response["answer"],
            "sources": sources
        }
    
    def clear_memory(self):
        """Clear conversation history"""
        self.memory.clear()
        return "Conversation history cleared."


# Test the chatbot
if __name__ == "__main__":
    print("=" * 50)
    print("🤖 RAG Chatbot - Test Mode")
    print("=" * 50)
    
    chatbot = RAGChatbot()
    print("✅ Chatbot initialized successfully!")
    print("\nTo use: Add a PDF/TXT file, then ask questions.")