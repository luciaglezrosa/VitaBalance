# VitaBalance
**Tu bienestar, a tu ritmo.** A Spanish-language wellness planning prototype for healthy adults aged 18–64.

## How it works
Open the homepage, choose Cómo funciona, try the example or enter your profile. Generate a mixed gym/home plan, mark sessions, browse a sample Mediterranean menu, estimate maintenance energy, review weekly schedules and sleep, and log habits. The Madrid gym directory links to official websites and map searches; it does not rank live availability or prices. Exercise illustrations are original schematic SVGs, not clinical technique demonstrations. Home workouts link to NHS videos.

## Architecture
Browser (HTML/CSS/JS, localStorage) → FastAPI `/api/chat` → LangGraph supervisor → LangChain specialist (training, nutrition, recovery or general) → answer. The deterministic browser planner works offline; the local chat uses rule-based replies. The remote chat sends only the question, not the profile, to the configured provider. It does not edit the plan. No RAG, live gym API or accounts are implemented.

## Run
Open `static/index.html` for the standalone demo. For optional model-backed chat, use Python 3.11+:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
# Copy .env.example to .env and enter GROQ_API_KEY
python -m uvicorn main:app --reload
```
Visit http://127.0.0.1:8000. Never commit `.env`. The model name is configurable; provider availability and quotas can change. API integration has not been tested with a real key.

## Features and limitations
- Profile: age, height, weight, physiological equation parameter, activity, experience, goal, days, home days, session duration, review horizon and sleep times.
- Training: conservative full-body template, simple rep ranges and session checklist; not professional coaching or an adaptive load prescription.
- Nutrition: example portions, maintenance estimate using Mifflin–St Jeor and rough activity multipliers, label-based kcal calculator. No automatic deficit/surplus or guaranteed weight outcomes; menu is not calorie-matched or allergy-filtered.
- Weekly calendar: fixed example meal and exercise times; sleep hours editable.
- Progress: local habit log and weekly checkboxes; reset/delete locally.
- Demo overwrites the local profile and completion checks; no account or cloud sync. Do not enter sensitive information into the chatbot.
- Not designed for minors, pregnancy, eating disorders, injuries or clinical nutrition. Seek qualified professional advice.

## Research sources
- WHO activity: https://www.who.int/europe/news-room/fact-sheets/item/physical-activity
- ACSM resistance training 2026: https://pubmed.ncbi.nlm.nih.gov/41843416/
- NHS Eatwell: https://www.nhs.uk/live-well/eat-well/food-guidelines-and-food-labels/the-eatwell-guide/
- NHS home videos: https://www.nhs.uk/better-health/get-active/home-workout-videos/
- CDC sleep: https://www.cdc.gov/sleep/about/
- Mifflin–St Jeor: https://pubmed.ncbi.nlm.nih.gov/2305711/
- COPLEF Madrid: https://coplefmadrid.com/regulacion-profesional/
- Basic-Fit and VivaGym official Madrid directories are linked in the app.

## Validation
Python syntax compilation and JavaScript syntax check. No live LLM, clinical validation or browser end-to-end test completed.

## Problem and value proposition

Workout, meal and recovery information is often fragmented. VitaBalance offers a Spanish-language entry point for healthy adults who want a practical weekly routine, with an explanatory onboarding section and a demonstration before entering personal information.

## Functional modules

| Module | User benefit | Implementation boundary |
|---|---|---|
| Cómo funciona | Understand the workflow | Built-in explanatory guide and example |
| Fitness profile | Set availability and goals | Local browser storage |
| Training | Gym/home weekly sessions | Conservative templates with sets and reps |
| Exercise library | Visual orientation | Original schematic drawings |
| Home workouts | Alternative activity | Links to NHS resources |
| Nutrition | Explore balanced meals | Example menu, not individualized prescription |
| Energy calculator | Understand maintenance estimates | Mifflin–St Jeor and approximate activity factors |
| Gym directory | Explore Madrid options | External official links, no live prices |
| Sleep and recovery | Organize daily habits | Editable sleep times |
| Progress | Record completed activities | Local checklist and habit log |
| Assistant | Ask general wellness questions | Optional model-backed chat |

## Example user journey

A healthy adult opens the demo, chooses three weekly sessions, allocates one home session and reviews the suggested exercises. They explore a Mediterranean-style example menu, inspect the energy estimate, set bedtime and wake time and mark completed sessions. The assistant can explain general training or recovery concepts but cannot see the locally stored profile or automatically edit the plan.

## Technical architecture

```mermaid
flowchart TD
 U[Browser] --> P[Local profile and planner]
 P --> L[localStorage]
 U --> F[FastAPI chat endpoint]
 F --> S[LangGraph supervisor]
 S --> T[Training specialist]
 S --> N[Nutrition specialist]
 S --> R[Recovery specialist]
 S --> G[General specialist]
 T --> A[Answer]
 N --> A
 R --> A
 G --> A
