from langchain_core.tools import tool

def crear_herramientas(contexto):
    @tool
    def consultar_entrenamiento()->dict:
        """Consulta el perfil, la rutina semanal y la sesión de hoy elegidos por el usuario en la aplicación."""
        return {k:contexto.get(k) for k in ['perfil','rutina','hoy','agenda_hoy']}
    @tool
    def consultar_menu()->dict:
        """Consulta los platos e ingredientes del menú real generado en el navegador y las preferencias alimentarias."""
        return {k:contexto.get(k) for k in ['nutricion','menu_hoy','menu_semana','hoy']}
    @tool
    def consultar_descanso_progreso()->dict:
        """Consulta la agenda y los registros recientes de sueño, actividades y cargas del usuario."""
        return {k:contexto.get(k) for k in ['agenda_hoy','historial','cargas','hoy','perfil']}
    @tool
    def calcular_volumen(series:int,repeticiones:int,carga_kg:float)->float:
        """Calcula el volumen externo de un ejercicio: series por repeticiones por carga en kg, sin estimar calorías."""
        if not 1<=series<=30 or not 1<=repeticiones<=100 or not 0<=carga_kg<=500: raise ValueError('Valores fuera de rango')
        return round(series*repeticiones*carga_kg,2)
    return {'entrenamiento':[consultar_entrenamiento,calcular_volumen], 'nutricion':[consultar_menu], 'descanso':[consultar_descanso_progreso]}
