import os
from pathlib import Path
from functools import lru_cache
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.embeddings import Embeddings
ROOT=Path(__file__).resolve().parents[1]
load_dotenv(ROOT/'.env')
DB=ROOT/'chroma_db'
DOCS=ROOT/'docs'
COLLECTION='vitabalance_guides'
class LocalEmbeddings(Embeddings):
    def __init__(self):
        from fastembed import TextEmbedding
        self.model=TextEmbedding('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
    def embed_documents(self,texts):
        return [v.tolist() for v in self.model.embed(texts)]
    def embed_query(self,text):
        return self.embed_documents([text])[0]
@lru_cache(maxsize=1)
def embeddings(): return LocalEmbeddings()
def model(): return init_chat_model(os.getenv('MODELO','groq:llama-3.3-70b-versatile'),temperature=0)
