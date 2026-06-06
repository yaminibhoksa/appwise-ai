import os
import json
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
import config

class RAGEngine:
    def __init__(self):
        # Initialize free, local SentenceTransformer embedding model
        self.embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)
        self.vector_store = None
        self._initialize_vector_store()

    def _initialize_vector_store(self):
        """Loads data from JSON and indexes it, or loads existing FAISS index."""
        # Ensure target directory structure is present
        os.makedirs(os.path.dirname(config.FAISS_INDEX_PATH), exist_ok=True)
        
        # Check if indexed database exists already
        if os.path.exists(os.path.join(config.FAISS_INDEX_PATH, "index.faiss")):
            try:
                self.vector_store = FAISS.load_local(
                    config.FAISS_INDEX_PATH, 
                    self.embeddings,
                    allow_dangerous_deserialization=True # Required for loading local pickle files
                )
                return
            except Exception:
                # Fallback to rebuild if load fails
                pass

        # Build database index from static source files
        self.rebuild_index()

    def rebuild_index(self):
        """Processes JSON source data and saves structured vector records."""
        if not os.path.exists(config.DATA_FILE_PATH):
            raise FileNotFoundError(f"Source metadata missing at: {config.DATA_FILE_PATH}")

        with open(config.DATA_FILE_PATH, "r") as f:
            apps = json.load(f)

        documents = []
        for app in apps:
            # 1. Index the base description
            desc_text = f"App: {app['name']}. Category: {app['category']}. Description: {app['description']}"
            documents.append(Document(
                page_content=desc_text, 
                metadata={"app_id": app["id"], "type": "description", "name": app["name"]}
            ))

            # 2. Index unique app pros & cons
            pros_cons_text = f"App: {app['name']}. Pros: {', '.join(app['pros'])}. Cons: {', '.join(app['cons'])}"
            documents.append(Document(
                page_content=pros_cons_text,
                metadata={"app_id": app["id"], "type": "pros_cons", "name": app["name"]}
            ))

            # 3. Index user reviews separately for granular retrieval
            for idx, review in enumerate(app["reviews"]):
                documents.append(Document(
                    page_content=f"User review for {app['name']}: {review}",
                    metadata={"app_id": app["id"], "type": "review", "review_index": idx, "name": app["name"]}
                ))

        self.vector_store = FAISS.from_documents(documents, self.embeddings)
        self.vector_store.save_local(config.FAISS_INDEX_PATH)

    def retrieve_context(self, query: str, k: int = 4) -> str:
        """Retrieves raw context texts matching the user query."""
        if not self.vector_store:
            return ""
        
        docs = self.vector_store.similarity_search(query, k=k)
        formatted_results = []
        for doc in docs:
            formatted_results.append(f"Source ({doc.metadata.get('name')} - {doc.metadata.get('type')}):\n{doc.page_content}")
        
        return "\n\n---\n\n".join(formatted_results)