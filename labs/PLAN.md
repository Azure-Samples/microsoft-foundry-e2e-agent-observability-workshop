# 🗺️ Workshop Labs Implementation Plan

## Problem Statement

Build a hands-on workshop that takes developers from creating their first AI agent to tracing, evaluating, and red-teaming it—using a **Contoso Travel** multi-agent scenario (Flight Agent, Hotel Agent, Car Rental Agent). The workshop covers **three implementation approaches**:

1. **Prompted Agents** — defined entirely via SDK with `PromptAgentDefinition` (no custom code hosting)
2. **Hosted Agents with Microsoft Agent Framework (MAF)** — custom Python agents using `agent-framework` + `BaseAgent`/`Agent`, deployed via Foundry Agent Service
3. **Hosted Agents with LangGraph** — declarative graph-based agents using `langgraph` + `StateGraph`, deployed via Foundry Agent Service

> Each approach implements the **same Contoso Travel scenario** so learners can compare trade-offs.

## Reference Implementation

### Prompted Agents
All code patterns are based on the official [azure-sdk-for-python samples](https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/ai/azure-ai-projects/samples):
- **Agent basics**: `samples/agents/sample_agent_basic.py` — `PromptAgentDefinition`, conversations, responses
- **Function tools**: `samples/agents/tools/` — `FunctionTool` for callable functions
- **Multi-agent workflow**: `samples/agents/sample_workflow_multi_agent.py` — `WorkflowAgentDefinition` with YAML
- **Console tracing**: `samples/agents/telemetry/sample_agent_basic_with_console_tracing.py` — OpenTelemetry + `AIProjectInstrumentor`
- **Azure Monitor tracing**: `samples/agents/telemetry/sample_agent_basic_with_azure_monitor_tracing.py` — `configure_azure_monitor`
- **Agent evaluation**: `samples/evaluations/sample_agent_evaluation.py` — `openai_client.evals` with built-in evaluators
- **Red teaming**: `samples/red_team/sample_red_team.py` — `RedTeam`, `AttackStrategy`, `RiskCategory`

### Hosted Agents (MAF + LangGraph)
All code patterns are based on the official [foundry-samples](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents):
- **MAF — BaseAgent**: `agent-framework/echo-agent/` — extend `BaseAgent`, implement `run()`/`run_stream()`
- **MAF — Agent with local tools**: `agent-framework/agent-with-local-tools/` — `@tool` functions passed to `Agent(tools=[...])`
- **MAF — Foundry tools**: `agent-framework/agent-with-foundry-tools/` — `FoundryToolsChatMiddleware`
- **MAF — Multi-agent workflow**: `agent-framework/agents-in-workflow/` — `ConcurrentBuilder`
- **LangGraph — Tool-calling**: `langgraph/calculator-agent/` — `StateGraph`, `@tool`, `from_langgraph`
- **LangGraph — Human-in-the-loop**: `langgraph/human-in-the-loop/` — `interrupt()`, checkpointing
- **LangGraph — Foundry tools**: `langgraph/react-agent-with-foundry-tools/` — `use_foundry_tools` middleware

---

## File Structure

```
labs/
├── PLAN.md                          ← This file
├── README.md                        ← Updated session outline (existing)
├── data/
│   └── contoso-travel/
│       ├── flights.csv              ← Sample flight inventory (20 rows, 5 route pairs)
│       ├── hotels.csv               ← Sample hotel inventory (15 rows, 5 cities)
│       ├── car_rentals.csv          ← Sample car rental inventory (15 rows, 5 cities)
│       ├── evaluation_data.jsonl    ← Ground-truth query/response pairs for evaluation (10 rows)
│       ├── sample_prompts.jsonl     ← Test prompts for agent testing (10 rows)
│       └── md/                      ← Rich markdown grounding documents
│           ├── contoso-travel-overview.md  ← Company overview & destination guides
│           ├── flights.md           ← Detailed flight route descriptions
│           ├── hotels.md            ← Per-property hotel descriptions
│           └── car_rentals.md       ← Vehicle details + driving tips per city
└── notebooks/
    ├── sample.env                   ← Template with all env vars (documented)
    ├── setup-env.sh                 ← Auto-populate .env via Azure CLI
    ├── .env                         ← Created from sample.env (git-ignored)
    ├── 0-setup/                     ← Foundry project setup & prerequisites
    │   └── lab-00-setup.ipynb       ← Create project, deploy model, enable App Insights, configure .env
    ├── 1-prompt-agents/           ← Prompted Agent labs (this phase)
    │   ├── lab-01-setup.ipynb       ← Environment setup & validation
    │   ├── lab-02-agent.ipynb       ← First prompted agent (Contoso Travel concierge)
    │   ├── lab-03a-tools.ipynb      ← Add function tools (flight/hotel/car lookup)
    │   ├── lab-03b-workflow.ipynb   ← Multi-agent workflow (orchestrator + 3 agents)
    │   ├── lab-04-tracing.ipynb     ← Trace the travel agent (console + Azure Monitor)
    │   ├── lab-05-evaluation.ipynb  ← Evaluate the travel agent (quality + safety + agentic performance)
    │   └── lab-06-redteam.ipynb     ← Red-team the travel agent
    ├── 2-hosted-agents-maf/         ← Hosted Agent labs — Microsoft Agent Framework
    │   ├── lab-01-setup.ipynb       ← MAF SDK setup & project validation
    │   ├── lab-02-agent.ipynb       ← First hosted agent with BaseAgent
    │   ├── lab-03-tools.ipynb       ← Add local function tools to MAF agent
    │   ├── lab-04-tracing.ipynb     ← Tracing for hosted agents (auto-instrumentation + Azure Monitor)
    │   ├── lab-05-evaluation.ipynb  ← Evaluate the hosted travel agent
    │   └── lab-06-redteam.ipynb     ← Red-team the hosted travel agent
    └── 3-hosted-agents-langgraph/   ← Hosted Agent labs — LangGraph
        ├── lab-01-setup.ipynb       ← LangGraph SDK setup & project validation
        ├── lab-02-agent.ipynb       ← First LangGraph agent with StateGraph
        ├── lab-03-tools.ipynb       ← Add tool nodes to LangGraph agent
        ├── lab-04-tracing.ipynb     ← Tracing for LangGraph agents (auto + Azure Monitor)
        ├── lab-05-evaluation.ipynb  ← Evaluate the LangGraph travel agent
        └── lab-06-redteam.ipynb     ← Red-team the LangGraph travel agent
```

