from app.config import DOCS,DB,COLLECTION,embeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def indexar():
    docs=[Document(page_content=p.read_text(encoding='utf-8'),metadata={'fuente':p.name}) for p in sorted(DOCS.glob('*.md'))]
    parts=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50).split_documents(docs)
    if not parts: raise ValueError('No hay documentos')
    db=Chroma(collection_name=COLLECTION,embedding_function=embeddings(),persist_directory=str(DB))
    old=db.get()['ids']
    if old: db.delete(ids=old)
    db.add_documents(parts,ids=[f'{d.metadata["fuente"]}-{i}' for i,d in enumerate(parts)])
    return len(parts)
if __name__=='__main__': print(f'Fragmentos indexados: {indexar()}')
