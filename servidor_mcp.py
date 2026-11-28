from fastmcp import FastMCP
from langchain_chroma import Chroma
from app.config import DB,COLLECTION,embeddings
from functools import lru_cache
server=FastMCP('vitabalance')
@lru_cache(maxsize=1)
def base():
    return Chroma(collection_name=COLLECTION,embedding_function=embeddings(),persist_directory=str(DB))
@server.tool
def buscar_guias(consulta:str,k:int=3)->str:
    """Busca recomendaciones educativas en las guías locales de actividad, nutrición y descanso. Devuelve fragmentos y fuentes."""
    docs=base().similarity_search(consulta,k=max(1,min(k,6)))
    return '\n\n'.join(f'[Fuente: {d.metadata["fuente"]}]\n{d.page_content}' for d in docs) or 'Sin resultados. Ejecuta python -m app.ingesta.'
if __name__=='__main__': server.run(transport='stdio',show_banner=False,log_level='WARNING')
