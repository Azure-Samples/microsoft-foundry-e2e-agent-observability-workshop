# Workshop Guide

This workshop takes you on an end-to-end developer journey — from creating your first AI agent to tracing, evaluating, and red-teaming it before production. You'll build the **Contoso Travel** multi-agent system using one of three implementation approaches, then apply observability and security best practices that work across all of them.

**You will need your own Azure subscription** to complete this workshop.

---

## 1. Pre-Requisites

1. **GitHub account** → We use GitHub Codespaces for a consistent dev environment.
1. **Active Azure subscription** → With permissions to create AI Services and Foundry projects.
1. **Familiarity with Python and Jupyter Notebooks** → GitHub Copilot can help!

This repository includes a `devcontainer.json` for automated setup. **We recommend GitHub Codespaces for fast, consistent setup** — all tools, extensions, and dependencies are pre-installed.

---

## 2. Getting Started

1. **Fork this repo** → Navigate to the fork link and complete the workflow. You now have a personal sandbox.
1. **Launch GitHub Codespaces** from your fork → Opens VS Code in a new browser tab.
1. **Wait for setup to complete** → Verify extensions are installed and the terminal is active.
1. **Complete Lab 00 (Setup)** → This creates the Foundry project, deploys a model, and configures environment variables. **This step is shared across all paths.**

Once Lab 00 is done, pick your implementation path below.

---

## 3. Implementation Approaches

This workshop implements the same Contoso Travel scenario three different ways. Each path is a complete end-to-end journey that can be finished in **~75 minutes** (after setup). Pick the one that matches your interest, then explore the others as time permits.

| Approach | Folder | What You Build | Best For |
|----------|--------|---------------|----------|
| **Prompted Agents** | `1-prompt-agents/` | Agents defined via SDK instructions + function tools | Fastest path — no custom hosting, learn core observability concepts |
| **Hosted Agents (MAF)** | `2-hosted-agents-maf/` | Custom Python agents with in-process tools | Full control — custom business logic, ML models, direct data access |
| **Hosted Agents (LangGraph)** | `3-hosted-agents-langgraph/` | Declarative graph-based agents with conditional routing | Visual control flow — graph topology visible in traces |


> **Key insight:** 
> Evaluation and red teaming work identically across all three approaches — they test external behavior through the Responses API. 
> Tracing is where the approaches differ, giving progressively deeper visibility from prompted → MAF → LangGraph.

---

## 4. Workshop Architecture

### Notebooks vs. Source Code

This repo contains **two independent codebases** that implement the same Contoso Travel scenario:

| | `labs/notebooks/` | `src/contoso-travel-maf/` and `src/contoso-travel-lg/` |
|---|---|---|
| **Purpose** | Educational walkthrough — build an agent step-by-step | Production-ready agent for deployment to Foundry Agent Service |
| **Runs where** | Locally in the notebook kernel | Deployed to Foundry via `deploy.sh` |
| **Contains** | Tools defined inline, agent built in-process | Self-contained app: `agent.py`, `tools.py`, `agent.yaml`, `Dockerfile` |
| **Requires the other?** | No | No |

They share no imports — the notebooks are self-contained learning exercises, `src/` is deployable production code.

### What Each Lab Targets

| Lab | What Happens | Runs Against |
|---|---|---|
| **01 Setup** | Install SDKs, validate `.env`, explore data | Local environment |
| **02 Agent** | Build a concierge agent (MAF `BaseAgent` or LangGraph `StateGraph`) | **Local** — `agent.run()` in-process |
| **03 Tools** | Add flight/hotel/car search tools, test queries | **Local** — tools execute in-process |
| **04 Tracing** | Configure OpenTelemetry, trace a query to console + Azure Monitor | **Foundry** — creates a `PromptAgentDefinition` on Foundry |
| **05 Evaluation** | Run quality (fluency, coherence, task adherence) and safety evaluators | **Foundry** — creates a `PromptAgentDefinition` on Foundry |
| **06 Red Team** | Run adversarial attacks (jailbreak, crescendo) | **Model endpoint** — targets the deployed model directly |

> **Why do Labs 04-06 use `PromptAgentDefinition` instead of the custom agent from Lab 02?**
> This is intentional. Labs 04-06 demonstrate that tracing, evaluation, and red teaming are **agent-agnostic** — they work through the Responses API regardless of whether the agent is a prompted agent, a MAF `BaseAgent`, or a LangGraph `StateGraph`. The framework doesn't matter at the observability layer.

### Two Testing Flows

**Flow 1: Full Learning Path** (recommended for first-time users)

Run Labs 01-06 sequentially. Labs 01-03 teach you to build locally, Labs 04-06 teach observability against Foundry-hosted agents. No deployment needed — the notebooks create lightweight agents on-the-fly.

```
Lab 00 (Setup) → Lab 01 → Lab 02 → Lab 03 → Lab 04 → Lab 05 → Lab 06
                  ──── build locally ────   ── observe on Foundry ──
```


**Flow 2: Deploy First, Then Observe** (for production-focused testing)

If you want to skip the build-from-scratch labs and go straight to observability against a **production-deployed agent**:

1. **Complete Lab 00** — Create Foundry project, deploy model, configure `.env`
2. **Deploy the production agent:**
   ```bash
   # For MAF:
   cd src/contoso-travel-maf && bash deploy.sh

   # For LangGraph:
   cd src/contoso-travel-lg && bash deploy.sh
   ```
3. **Run Labs 04-06 directly** — These labs create their own test agents via `PromptAgentDefinition`, so they work independently. If you want to trace/evaluate/red-team your *deployed* agent instead, update the agent name/version in the notebook cells to point to your deployed agent.

