import operator,json
from typing import Annotated,Literal,TypedDict
from pydantic import BaseModel
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage,ToolMessage
from langgraph.graph import StateGraph,START,END
from app.config import model
from app.agentes import crear_especialistas,BASE
class Estado(TypedDict,total=False):
    question:str
    history:list[dict]
    siguiente:str
    tarea:str
    hallazgos:Annotated[list[str],operator.add]
    trace:Annotated[list[dict],operator.add]
    answer:str
class Decision(BaseModel):
    siguiente:Literal['documentalista','entrenamiento','nutricion','descanso','FIN']
    tarea:str
MAX_PASOS=4
async def construir_grafo(contexto,modelo=None):
    modelo=modelo or model()
    agents=await crear_especialistas(modelo,contexto)
    router=modelo.with_structured_output(Decision)
    def pregunta(s):
        return json.dumps({'pregunta':s['question'],'conversacion':s.get('history',[]),'hallazgos':s.get('hallazgos',[])},ensure_ascii=False)
    async def supervisor(s):
        if len(s.get('hallazgos',[]))>=MAX_PASOS: return {'siguiente':'FIN','tarea':''}
        d=await router.ainvoke([SystemMessage('Selecciona el siguiente especialista. documentalista busca guías RAG, entrenamiento consulta rutina, nutricion consulta menú, descanso consulta agenda y registros. Usa varios si hace falta. No repitas uno si ya aportó información suficiente. Consulta al menos un especialista antes de FIN. Decide FIN cuando haya evidencia suficiente.'),HumanMessage(pregunta(s))])
        if d.siguiente=='FIN' and not s.get('hallazgos'): d=Decision(siguiente='documentalista',tarea=s['question'])
        return {'siguiente':d.siguiente,'tarea':d.tarea,'trace':[{'nodo':'supervisor','destino':d.siguiente}]}
    def node(name,agent):
        async def run(s):
            result=await agent.ainvoke({'messages':[HumanMessage(pregunta(s)+'\nEncargo: '+s['tarea'])]},config={'recursion_limit':12})
            messages=result['messages'];tools=[{'herramienta':m.name} for m in messages if isinstance(m,ToolMessage)]
            evidence='\n'.join(str(m.content) for m in messages if isinstance(m,ToolMessage))[:18000]
            return {'hallazgos':[f'{name}: {messages[-1].content}\nResultados de herramientas: {evidence}'],'trace':[{'nodo':name,'herramientas':tools}]}
        return run
    async def responder(s):
        r=await modelo.ainvoke([SystemMessage(BASE+' Responde a la pregunta únicamente con los hallazgos y el contexto recuperado. Cita las fuentes que aparezcan. Distingue datos del usuario de recomendaciones generales. No afirmes que has cambiado la rutina o menú; solo propones cambios.'),HumanMessage(pregunta(s))])
        return {'answer':r.content if isinstance(r.content,str) else str(r.content),'trace':[{'nodo':'responder'}]}
    g=StateGraph(Estado);g.add_node('supervisor',supervisor);g.add_node('responder',responder);g.add_edge(START,'supervisor')
    for n,a in agents.items(): g.add_node(n,node(n,a));g.add_edge(n,'supervisor')
    g.add_conditional_edges('supervisor',lambda s:s['siguiente'],{**{n:n for n in agents},'FIN':'responder'});g.add_edge('responder',END)
    return g.compile()
