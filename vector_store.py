import boto3
from sentence_transformers import SentenceTransformer
from config import Config
from typing import List, Dict

class S3VectorStore:
    def __init__(self):
        self.s3_vectors = boto3.client('s3vectors', region_name=Config.AWS_REGION)
        self.embedder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    
    def add_documents(self, documents: List[Dict]):
        """Add documents to S3 Vectors"""
        print("Adding documents to S3 Vectors...")
        
        for doc in documents:
            embedding = self.embedder.encode(doc['text']).tolist()
            
            self.s3_vectors.put_vectors(
                vectorBucketName=Config.VECTOR_BUCKET,
                indexName=Config.VECTOR_INDEX,
                vectors=[{
                    'key': doc['id'],
                    'data': {
                        'float32': embedding
                    },
                    'metadata': {
                        'text': doc['text'],
                        'title': doc['metadata']['title'],
                        'year': str(doc['metadata']['year'])
                    }
                }]
            )
            print(f"✅ Added {doc['id']}")
    
    def search(self, query: str, top_k: int = Config.TOP_K) -> List[Dict]:
        """Search vectors"""
        query_embedding = self.embedder.encode(query).tolist()
        vector_as_dict = {'float32': query_embedding}
        
        response = self.s3_vectors.query_vectors(
            vectorBucketName=Config.VECTOR_BUCKET,
            indexName=Config.VECTOR_INDEX,
            queryVector=vector_as_dict,
            topK=top_k,
            returnMetadata=True
        )

  
        results = []

        response_items = response.get('vectors', [])

        for item in response_items:
            metadata = item.get('metadata', {})
            
            results.append({
                'id': item.get('key'), # Use 'key' as seen in debug output
                'score': item.get('score', 0.0),
                'text': metadata.get('text'),
                'title': metadata.get('title')
            })
        
        return results