> **Note:** Labs 04-06 are designed to be self-contained — they create and clean up their own agents. The `src/` deployment gives you a persistent production agent you can also test against from the Foundry portal UI.

---

## 5. Session Outline

### Phase 0: Setup (Shared — All Paths) · ~15 min

Complete this first regardless of which path you choose.

| Step | What You Do | Notebook |
|:-----|:------------|:---------|
| 0.1 | Fork repo, launch Codespaces, wait for setup | _(see Getting Started above)_ |
| 0.2 | Create Foundry project, deploy model, enable App Insights, configure `.env` | [Lab 00 — Setup](notebooks/0-setup/lab-00-setup.ipynb) |

---

### Path A: Prompted Agents · ~75 min

| Step | What You Do | Notebook | ~Time |
|:-----|:------------|:---------|:------|
| A.1 | Install SDK, validate environment, explore sample data | [Lab 01 — Setup](notebooks/1-prompt-agents/lab-01-setup.ipynb) | 10 min |
| A.2 | Create your first prompted agent (Contoso Travel concierge) | [Lab 02 — Agent](notebooks/1-prompt-agents/lab-02-agent.ipynb) | 10 min |
| A.3 | Add function tools for flight, hotel, and car rental search | [Lab 03a — Tools](notebooks/1-prompt-agents/lab-03a-tools.ipynb) | 10 min |
| A.4 | Orchestrate specialist agents into a multi-agent workflow | [Lab 03b — Workflow](notebooks/1-prompt-agents/lab-03b-workflow.ipynb) | 10 min |
| A.5 | Instrument with OpenTelemetry tracing (console + Azure Monitor) | [Lab 04 — Tracing](notebooks/1-prompt-agents/lab-04-tracing.ipynb) | 10 min |
| A.6 | Run quality and safety evaluations at scale | [Lab 05 — Evaluation](notebooks/1-prompt-agents/lab-05-evaluation.ipynb) | 15 min |
| A.7 | Red-team with adversarial attacks (jailbreak, crescendo) | [Lab 06 — Red Teaming](notebooks/1-prompt-agents/lab-06-redteam.ipynb) | 10 min |

---

### Path B: Hosted Agents — Microsoft Agent Framework (MAF) · ~75 min

| Step | What You Do | Notebook | ~Time |
|:-----|:------------|:---------|:------|
| B.1 | Install MAF SDK, understand hosted agent architecture | [Lab 01 — Setup](notebooks/2-hosted-agents-maf/lab-01-setup.ipynb) | 10 min |
| B.2 | Build a custom concierge agent with `BaseAgent` | [Lab 02 — Agent](notebooks/2-hosted-agents-maf/lab-02-agent.ipynb) | 15 min |
| B.3 | Add local function tools with `Annotated` type hints | [Lab 03 — Tools](notebooks/2-hosted-agents-maf/lab-03-tools.ipynb) | 10 min |
| B.4 | Trace hosted agents (auto-instrumentation + custom spans) | [Lab 04 — Tracing](notebooks/2-hosted-agents-maf/lab-04-tracing.ipynb) | 15 min |
| B.5 | Evaluate quality and safety (same API, same evaluators) | [Lab 05 — Evaluation](notebooks/2-hosted-agents-maf/lab-05-evaluation.ipynb) | 15 min |
| B.6 | Red-team the hosted agent (same attacks, same methodology) | [Lab 06 — Red Teaming](notebooks/2-hosted-agents-maf/lab-06-redteam.ipynb) | 10 min |

> **Deploy first?** The production-ready app is in `src/contoso-travel-maf/`. Run `bash deploy.sh` to deploy to Foundry Agent Service before starting the tracing/eval/redteam labs.

---

### Path C: Hosted Agents — LangGraph · ~75 min

| Step | What You Do | Notebook | ~Time |
|:-----|:------------|:---------|:------|
| C.1 | Install LangGraph SDK, understand graph-based architecture | [Lab 01 — Setup](notebooks/3-hosted-agents-langgraph/lab-01-setup.ipynb) | 10 min |
| C.2 | Build a concierge agent as a `StateGraph` | [Lab 02 — Agent](notebooks/3-hosted-agents-langgraph/lab-02-agent.ipynb) | 15 min |
| C.3 | Add `@tool` nodes with conditional routing | [Lab 03 — Tools](notebooks/3-hosted-agents-langgraph/lab-03-tools.ipynb) | 10 min |
| C.4 | Trace graph execution (node spans, edge routing, state changes) | [Lab 04 — Tracing](notebooks/3-hosted-agents-langgraph/lab-04-tracing.ipynb) | 15 min |
| C.5 | Evaluate quality and safety (same API, three-way comparison) | [Lab 05 — Evaluation](notebooks/3-hosted-agents-langgraph/lab-05-evaluation.ipynb) | 15 min |
| C.6 | Red-team and complete the workshop | [Lab 06 — Red Teaming](notebooks/3-hosted-agents-langgraph/lab-06-redteam.ipynb) | 10 min |

> **Deploy first?** The production-ready app is in `src/contoso-travel-lg/`. Run `bash deploy.sh` to deploy to Foundry Agent Service before starting the tracing/eval/redteam labs.

---

### Teardown · ~5 min

When you're done, clean up your Azure resources:

1. **Delete the resource group** containing your Foundry project
2. **Verify model deployments were released** (check the Models + endpoints page)
3. **Stop your Codespace** (or it will auto-stop after idle timeout)

---

## 6. Questions or Feedback?

Use the Issues tab on this repository to share questions, bugs, or suggestions. We welcome contributions — see the [Contributing](../README.md#contributing) section in the main README.