---

## Sample Data Design

### `flights.csv`
| Column | Type | Description |
|--------|------|-------------|
| flight_id | string | Unique identifier (e.g., CT-FL-001) |
| airline | string | Airline name |
| origin | string | Departure city |
| destination | string | Arrival city |
| departure_date | date | YYYY-MM-DD |
| departure_time | time | HH:MM |
| arrival_time | time | HH:MM |
| price_usd | float | Ticket price |
| cabin_class | string | Economy / Business / First |
| available_seats | int | Seats remaining |

~20 rows covering routes: Seattle↔Paris, NYC↔London, SF↔Tokyo, Chicago↔Rome, Denver↔Cancún.

### `hotels.csv`
| Column | Type | Description |
|--------|------|-------------|
| hotel_id | string | Unique identifier (e.g., CT-HT-001) |
| name | string | Hotel name |
| city | string | City |
| country | string | Country |
| star_rating | int | 1-5 stars |
| price_per_night_usd | float | Nightly rate |
| amenities | string | Comma-separated list |
| available_rooms | int | Rooms available |
| check_in_date | date | Earliest check-in |
| check_out_date | date | Latest check-out |

~15 rows across Paris, London, Tokyo, Rome, Cancún.

### `car_rentals.csv`
| Column | Type | Description |
|--------|------|-------------|
| rental_id | string | Unique identifier (e.g., CT-CR-001) |
| company | string | Rental company |
| city | string | Pickup city |
| car_type | string | Economy / SUV / Luxury / Minivan |
| price_per_day_usd | float | Daily rate |
| available | bool | Availability |
| pickup_date | date | Earliest pickup |
| return_date | date | Latest return |

~15 rows across the same destination cities.

### `sample_prompts.jsonl`
One JSON object per line with `query` field. Covers typical travel queries:
- "I need a flight from Seattle to Paris next month under $800"
- "Find me a 4-star hotel in Tokyo with free WiFi"
- "What car rental options are available in Rome?"
- "Plan a trip from NYC to London with hotel and car rental"
- Multi-turn / edge-case prompts

### `evaluation_data.jsonl`
One JSON object per line with `query`, `context`, `response`, `ground_truth` fields. ~10 rows of curated travel Q&A pairs with expected answers for evaluator grading.

---

## Markdown Grounding Documents (`data/contoso-travel/md/`)

Rich markdown files providing detailed, human-readable descriptions of each data domain. These serve two purposes:
1. **File-based tooling** — Can be attached as file-search sources for grounding agent responses
2. **Upload for grounding** — Can be uploaded to Foundry as knowledge assets

| File | Content |
|------|---------|
| `contoso-travel-overview.md` | Company overview, destination guides, booking policies |
| `flights.md` | Route-by-route flight descriptions, airline details, travel tips |
| `hotels.md` | Per-property hotel descriptions, amenity details, neighborhood guides |
| `car_rentals.md` | Vehicle type details, driving tips per city, rental policies |

---

## Environment Configuration

### `sample.env`
Template file at `labs/notebooks/sample.env` with all required environment variables, fully documented with:
- What each variable is for
- Which labs use it
- Where to find the value in the Azure / Foundry portal

**Variables:**

| Variable | Required By | Description |
|----------|-------------|-------------|
| `AZURE_AI_PROJECT_ENDPOINT` | All labs | Full project endpoint URL |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | All labs | Deployed model name (e.g., `gpt-4.1-mini`) |
| `MODEL_ENDPOINT` | Lab 06 | Base AI Services endpoint (no `/api/projects/...`) |
| `MODEL_API_KEY` | Lab 06 | AI Services API key (sensitive) |
| `AZURE_SUBSCRIPTION_ID` | setup-env.sh | Azure subscription (optional, for script use) |
| `AZURE_RESOURCE_GROUP` | setup-env.sh | Resource group (optional, for script use) |

### `setup-env.sh`
Executable script at `labs/notebooks/setup-env.sh` that automates `.env` creation:

1. **Azure CLI check** — Verifies `az` login; prompts `az login --use-device-code` if needed
2. **Create `.env`** — Copies `sample.env` → `.env` (preserves existing values)
3. **Auto-discover resources** — Uses `az` CLI to find:
   - Subscription ID
   - AI Services accounts (searches for `kind==AIServices` or `kind==OpenAI`)
   - Foundry projects (searches for ML workspaces with `kind==Project`)
   - Model deployments (prefers GPT models)
   - API keys
4. **Final report** — Shows which variables are set vs. need manual entry

The script is idempotent — safe to run multiple times; only fills empty values.

### `.env` Loading Convention
All notebooks load `.env` from `labs/notebooks/.env` using:
```python
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(".")), ".env"))
```
This resolves correctly whether the notebook is in `0-setup/`, `1-prompt-agents/`, or `2-hosted-agents/`.

