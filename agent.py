import os
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_community.vectorstores import FAISS
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from qa_data import QA_PAIRS

class ThoughtfulAgent:
    def __init__(self, threshold=0.75, model_name="llama3"):
        self.threshold = threshold
        # Using Ollama for embeddings (ensure Ollama is running and model is pulled)
        self.embeddings = OllamaEmbeddings(model=model_name)
        
        # Initialize QA Vector Store
        self.qa_store = self._initialize_qa_store()
        
        # Initialize Fallback LLM using Ollama
        self.llm = ChatOllama(model=model_name, temperature=0)
        
        # System prompt for LLM
        template = """You are a helpful customer support agent for Thoughtful AI. Answer concisely and professionally.

Current conversation:
{history}
Human: {input}
AI:"""
        prompt = PromptTemplate(input_variables=["history", "input"], template=template)
        
        self.conversation = ConversationChain(
            llm=self.llm,
            memory=ConversationBufferMemory(),
            prompt=prompt,
            verbose=True
        )

    def _initialize_qa_store(self):
        # Prepare data for FAISS
        texts = [item["question"] for item in QA_PAIRS]
        metadatas = [{"answer": item["answer"]} for item in QA_PAIRS]
        
        # Create vector store
        # Note: FAISS will call the Ollama API to generate embeddings for the hardcoded Q&A
        vector_store = FAISS.from_texts(texts, self.embeddings, metadatas=metadatas)
        return vector_store

    def get_response(self, user_query):
        # 1. Similarity search against hardcoded QA
        # We use similarity_search_with_relevance_scores to get scores
        results = self.qa_store.similarity_search_with_relevance_scores(user_query, k=1)
        
        if results:
            doc, score = results[0]
            # Scores for FAISS with L2 distance can be high; 
            # with cosine similarity (if normalized), they range from 0 to 1.
            # OllamaEmbeddings uses cosine similarity by default in FAISS if normalized.
            if score >= self.threshold:
                return doc.metadata["answer"]
        
        # 2. Fallback to general LLM response
        return self.conversation.predict(input=user_query)

# Singleton instance - Defaulting to 'llama3' as a popular model
agent = ThoughtfulAgent(model_name="llama3")
