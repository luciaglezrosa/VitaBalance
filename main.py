import os,json,logging
from pathlib import Path
from fastapi import FastAPI,HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel,Field
from dotenv import load_dotenv
ROOT=Path(__file__).resolve().parent
load_dotenv(ROOT/'.env')
app=FastAPI(title='VitaBalance conectado')
class Question(BaseModel):
    question:str=Field(min_length=1,max_length=2000)
    context:dict=Field(default_factory=dict)
    history:list[dict]=Field(default_factory=list,max_length=12)
@app.get('/')
def home(): return FileResponse(ROOT/'static/index.html')
@app.get('/api/status')
def status():
    key=os.getenv('GROQ_API_KEY','')
    return {'configured':bool(key and not key.startswith('gsk_tu_')),'indexed':(ROOT/'chroma_db'/'chroma.sqlite3').exists()}
@app.post('/api/chat')
async def chat(q:Question):
    status_now=status()
    if not status_now['configured']: raise HTTPException(503,'Configura GROQ_API_KEY en .env y reinicia el servidor.')
    if not status_now['indexed']: raise HTTPException(503,'Ejecuta python -m app.ingesta antes de utilizar el chat.')
    if len(json.dumps(q.context,ensure_ascii=False))>90000 or len(json.dumps(q.history))>25000: raise HTTPException(413,'Contexto demasiado largo.')
    try:
        from app.grafo import construir_grafo
        graph=await construir_grafo(q.context)
        result=await graph.ainvoke({'question':q.question,'history':q.history,'hallazgos':[],'trace':[]},config={'recursion_limit':24})
        return {'answer':result['answer'],'trace':result['trace']}
    except Exception as e:
        logging.getLogger(__name__).warning('Chat failed: %s',type(e).__name__)
        raise HTTPException(503,'No se pudo completar la consulta. Comprueba la clave, el modelo, MCP, Internet y los límites de Groq.') from None