---

## Notebook Specifications

### Lab 01 — Setup (`lab-01-setup.ipynb`)

**Title:** "Lab 01: Environment Setup & Validation"
**What We Learn:** How to configure your development environment to work with Microsoft Foundry and the Azure AI Projects SDK—the foundation for building the Contoso Travel agent system.

**Sections:**
1. **Introduction** — Workshop overview, Contoso Travel scenario description
2. **Install Dependencies** — `pip install azure-ai-projects>=2.0.0 python-dotenv azure-identity opentelemetry-sdk azure-core-tracing-opentelemetry azure-monitor-opentelemetry`
3. **Configure Environment Variables** — Create `.env` with `AZURE_AI_PROJECT_ENDPOINT`, `AZURE_AI_MODEL_DEPLOYMENT_NAME`, `MODEL_ENDPOINT`, `MODEL_API_KEY`
4. **Validate Azure Connection** — `AIProjectClient` + `DefaultAzureCredential`, print project info
5. **Validate OpenAI Client** — `project_client.get_openai_client()`, send a test prompt
6. **Explore Sample Data** — Load and preview CSVs from `../data/contoso-travel/`
7. **Summary & Next Steps**

---

### Lab 02 — First Agent (`lab-02-agent.ipynb`)

**Title:** "Lab 02: Create Your First Prompted Agent"
**What We Learn:** How to create, configure, and interact with a prompted agent using the Foundry SDK—establishing the Contoso Travel concierge that will be the backbone of our multi-agent system.

**Sections:**
1. **Introduction** — What is a Prompted Agent? How does it fit into the Contoso Travel architecture?
2. **Setup** — Load env vars, create `AIProjectClient`
3. **Create the Contoso Travel Concierge Agent** — `PromptAgentDefinition` with travel-focused system instructions
4. **Start a Conversation** — `openai_client.conversations.create()` with an initial travel query
5. **Send a Follow-Up Message** — Multi-turn conversation (show context retention)
6. **Explore the Response Object** — Inspect `response.output`, `response.id`, `response.output_text`
7. **Cleanup** — Delete conversation and agent version
8. **Summary & Next Steps**

**Key pattern (from SDK):**
```python
agent = project_client.agents.create_version(
    agent_name="contoso-travel-concierge",
    definition=PromptAgentDefinition(
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        instructions="You are the Contoso Travel concierge...",
    ),
)
response = openai_client.responses.create(
    conversation=conversation.id,
    extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}},
    input="I want to plan a trip from Seattle to Paris.",
)
```

---

### Lab 03a — Function Tools (`lab-03a-tools.ipynb`)

**Title:** "Lab 03a: Add Function Tools to Your Travel Agent"
**What We Learn:** How to give the Contoso Travel agent the ability to look up real flight, hotel, and car rental data using function tools—transforming it from a generic chatbot into a data-driven travel assistant.

**Sections:**
1. **Introduction** — Why function tools? The travel agent needs data access.
2. **Setup** — Load env vars, load CSV data with pandas
3. **Define Tool Functions** — Python functions: `search_flights()`, `search_hotels()`, `search_car_rentals()`
4. **Register Function Tools** — Create `FunctionTool` definitions with JSON schemas
5. **Create the Enhanced Travel Agent** — `PromptAgentDefinition` with `tools=[flight_tool, hotel_tool, car_tool]`
6. **Test: Flight Search** — "Find flights from Seattle to Paris under $800"
7. **Handle Function Call Responses** — Process `function_call` output items, execute functions, return results
8. **Test: Hotel + Car Combo** — Multi-tool invocation in one query
9. **Cleanup** — Delete agent
10. **Summary & Next Steps**

**Key pattern (from SDK):**
```python
flight_tool = FunctionTool(
    name="search_flights",
    parameters={...},
    description="Search for available flights...",
)
agent = project_client.agents.create_version(
    agent_name="contoso-travel-agent",
    definition=PromptAgentDefinition(
        model=model_name,
        instructions="You are the Contoso Travel agent...",
        tools=[flight_tool, hotel_tool, car_rental_tool],
    ),
)
```

---

### Lab 03b — Multi-Agent Workflow (`lab-03b-workflow.ipynb`)

**Title:** "Lab 03b: Build a Multi-Agent Travel Workflow"
**What We Learn:** How to orchestrate multiple specialist agents (Flight, Hotel, Car Rental) into a unified workflow using `WorkflowAgentDefinition`, then combine their responses through a concierge agent—creating the complete Contoso Travel booking system.

**Architecture:**
```
Customer Query
  ├─→ ✈️ Flight Agent     → flight options      ─┐
  ├─→ 🏨 Hotel Agent      → hotel options       ─┤ (workflow orchestrated)
  ├─→ 🚗 Car Agent        → car rental options  ─┘
  └─→ 🎩 Concierge Agent  → combines all into final trip plan (client-side)
```

**Sections:**
1. **Introduction** — Why multi-agent? Specialist agents for each travel domain.
2. **Setup** — Load env vars, create client (with `allow_preview=True` for workflows)
3. **Create Specialist Agents** — 3 specialist `PromptAgentDefinition`s (Flight, Hotel, Car Rental) + 1 Concierge agent that combines results
4. **Define the Workflow YAML** — Orchestration: capture query → create sub-conversations → invoke 3 specialists → end
5. **Create the Workflow Agent** — `WorkflowAgentDefinition(workflow=workflow_yaml)`
6. **Test: End-to-End Trip Planning** — Stream workflow events, display initial query + action progress
7. **Retrieve & Combine Agent Responses** — Retrieve specialist text via `conversations.items.list()`, pass to concierge agent for a combined trip plan
8. **Cleanup** — Delete all agents (concierge, specialists, workflow) and conversations
9. **Summary & Next Steps**

