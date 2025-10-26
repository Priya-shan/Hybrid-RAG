# import google.generativeai as genai
# from config import Config
# from hybrid_retriever import HybridRetriever

# class QueryEngine:
#     def __init__(self):
#         self.retriever = HybridRetriever()
#         genai.configure(api_key=Config.GEMINI_API_KEY)
#         self.model = genai.GenerativeModel('gemini-2.5-flash')
    
#     def answer(self, question: str, hybrid: bool = True) -> str:
#         """Answer question using hybrid RAG"""
        
#         results = self.retriever.search(question, hybrid=hybrid) 
        
#         # Build context (with safety checks)
#         context = "Documents:\n"
#         for r in results['vector_results'][:5]:
#             if r.get('text'):
#                 context += f"- {r['text']}\n"
        
#         if results.get('graph_results'):
#             context += "\nKnowledge Graph Connections:\n"
#             for g in results['graph_results'][:3]:
#                 if g.get('path'):
#                     context += f"- {g['path']}\n"
        
#         # --- FIX: A much more powerful prompt ---
#         # This prompt forces the LLM to explain the "why"
#         prompt = f"""You are a medical research assistant. Your task is to answer the user's question by synthesizing information from the provided context.

# Context:
# {context}

# Question: {question}

# ---
# INSTRUCTIONS:
# 1.  First, look at the "Knowledge Graph Connections". If they exist, they show the key relationships.
# 2.  Next, use the "Documents" to find out *what each step in that connection means*.
# 3.  Synthesize these pieces of information into a clear, step-by-step answer.
# 4.  If no graph connections exist, answer using only the documents.
# ---

# Answer:"""
        
#         try:
#             response = self.model.generate_content(prompt)
#             # Handle potential safety blocks
#             if not response.parts:
#                 return "Sorry, the response was blocked due to safety settings."
#             return response.text
#         except Exception as e:
#             print(f"Error generating content with Gemini: {e}")
#             return "Sorry, I encountered an error trying to generate an answer."


import google.generativeai as genai
from config import Config
from hybrid_retriever import HybridRetriever

class QueryEngine:
    def __init__(self):
        self.retriever = HybridRetriever()
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
    
    def answer(self, question: str, hybrid: bool = True) -> str:
        """Answer question using hybrid RAG (backward compatibility)"""
        result = self.answer_with_sources(question, hybrid)
        return result["answer"]
    
    def answer_with_sources(self, question: str, hybrid: bool = True) -> dict:
        """Answer question using hybrid RAG and return sources"""
        
        results = self.retriever.search(question, hybrid=hybrid) 
        
        # Build context (with safety checks)
        context = "Documents:\n"
        for r in results['vector_results'][:5]:
            if r.get('text'):
                context += f"- {r['text']}\n"
        
        if results.get('graph_results'):
            context += "\nKnowledge Graph Connections:\n"
            for g in results['graph_results'][:3]:
                if g.get('path'):
                    context += f"- {g['path']}\n"
        
        # --- FIX: A much more powerful prompt ---
        # This prompt forces the LLM to explain the "why"
        prompt = f"""You are a medical research assistant. Your task is to answer the user's question by synthesizing information from the provided context.

Context:
{context}

Question: {question}

---
INSTRUCTIONS:
1.  First, look at the "Knowledge Graph Connections". If they exist, they show the key relationships.
2.  Next, use the "Documents" to find out *what each step in that connection means*.
3.  Synthesize these pieces of information into a clear, step-by-step answer.
4.  If no graph connections exist, answer using only the documents.
---

Answer:"""
        
        try:
            response = self.model.generate_content(prompt)
            # Handle potential safety blocks
            if not response.parts:
                answer = "Sorry, the response was blocked due to safety settings."
            else:
                answer = response.text
        except Exception as e:
            print(f"Error generating content with Gemini: {e}")
            answer = "Sorry, I encountered an error trying to generate an answer."
        
        # Return answer with sources
        return {
            "answer": answer,
            "sources": {
                "vector_results": results['vector_results'][:5],
                "graph_results": results.get('graph_results', [])[:3],
                "entities": results.get('entities', [])
            }
        }