# VitaBalance — Tu bienestar, a tu ritmo

Plataforma de bienestar para adultos sanos con planificación de entrenamiento, menú semanal, descanso, agenda, seguimiento y un asistente multiagente conectado. Adaptación del manual **Agentes con LangChain y LangGraph, RAG con ChromaDB y MCP con FastMCP**, Leonardo Dulcetti, ICADE, noviembre de 2026, páginas 1–15.

## 1. Propuesta de valor y funcionalidades

La interfaz existente conserva sus secciones: perfil, entrenamiento personalizado con series y repeticiones, casa, nutrición interactiva, lista de compra, agenda, gimnasios, descanso, evolución y recomendaciones. El chatbot ya no usa respuestas preprogramadas. Los planes se generan con las reglas de la interfaz; el asistente los consulta y propone adaptaciones, no modifica automáticamente los datos.

## 2. Arquitectura

```mermaid
flowchart TD
 U[Web] --> API[FastAPI]
 API --> S[Supervisor LangGraph]
 S --> D[Documentalista LangChain]
 S --> E[Entrenamiento LangChain]
 S --> N[Nutrición LangChain]
 S --> R[Descanso LangChain]
 D --> M[FastMCP stdio]
 M --> C[ChromaDB]
 K[docs/*.md] --> I[Ingesta + FastEmbed]
 I --> C
 E --> T[Herramientas Python y contexto autorizado]
 N --> T
 R --> T
 D --> S
 E --> S
 N --> S
 R --> S
 S --> F[Respuesta final Groq]
 F --> U
```

El supervisor usa `with_structured_output(Decision)` para elegir especialistas. Los hallazgos y la traza se acumulan en el estado compartido. El límite de cuatro visitas evita ciclos infinitos. Cada especialista usa `create_agent` y herramientas. El documentalista obtiene su herramienta a través de `MultiServerMCPClient`, que lanza el proceso MCP por stdio. El LLM sintetiza los resultados; los nombres de nodos y llamadas a herramientas se muestran en la web.

## 3. RAG y MCP

`app/ingesta.py` divide los documentos de `docs/` en fragmentos de 500 caracteres con 50 de solape. FastEmbed calcula embeddings multilingües localmente y ChromaDB conserva los vectores. `buscar_guias` recupera fragmentos con identificación del documento. Los archivos contienen resúmenes educativos breves y enlaces de referencia, no copias completas ni una búsqueda web en directo. Reejecuta la ingesta después de editarlos. No indexa los datos personales.

## 4. Instalación (Windows, PowerShell)

Recomendado Python 3.11–3.13. Abre una terminal en la carpeta que contiene `main.py`.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Crea una clave en https://console.groq.com/keys y sustituye `gsk_tu_clave` en `.env`. No compartas la clave ni subas `.env` a GitHub. El modelo predeterminado es el indicado en el manual; si el proveedor lo retira o no está disponible para tu cuenta, cambia `MODELO` por un modelo Groq compatible con herramientas y salida estructurada.

```powershell
.\.venv\Scripts\python.exe -m app.ingesta
.\.venv\Scripts\python.exe probar_mcp.py
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Abre http://127.0.0.1:8000. No abras `static/index.html` directamente para utilizar el chatbot. La primera ingesta descarga el modelo de embeddings. Requiere Internet y una cuenta Groq; los límites y disponibilidad dependen del proveedor.

En macOS/Linux utiliza `python3 -m venv .venv`, `.venv/bin/python` y `cp .env.example .env`.

## 5. Demostración de clase

1. Crea un perfil de ejemplo o configura tu rutina y menú.
2. Marca la casilla de consentimiento de contexto en el chat, preferiblemente con datos ficticios.
3. Pregunta: «¿Qué menú tengo hoy y qué entrenamiento me toca? Contrástalo con tus guías».
4. Abre «Agentes y herramientas utilizados» y muestra la ruta realmente ejecutada.
5. Pregunta: «Calcula el volumen de 3 series de 10 repeticiones con 20 kg» (resultado esperado: 600 kg de volumen externo, no gasto energético).
6. Pregunta: «¿Qué dice la guía del sueño sobre las horas de descanso?» (debería aparecer `descanso.md` si se recupera ese documento).

Si falta la clave, la ingesta o falla la consulta, el chat muestra un error; no presenta una respuesta ficticia como si fuera del modelo.

## 6. API y privacidad

`GET /api/status` comprueba configuración local e índice; no prueba la conexión a Groq. `POST /api/chat` recibe `question`, `context` y `history`, devuelve `answer` y `trace`. El estado conversacional de la pestaña se conserva mientras está abierta. Los planes y registros siguen en el navegador. Al marcar la casilla, se envían al backend y al proveedor Groq los datos seleccionados (perfil, rutina, menú, agenda de hoy, registros recientes y cargas). Incluso sin casilla, los mensajes escritos se envían a Groq. No uses datos clínicos ni información de terceros. La aplicación es para ejecución local, sin autenticación ni seguridad de despliegue público.

## 7. Estructura

- `main.py`: API y frontend.
- `app/config.py`: modelo y embeddings.
- `app/ingesta.py`: fragmentación e indexación.
- `app/servidor_mcp.py`: búsqueda documental.
- `app/herramientas.py`: consultas de contexto y cálculo de volumen.
- `app/agentes.py`: agentes y cliente MCP.
- `app/grafo.py`: supervisor, rutas condicionales y síntesis.
- `docs/`: base de conocimiento inicial.
- `static/index.html`: interfaz completa.
- `probar_mcp.py`: prueba directa del servidor MCP.
- `tests/test_training.js`: matriz de pruebas del planificador.
- `README_funcionalidades.md`: documentación funcional de la versión anterior (su arquitectura de chat ha sido sustituida por la descrita aquí).

## 8. Validación y limitaciones

Se comprobó la sintaxis Python y JavaScript y se ejecutó con éxito la matriz previa del planificador. No se verificó la instalación de dependencias, la descarga de embeddings, la ejecución real del grafo, la conexión MCP ni la respuesta de Groq en este entorno: se requiere la configuración local indicada. Las versiones de dependencias siguen los rangos del manual, no son un lockfile verificado. No se ha publicado la aplicación. Las recomendaciones no sustituyen profesionales de salud, los menús no son dietas clínicas y los gimnasios son un catálogo inicial. No hay garantía de resultados físicos ni de exactitud del modelo. Los datos históricos se guardan localmente. No se realizan cambios automáticos en el plan mediante el chat.

## 9. Próximas mejoras

Evaluación sistemática de recuperación y enrutado con casos de prueba, validación profesional de contenidos, métricas de latencia y coste, confirmación explícita de cambios propuestos por agentes, autenticación y controles de privacidad antes de un despliegue público.