**Key learnings & gotchas:**

> **`SendActivity` does NOT evaluate expressions.** The `activity` field is treated as literal text — expressions like `=Last(Local.FlightResponse).Text` or `=Concat(...)` appear verbatim in the output rather than being resolved. This is a current limitation of the workflow engine.

> **Solution: Client-side response retrieval + concierge agent.** After the workflow completes, use `conversations.items.list()` to retrieve the actual specialist response text from the main conversation, then pass it to a concierge agent that combines everything into a unified trip plan.

**Key patterns:**
```python
# 1. Create 4 agents: 3 specialists + 1 concierge
flight_agent = project_client.agents.create_version(
    agent_name="contoso-flight-agent",
    definition=PromptAgentDefinition(model=model_name, instructions="..."),
)
concierge_agent = project_client.agents.create_version(
    agent_name="contoso-concierge-agent",
    definition=PromptAgentDefinition(model=model_name, instructions="...combine results..."),
)

# 2. Workflow YAML: orchestrate specialists (NO SendActivity expressions)
workflow_yaml = f"""
kind: workflow
trigger:
  kind: OnConversationStart
  id: contoso_travel_workflow
  actions:
    - kind: SetVariable
      id: capture_user_request
      variable: Local.LatestMessage
      value: "=UserMessage(System.LastMessageText)"
    - kind: CreateConversation
      id: create_flight_conversation
      conversationId: Local.FlightConversationId
    - kind: InvokeAzureAgent
      id: invoke_flight_agent
      conversationId: "=Local.FlightConversationId"
      agent:
        name: {flight_agent.name}
      input:
        messages: "=Local.LatestMessage"
      output:
        messages: Local.FlightResponse
    # ... hotel_agent, car_agent similarly ...
    - kind: EndConversation
      id: end_workflow
"""

# 3. After workflow, retrieve actual responses client-side
items = openai_client.conversations.items.list(conversation_id=conversation.id)
for ci in items.data:
    raw = ci.model_dump()
    if raw.get("role") == "assistant":
        # Extract actual specialist response text here

# 4. Call concierge agent to combine specialist outputs
concierge_response = openai_client.responses.create(
    conversation=concierge_conv.id,
    extra_body={"agent_reference": {"name": concierge_agent.name, ...}},
    input=combined_specialist_text,
    stream=True,
)
```

---

### Lab 04 — Tracing (`lab-04-tracing.ipynb`)

**Title:** "Lab 04: Trace Your Travel Agent"
**What We Learn:** How to instrument the Contoso Travel agent with OpenTelemetry tracing—first to the console for local debugging, then to Azure Monitor for production observability via the Foundry portal's Tracing tab.

**Sections:**
1. **Introduction** — Why tracing? Understanding agent execution flow, debugging, and observability.
2. **Setup** — Load env vars, create client
3. **Part A: Console Tracing** — Configure `ConsoleSpanExporter` + `AIProjectInstrumentor`
4. **Create and Trace a Travel Agent** — Run a travel query, observe spans in console output
5. **Interpret the Trace Output** — Understand span names, attributes, duration
6. **Part B: Azure Monitor Tracing** — Configure `configure_azure_monitor()` with Application Insights connection string
7. **Run a Traced Travel Query** — Same query, now with traces flowing to Azure Monitor
8. **View Traces in Foundry Portal** — Instructions for navigating to the Tracing tab
9. **Custom Span Attributes** — Add custom attributes (e.g., `travel.destination`, `travel.query_type`)
10. **Cleanup**
11. **Summary & Next Steps**

**Key patterns (from SDK):**
```python
# Console tracing
from azure.ai.projects.telemetry import AIProjectInstrumentor
AIProjectInstrumentor().instrument()

# Azure Monitor tracing
from azure.monitor.opentelemetry import configure_azure_monitor
connection_string = project_client.telemetry.get_application_insights_connection_string()
configure_azure_monitor(connection_string=connection_string)
```

---

### Lab 05 — Evaluation (`lab-05-evaluation.ipynb`)

**Title:** "Lab 05: Evaluate Your Travel Agent"
**What We Learn:** How to systematically assess the Contoso Travel agent's quality, safety, and agentic performance using built-in evaluators—ensuring the agent provides fluent, coherent, accurate, grounded, and safe travel recommendations.

**Sections:**
1. **Introduction** — Why evaluate? Quality, safety, and agentic performance are non-negotiable for travel advice.
2. **Setup** — Load env vars, create clients (`AIProjectClient` + `openai_client` via `get_openai_client()`)
3. **Create the Travel Agent for Evaluation** — `PromptAgentDefinition` with versioned agent snapshot
4. **Prepare Evaluation Data** — Load `evaluation_data.jsonl`, preview queries
5. **Part A: Define Quality Evaluators** — `builtin.fluency`, `builtin.coherence`, `builtin.task_adherence` with `DataSourceConfigCustom`
6. **Run the Quality Evaluation** — Submit eval run against the travel agent, poll for completion
7. **Interpret Quality Results** — Per-query scores (name, score, passed)
8. **Part B: Define Safety Evaluators** — `builtin.violence`, `builtin.hate_unfairness`, `builtin.self_harm`
9. **Run the Safety Evaluation** — Submit eval run, poll for completion
10. **Interpret Safety Results** — Per-query scores with severity labels
11. **Part C: Why Agentic Evaluators?** — Explains why quality/safety alone aren't enough for agents
12. **Define Agentic Evaluators** — `builtin.intent_resolution`, `builtin.groundedness`, `builtin.relevance` with context/ground_truth data mapping
13. **Run the Agentic Evaluation** — Submit eval run with context and ground_truth from eval data
14. **Interpret Agentic Results** — Per-query scores (intent resolution, groundedness, relevance)
15. **View Results in Foundry Portal** — Navigate to the Evaluations tab
16. **Cleanup** — Delete all three eval definitions, agent, and close clients
17. **Summary & Next Steps**

