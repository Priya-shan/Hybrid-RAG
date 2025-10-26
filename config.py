import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    AWS_REGION = 'us-east-1'
    
    # S3 Vectors
    VECTOR_BUCKET = 'priya-hybrid-demo'
    VECTOR_INDEX = 'medical-papers-index'
    
    # Neptune 
    NEPTUNE_ENDPOINT = "localhost" # SSH Tunneled
    NEPTUNE_PORT = 8182
    
    # OpenAI
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    # Retrieval
    TOP_K = 5

