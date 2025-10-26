from vector_store import S3VectorStore
from graph_store import NeptuneGraphStore
from typing import Dict, List
import re

class HybridRetriever:
    def __init__(self):
        self.vector_store = S3VectorStore()
        self.graph_store = NeptuneGraphStore()
    
    def search(self, query: str, hybrid: bool = True) -> Dict:
        """Hybrid search"""
        print(f"\n🔍 Searching: {query}")
        
        # Vector search (always runs)
        vector_results = self.vector_store.search(query)
        print(f"📊 Vector results: {len(vector_results)}")
        
        entities = []
        graph_results = []
        
        # --- MODIFICATION ---
        # Only run graph search if hybrid=True
        if hybrid:
            # Extract entities from query
            entities = self._extract_query_entities(query)
            
            # Graph search
            if len(entities) >= 2:
                graph_results = self.graph_store.find_relationships(entities)
                print(f"🔗 Graph paths: {len(graph_results)}")
        else:
            print("--- Graph search skipped (Vector-Only Mode) ---")
        
        return {
            'vector_results': vector_results,
            'graph_results': graph_results,
            'entities': entities
        }
    def _extract_query_entities(self, query: str) -> List[str]:
        """Extract entities from query"""
        entities = []
        query_lower = query.lower()
        
        # Simple keyword matching - ensure all keywords are lowercase
        keywords = ['metformin', 'lisinopril', 'atorvastatin', 
                   'diabetes', 'hypertension', 'apoe',
                   'cardiovascular disease']
        
        for keyword in keywords:
            if keyword in query_lower:
                entities.append(keyword)
        
        return entities