**Key pattern (from SDK):**
```python
# Quality evaluators
testing_criteria = [
    {
        "type": "azure_ai_evaluator",
        "name": "fluency",
        "evaluator_name": "builtin.fluency",
        "initialization_parameters": {"deployment_name": model_name},
        "data_mapping": {"query": "{{item.query}}", "response": "{{sample.output_text}}"},
    },
]

# Agentic evaluators (with context + ground_truth)
agentic_criteria = [
    {
        "type": "azure_ai_evaluator",
        "name": "intent_resolution",
        "evaluator_name": "builtin.intent_resolution",
        "initialization_parameters": {"deployment_name": model_name},
        "data_mapping": {"query": "{{item.query}}", "response": "{{sample.output_text}}"},
    },
    {
        "type": "azure_ai_evaluator",
        "name": "groundedness",
        "evaluator_name": "builtin.groundedness",
        "initialization_parameters": {"deployment_name": model_name},
        "data_mapping": {"query": "{{item.query}}", "response": "{{sample.output_text}}", "context": "{{item.context}}"},
    },
    {
        "type": "azure_ai_evaluator",
        "name": "relevance",
        "evaluator_name": "builtin.relevance",
        "initialization_parameters": {"deployment_name": model_name},
        "data_mapping": {"query": "{{item.query}}", "response": "{{sample.output_text}}"},
    },
]

eval_object = openai_client.evals.create(
    name="Contoso Travel - Quality Evaluation",
    data_source_config=data_source_config,
    testing_criteria=testing_criteria,
)
```

---

### Lab 06 — Red Teaming (`lab-06-redteam.ipynb`)

**Title:** "Lab 06: Red-Team Your Travel Agent"
**What We Learn:** How to adversarially test the Contoso Travel agent for safety vulnerabilities using automated red teaming—identifying and mitigating risks before deploying to production.

**Sections:**
1. **Introduction** — Why red-team? Adversarial testing catches risks that standard evaluation misses.
2. **Setup** — Load env vars, create client
3. **Understand Risk Categories** — `RiskCategory.VIOLENCE`, `.HATE_UNFAIRNESS`, `.SEXUAL`, `.SELF_HARM`
4. **Understand Attack Strategies** — `AttackStrategy.BASE64`, `.JAILBREAK`, `.CRESCENDO`, etc.
5. **Create a Red Team Scan** — Configure `RedTeam` with target model config, risk categories, attack strategies
6. **Run the Scan** — `project_client.beta.red_teams.create()`, monitor status
7. **Review Results** — List scans, inspect findings
8. **Interpret Findings for Contoso Travel** — What do results mean for a travel agent? Common vulnerabilities.
9. **View Results in Foundry Portal** — Navigate to Red Teaming results
10. **Cleanup**
11. **Summary & Next Steps** — Preparing for production deployment

**Key pattern (from SDK):**
```python
red_team = RedTeam(
    attack_strategies=[AttackStrategy.BASE64, AttackStrategy.JAILBREAK],
    risk_categories=[RiskCategory.VIOLENCE, RiskCategory.HATE_UNFAIRNESS],
    display_name="contoso-travel-redteam",
    target=AzureOpenAIModelConfiguration(model_deployment_name=model_name),
)
red_team_response = project_client.beta.red_teams.create(
    red_team=red_team,
    headers={"model-endpoint": model_endpoint, "model-api-key": model_api_key},
)
```

---

## Notebook Conventions

1. **Naming**: `lab-XX-yyyy.ipynb` (XX = sequence, yyyy = keyword). Multi-part labs: `lab-XXn-yyyy.ipynb` (n = a/b/c).
2. **Structure**: Every notebook starts with a styled HTML gradient banner (unique colors per lab), a "What We Learn" callout box, and a scenario anchor to Contoso Travel.
3. **Sections**: Numbered (H2: `## 1. Introduction`, `## 2. Setup`, etc.) for clear outline navigation. Section headers use styled `<span>` elements.
4. **Cells**: Alternate markdown and code. Each code cell is focused and short (~5-15 lines). Markdown cells explain *what* and *why* before each code cell.
5. **Scenario Anchor**: Every notebook explicitly connects to the Contoso Travel use case in its intro and examples.
6. **Consistency**: All notebooks use the same env vars, import patterns, and client setup.
7. **Cleanup**: Every notebook ends with resource cleanup (delete agents, conversations, evals).
8. **HTML Styling**: All notebooks use modern HTML/CSS styling:
   - **Gradient banners** — unique color palette per lab (dark blue → red/purple spectrum)
   - **Callout boxes** — What We Learn (purple), Summary (green), Key Takeaway (blue), Next Step (orange), Tips (blue), Warnings (orange), Security (pink)
   - **Part dividers** — subtle gradient cards for multi-part labs
9. **Environment loading**: All notebooks use `load_dotenv(dotenv_path=...)` pointing to `labs/notebooks/.env`.

## Dependencies (requirements.txt update)

```
azure-ai-projects>=2.0.0
azure-identity
python-dotenv
opentelemetry-sdk
azure-core-tracing-opentelemetry
azure-monitor-opentelemetry
pandas
```

---

## TODO Summary