```

LangChain creates the specialists with separate system prompts; LangGraph uses a structured routing decision and conditional edges. The specialists currently have no external tools. The planner is deterministic browser JavaScript, not generated by the LLM. This separation makes the offline demonstration possible.

## Repository layout

```text
vitabalance/
├── app/graph.py
├── app/__init__.py
├── static/index.html
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## API reference

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Web interface |
| POST | /api/chat | JSON `question` (1–1000 characters); returns `answer` |

Missing credentials or unavailable assistant return HTTP 503. API documentation is available at `/docs` when FastAPI is running.

## Methodology and safety

The maintenance estimate uses weight, height, age and the selected physiological equation parameter; it is multiplied by an approximate activity factor. This is not a measurement of energy expenditure. The sample menu is not matched to the calculated estimate and does not account for allergies or clinical conditions. Exercise templates should be adapted to comfort, technique and recovery; the review horizon is not a promise of results. Consult qualified professionals when appropriate.

## Evaluation plan and roadmap

- Check profile boundaries, session counts, home/gym allocation and overnight sleep calculations.
- Ask qualified professionals to review exercise technique, nutrition content and scope of advice.
- Evaluate agent routing and responses to contraindications, unsafe requests and unavailable services.
- Add accessible exercise media, a verified trainer directory, clearer meal customization, secure accounts and consent-based storage.
- Consider retrieval from vetted guidance and professional review before introducing personalized dietary recommendations.

These are proposed next steps, not completed features or tests.

## GitHub publication

Create a separate empty repository and upload the extracted project files, including `README.md`, not just the ZIP. Keep `.env` private. The standalone HTML is a demo; deploying the full backend requires a Python hosting service and server-side secrets. No public deployment is included.


## Nutrition planner v2

The browser generates seven days of meal ideas from a local recipe catalogue. Four dietary patterns (omnivore, vegetarian, vegan, pescatarian), ingredient exclusions, optional snacks, household size, individual meal swaps and a downloadable grocery list are supported. Preferences persist in localStorage. Energy estimates are optional and illustrative; no calorie-target optimization or clinical diet is provided. Allergy filters cannot guarantee safety or exclude traces. The previous fixed menu is replaced.

Design references: [Eat This Much](https://www.eatthismuch.com/meal-planner/), [Mealime](https://support.mealime.com/article/151-getting-started-guide), [AESAN](https://www.aesan.gob.es/es/nutricion/recomendaciones-dieteticas), [NHS](https://www.nhs.uk/live-well/eat-well/how-to-eat-a-balanced-diet/the-vegan-diet/). These services are not integrated APIs.


## V3 — Personalized weekly training engine

The local JavaScript planner generates a seven-day schedule with training and recovery days. Inputs include goal, experience, session duration, weekly frequency, gym/home split and home equipment. The user may select specific weekdays after generation. Six goals are supported: wellness, muscle, strength, endurance, healthy habits, and lower-body emphasis. The engine alternates full-body or upper/lower sessions depending on experience and frequency, and includes aerobic sessions when appropriate. A conservative time budget accounts for sets, rest, warm-up, transitions and cooldown. Each session includes exercise illustrations, sets, repetitions, rest, technique cues, optional load tracking and completion. Home sessions link to NHS guided videos. Review intervals are checkpoints, not guaranteed outcomes. The planner is local and deterministic, not an LLM prescription. The existing LangGraph assistant remains independent and does not automatically receive the local profile. Nutrition and other v2 features are retained. Exercise drawings are schematic; the program is not clinically validated.

### Validation

Run `node tests/test_training.js` to check schedules, home-day allocation, equipment constraints and session time budgets across profiles.


## Version 4 — Connected weekly planner and progress

- Weekly agenda combines selected workout days, generated meals and editable sleep/activity times. It warns about conflicts rather than silently moving commitments. A conservative demo rule suggests recovery after less than six hours of recorded or planned sleep; this is not a clinical threshold.
- Daily check-ins are keyed by local calendar date and stored in browser localStorage. Weekly navigation, completion counts, mean recorded sleep, and JSON export are available. Training completion also feeds the current week's journal. Historical denominators are calculated using current plans, not immutable historical snapshots.
- Leaflet/OpenStreetMap map with three initial Madrid locations, approximate coordinates, official links, type filters, and selection. Internet is needed for tiles; address links remain available. No live prices or availability.
- Recommendations combine profile-independent public health guidance and simple sleep feedback: [WHO](https://www.who.int/es/news-room/fact-sheets/detail/physical-activity), [AESAN](https://www.aesan.gob.es/es/nutricion/recomendaciones-dieteticas), [CDC](https://www.cdc.gov/sleep/about/), [NHS](https://www.nhs.uk/better-health/get-active/home-workout-videos/), [Spanish Ministry of Health](https://estilosdevidasaludable.sanidad.gob.es/actividadFisica/actividad/recomendaciones/adultos/).
- Browser storage is not cloud synchronization; clearing browser data removes the journal. The backend agent integration is unchanged and does not automatically ingest the journal.
