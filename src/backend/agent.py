import os
import google.generativeai as genai
import config
from backend.rag_engine import RAGEngine
from backend.tools import MarketTools

class AgenticCoordinator:
    def __init__(self):
        # Dynamically fetch key from os.environ or config fallback
        api_key = os.environ.get("GOOGLE_API_KEY") or getattr(config, "GOOGLE_API_KEY", None)

        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(config.GEMINI_MODEL_NAME)
        else:
            self.model = None

        self.rag = RAGEngine()

    def route_and_solve(self, user_query: str, conversation_history: list = None) -> str:
        """Analyzes intent, requests structural database support, and builds LLM responses."""
        
        # If the model was cached as None initially, try to initialize it now with the active key in memory
        if not self.model:
            api_key = os.environ.get("GOOGLE_API_KEY") or getattr(config, "GOOGLE_API_KEY", None)
            if api_key:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel(config.GEMINI_MODEL_NAME)
            else:
                return "Error: GOOGLE_API_KEY is not configured in the environmental settings. Please configure your key to proceed."

        # Fetch RAG content from our verified FAISS index
        retrieved_context = self.rag.retrieve_context(user_query, k=5)
        
        # HYBRID INSTRUCTIONS: Allow fallback to general knowledge if custom data is missing
        system_instructions = (
            "You are an analytical software comparison agent named AppWise AI. "
            "Your task is to help users find, compare, and evaluate software tools.\n\n"
            "Follow these rules strictly:\n"
            "1. If the user's query refers to apps in our local verified database (Notion, Obsidian, Slack, Microsoft Teams), "
            "you MUST prioritize and rely strictly on the provided factual database facts and RAG context.\n"
            "2. If the user asks for tools or software categories that are NOT in our local verified database (such as specialized student AI assistants), "
            "DO NOT refuse to answer. Instead, clearly prefix your response by stating that these tools are outside your locally verified database, "
            "and then use your general pre-trained knowledge to provide a highly helpful, objective, and detailed recommendation list.\n"
            "3. Maintain an objective, professional, and helpful tone. Avoid hyperbole."
        )

        history_context = ""
        if conversation_history:
            history_context = "\n--- RECENT CONVERSATION HISTORY ---\n"
            for message in conversation_history[-4:]: # Limit sliding window
                history_context += f"{message['role'].capitalize()}: {message['content']}\n"

        prompt = (
            f"{system_instructions}\n"
            f"{history_context}\n"
            f"--- LOCAL VERIFIED DATA (PRIORITIZE THIS) ---\n"
            f"{retrieved_context}\n\n"
            f"--- USER REQUEST ---\n"
            f"{user_query}\n\n"
            f"Response:"
        )

        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"An processing error occurred with the AI agent: {str(e)}"