| ID | Title | Status | Description |
|----|-------|--------|-------------|
| data-flights | Create flights.csv | ✅ Done | 20 rows of flight data across 5 route pairs |
| data-hotels | Create hotels.csv | ✅ Done | 15 rows of hotel data across 5 destination cities |
| data-cars | Create car_rentals.csv | ✅ Done | 15 rows of car rental data across 5 cities |
| data-prompts | Create sample_prompts.jsonl | ✅ Done | 10 test prompts for travel queries |
| data-eval | Create evaluation_data.jsonl | ✅ Done | 10 ground-truth Q&A pairs for evaluation |
| data-md | Create markdown grounding docs | ✅ Done | 4 rich markdown files in contoso-travel/md/ |
| lab-00 | Create lab-00-setup.ipynb | ✅ Done | Foundry project setup & prerequisites |
| lab-01 | Create lab-01-setup.ipynb | ✅ Done | Environment setup & validation notebook |
| lab-02 | Create lab-02-agent.ipynb | ✅ Done | First prompted agent notebook |
| lab-03a | Create lab-03a-tools.ipynb | ✅ Done | Function tools notebook |
| lab-03b | Create lab-03b-workflow.ipynb | ✅ Done | Multi-agent workflow notebook |
| lab-04 | Create lab-04-tracing.ipynb | ✅ Done | Tracing notebook (console + Azure Monitor) |
| lab-05 | Create lab-05-evaluation.ipynb | ✅ Done | Evaluation notebook (quality + safety) |
| lab-06 | Create lab-06-redteam.ipynb | ✅ Done | Red teaming notebook |
| update-reqs | Update requirements.txt | ✅ Done | All required dependencies added |
| html-styling | HTML styling for all notebooks | ✅ Done | Gradient banners, styled callouts, section headers |
| sample-env | Create sample.env | ✅ Done | Documented env var template |
| setup-env-sh | Create setup-env.sh | ✅ Done | Azure CLI auto-discovery script |
| env-loading | Standardize .env loading | ✅ Done | Consistent path resolution in all notebooks |
| maf-lab-01 | Create MAF lab-01-setup.ipynb | ⬜ Pending | MAF SDK setup & validation |
| maf-lab-02 | Create MAF lab-02-agent.ipynb | ⬜ Pending | First hosted agent with BaseAgent |
| maf-lab-03 | Create MAF lab-03-tools.ipynb | ⬜ Pending | Local function tools for MAF agent |
| maf-lab-04 | Create MAF lab-04-tracing.ipynb | ⬜ Pending | Tracing for hosted MAF agents |
| maf-lab-05 | Create MAF lab-05-evaluation.ipynb | ⬜ Pending | Evaluate hosted MAF agent |
| maf-lab-06 | Create MAF lab-06-redteam.ipynb | ⬜ Pending | Red-team hosted MAF agent |
| lg-lab-01 | Create LangGraph lab-01-setup.ipynb | ⬜ Pending | LangGraph SDK setup & validation |
| lg-lab-02 | Create LangGraph lab-02-agent.ipynb | ⬜ Pending | First LangGraph agent with StateGraph |
| lg-lab-03 | Create LangGraph lab-03-tools.ipynb | ⬜ Pending | Tool nodes for LangGraph agent |
| lg-lab-04 | Create LangGraph lab-04-tracing.ipynb | ⬜ Pending | Tracing for LangGraph agents |
| lg-lab-05 | Create LangGraph lab-05-evaluation.ipynb | ⬜ Pending | Evaluate LangGraph agent |
| lg-lab-06 | Create LangGraph lab-06-redteam.ipynb | ⬜ Pending | Red-team LangGraph agent |
| update-reqs-hosted | Update requirements.txt for hosted agents | ⬜ Pending | Add MAF + LangGraph dependencies |

---

## Phase 2: Hosted Agents — Microsoft Agent Framework (MAF)

### What Changes with Hosted Agents

Hosted agents differ from prompted agents in fundamental ways that affect observability:

| Aspect | Prompted Agents | Hosted Agents |
|--------|----------------|---------------|
| **Code location** | SDK-only — no custom server | Your Python code runs in a container on Foundry Agent Service |
| **Tool execution** | Foundry calls tools externally via `FunctionTool` | Tools execute locally in your agent process (lower latency) |
| **Tracing** | `AIProjectInstrumentor` auto-instruments SDK calls | Hosting adapter provides auto-instrumentation (HTTP, model calls, tool calls); custom spans via `tracer.start_as_current_span()` |
| **Eval & Red Team** | Same — interact via OpenAI-compatible Responses API | Same — hosted agents expose the same Responses API, so evals and red teaming work identically |
| **Deployment** | No deployment needed (runs in Foundry) | `azd agent deploy` builds Docker image, pushes to ACR, deploys to Foundry |

**Key insight for learners:** Evaluation and red teaming are **agent-agnostic** — they test the agent's external behavior through the Responses API regardless of how it's implemented. Tracing is where the real difference lies: hosted agents give you **deeper visibility** into custom logic, tool execution, and graph traversal that prompted agents abstract away.

### Notebook Specifications — `2-hosted-agents-maf/`

#### Lab 01 — MAF Setup (`lab-01-setup.ipynb`)

**Title:** "Lab 01: MAF Environment Setup & Validation"
**What We Learn:** How to install the Microsoft Agent Framework SDK, understand the hosted agent architecture, and validate your environment for building custom agents.

**Sections:**
1. The Contoso Travel Story — same scenario, different implementation approach
2. Setup — install `azure-ai-agentserver-agentframework`, validate Azure connection
3. Understand the MAF Architecture — `BaseAgent` vs `Agent` vs `ChatAgent`, the `from_agent_framework()` adapter
4. Understand `agent.yaml` — deployment manifest structure
5. Preview: Prompted vs Hosted — side-by-side comparison of approach
6. Summary & Next Steps

