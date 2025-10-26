from data import SAMPLE_DOCS
from vector_store import S3VectorStore
from graph_store import NeptuneGraphStore
from query_engine import QueryEngine

def setup():
    """Setup: Load data"""
    print("="*60)
    print("SETTING UP HYBRID RAG")
    print("="*60)
    vector_store = S3VectorStore()
    graph_store = NeptuneGraphStore()
    
    # Add documents
    print("--- Adding documents to Vector Store ---")
    vector_store.add_documents(SAMPLE_DOCS)
    
    # Build graph
    print("\n--- Building Knowledge Graph ---")
    graph_store.build_graph(SAMPLE_DOCS)
    
    print("\n✅ Setup complete!\n")

if __name__ == "__main__":
    setup() 