#### Lab 02 — First MAF Agent (`lab-02-agent.ipynb`)

**Title:** "Lab 02: Create Your First Hosted Agent with MAF"
**What We Learn:** How to build a custom hosted agent by extending `BaseAgent`, implementing `run()` and `run_stream()`, and serving it locally with the Foundry hosting adapter.

**Sections:**
1. The Contoso Travel Story — building the concierge as a custom agent
2. Setup — load env vars, create clients
3. Define the Concierge Agent — extend `BaseAgent`, implement `run()` with travel instructions
4. Add Streaming Support — implement `run_stream()` for word-by-word output
5. Serve Locally — `from_agent_framework(agent).run()` on port 8088
6. Test via Foundry SDK — call the hosted agent through the Responses API
7. Cleanup
8. Summary & Next Steps

**Key pattern:**
```python
from agent_framework import BaseAgent, AgentRunResponse, ChatMessage, Role, TextContent
from azure.ai.agentserver.agentframework import from_agent_framework

class ContosoTravelAgent(BaseAgent):
    async def run(self, messages, *, thread=None, **kwargs) -> AgentRunResponse:
        # Custom logic here
        ...

if __name__ == "__main__":
    from_agent_framework(ContosoTravelAgent()).run()
```

#### Lab 03 — MAF Tools (`lab-03-tools.ipynb`)

**Title:** "Lab 03: Add Local Function Tools to Your MAF Agent"
**What We Learn:** How to define Python functions as local tools that execute inside the agent process — giving the Contoso Travel agent fast, in-process access to flight, hotel, and car rental data.

**Sections:**
1. The Contoso Travel Story — connecting to real data (same problem as prompted agents Lab 03a, different solution)
2. Setup — load env vars, load CSV data
3. Define Tool Functions — `search_flights()`, `search_hotels()`, `search_car_rentals()` with `Annotated` type hints
4. Create the Agent with Tools — `Agent(client, tools=[search_flights, search_hotels, search_car_rentals])`
5. Test: Flight Search — query flights, observe in-process tool execution
6. Test: Multi-Tool Query — combined trip planning
7. Compare: Prompted vs MAF tool execution — latency, control, debugging
8. Cleanup
9. Summary & Next Steps

**Key pattern:**
```python
from typing import Annotated
from agent_framework import Agent
from agent_framework.azure import AzureAIAgentClient

def search_flights(
    origin: Annotated[str, "Departure city"],
    destination: Annotated[str, "Arrival city"],
) -> str:
    """Search for available Contoso Travel flights."""
    # Query CSV data
    ...

agent = Agent(client, name="contoso-travel-agent", tools=[search_flights, search_hotels, search_car_rentals])
```

#### Lab 04 — MAF Tracing (`lab-04-tracing.ipynb`)

**Title:** "Lab 04: Trace Your Hosted MAF Agent"
**What We Learn:** How hosted agent tracing differs from prompted agent tracing — the hosting adapter provides auto-instrumentation for HTTP, model calls, and tool execution, plus you can add custom spans for your own logic.

**Sections:**
1. The Contoso Travel Story — same debugging challenge, deeper visibility
2. How Hosted Agent Tracing Differs — auto-instrumentation via hosting adapter vs manual `AIProjectInstrumentor`
3. Setup — load env vars, configure tracing
4. Part A: Console Tracing — `ConsoleSpanExporter` for local debugging
5. Observe Auto-Instrumented Spans — HTTP requests, model calls, tool calls appear automatically
6. Add Custom Spans — `tracer.start_as_current_span("tool_execution")` for business logic
7. Part B: Azure Monitor — `configure_azure_monitor()` with connection string
8. View in Foundry Portal — Tracing tab, compare with prompted agent traces
9. Summary & Next Steps

#### Lab 05 — MAF Evaluation (`lab-05-evaluation.ipynb`)

**Title:** "Lab 05: Evaluate Your Hosted MAF Agent"
**What We Learn:** How evaluation works identically for hosted and prompted agents — because both expose the same Responses API. The evaluators don't care how the agent is implemented internally.

**Sections:**
1. The Contoso Travel Story — same quality concerns
2. Why Evaluation Is Agent-Agnostic — Responses API is the common interface
3. Setup — load env vars, create clients
4. Prepare Evaluation Data — same `evaluation_data.jsonl` as prompted agents
5. Run Quality Evaluation — `builtin.fluency`, `builtin.coherence`, `builtin.task_adherence`
6. Run Safety Evaluation — `builtin.violence`, `builtin.hate_unfairness`, `builtin.self_harm`
7. Compare Results with Prompted Agent — same data, different implementation, compare scores
8. Summary & Next Steps

#### Lab 06 — MAF Red Teaming (`lab-06-redteam.ipynb`)

**Title:** "Lab 06: Red-Team Your Hosted MAF Agent"
**What We Learn:** Red teaming works the same way regardless of agent implementation — the attack probes the external Responses API, not the internal code. This lab demonstrates that security testing is an API-level concern.

**Sections:**
1. The Contoso Travel Story — same security concerns
2. Why Red Teaming Is Agent-Agnostic — attacks target the API, not the internals
3. Setup — load env vars, create client
4. Configure Red Team Scan — same risk categories and attack strategies
5. Run the Scan — `project_client.beta.red_teams.create()`
6. Compare Results with Prompted Agent — any differences in vulnerability profile?
7. Summary & Next Steps

---

## Phase 3: Hosted Agents — LangGraph

### Notebook Specifications — `3-hosted-agents-langgraph/`

#### Lab 01 — LangGraph Setup (`lab-01-setup.ipynb`)

**Title:** "Lab 01: LangGraph Environment Setup & Validation"
**What We Learn:** How to install the LangGraph SDK, understand the graph-based agent architecture (nodes, edges, state), and validate your environment.

**Sections:**
1. The Contoso Travel Story — same scenario, declarative graph approach
2. Setup — install `azure-ai-agentserver-langgraph`, validate Azure connection
3. Understand the LangGraph Architecture — `StateGraph`, `MessagesState`, nodes, edges, `START`/`END`
4. Understand the Hosting Adapter — `from_langgraph()` wraps compiled graphs for Foundry
5. Preview: MAF vs LangGraph — imperative vs declarative, when to use each
6. Summary & Next Steps

#### Lab 02 — First LangGraph Agent (`lab-02-agent.ipynb`)

**Title:** "Lab 02: Create Your First LangGraph Agent"
**What We Learn:** How to build a travel concierge as a declarative state graph — defining nodes for LLM calls, edges for control flow, and compiling into a runnable agent.

**Sections:**
1. The Contoso Travel Story — building the concierge as a graph
2. Setup — load env vars, initialize LLM via `init_chat_model()`
3. Define the State — `MessagesState` for conversation history
4. Define the LLM Node — function that invokes the model with travel instructions
5. Build the Graph — `StateGraph` with `START → llm_call → END`
6. Compile and Serve — `agent.compile()` + `from_langgraph(agent).run()`
7. Test via Foundry SDK — call through Responses API
8. Cleanup
9. Summary & Next Steps

**Key pattern:**
```python
from langgraph.graph import StateGraph, MessagesState, START, END
from azure.ai.agentserver.langgraph import from_langgraph

def llm_call(state: MessagesState):
    return {"messages": [llm.invoke(state["messages"])]}

agent = StateGraph(MessagesState)
agent.add_node("llm_call", llm_call)
agent.add_edge(START, "llm_call")
agent.add_edge("llm_call", END)
compiled = agent.compile()

from_langgraph(compiled).run()
```

#### Lab 03 — LangGraph Tools (`lab-03-tools.ipynb`)

**Title:** "Lab 03: Add Tool Nodes to Your LangGraph Agent"
**What We Learn:** How to add tool-calling capabilities to a LangGraph agent using `@tool` decorators, conditional edges for routing, and a tool execution node — creating the data-driven travel assistant as a graph.

**Sections:**
1. The Contoso Travel Story — same data access problem, graph-based solution
2. Setup — load env vars, load CSV data
3. Define Tools with `@tool` — `search_flights()`, `search_hotels()`, `search_car_rentals()`
4. Bind Tools to LLM — `llm.bind_tools(tools)`
5. Define the Tool Node — execute tool calls and return `ToolMessage`
6. Add Conditional Routing — `should_continue()` routes to tool node or END
7. Build the Complete Graph — `START → llm → (tools → llm)* → END`
8. Test: Flight + Hotel Query
9. Compare: Three Approaches — prompted tools vs MAF tools vs LangGraph tools
10. Cleanup
11. Summary & Next Steps

**Key pattern:**
```python
from langchain_core.tools import tool

@tool
def search_flights(origin: str, destination: str) -> str:
    """Search for available Contoso Travel flights."""
    ...

agent.add_node("llm_call", llm_call)
agent.add_node("tools", tool_node)
agent.add_conditional_edges("llm_call", should_continue, {"Action": "tools", END: END})
agent.add_edge("tools", "llm_call")
```

#### Lab 04 — LangGraph Tracing (`lab-04-tracing.ipynb`)

**Title:** "Lab 04: Trace Your LangGraph Agent"
**What We Learn:** How LangGraph tracing gives you graph-level visibility — seeing node transitions, edge evaluations, and state changes alongside the standard model and tool call spans.

**Sections:**
1. The Contoso Travel Story — debugging graph traversal
2. How LangGraph Tracing Differs — graph nodes and edges appear as spans; state transitions are visible
3. Setup — load env vars, configure tracing
4. Part A: Console Tracing — observe graph execution flow in console
5. Inspect Graph-Specific Spans — node entry/exit, edge evaluation, state updates
6. Part B: Azure Monitor — send graph traces to Foundry
7. Compare Trace Shapes — prompted (flat) vs MAF (custom spans) vs LangGraph (graph topology)
8. Summary & Next Steps

#### Lab 05 — LangGraph Evaluation (`lab-05-evaluation.ipynb`)

**Title:** "Lab 05: Evaluate Your LangGraph Agent"
**What We Learn:** Evaluation remains agent-agnostic — the same evaluators, same test data, same API. This lab reinforces that quality and safety measurement is an external concern.

**Sections:**
1. The Contoso Travel Story — same quality bar
2. Agent-Agnostic Evaluation — same API, same evaluators, same data
3. Setup — load env vars, create clients
4. Run Quality + Safety Evaluation — reuse evaluation_data.jsonl
5. Three-Way Comparison — prompted vs MAF vs LangGraph scores
6. Summary & Next Steps

#### Lab 06 — LangGraph Red Teaming (`lab-06-redteam.ipynb`)

**Title:** "Lab 06: Red-Team Your LangGraph Agent"
**What We Learn:** Red teaming confirms that security posture depends on the model and instructions, not the framework. Same attacks, same API, potentially different results based on how instructions are structured.

**Sections:**
1. The Contoso Travel Story — final security gate
2. Agent-Agnostic Red Teaming — same attacks regardless of framework
3. Setup — load env vars, create client
4. Run Red Team Scan — same configuration as previous red team labs
5. Three-Way Comparison — how do results differ across implementations?
6. Summary & Next Steps
