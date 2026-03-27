# WORKSHOP: Observe, Protect & Optimize your AI Agents With Microsoft Foundry Control Plane

## Session Description

Want to build trustworthy agentic solutions? You need end-to-end observability and security that is built-in and not bolted-on. In this workshop, we’ll look at the Foundry Control Plane in Microsoft Foundry and go hands-on with three key features - Evaluations, Tracing and Red Teaming - and build intuition for using the “Operate” tab on the Foundry portal as a command center for monitoring our deployed solutions for insights.


## Application Scenario

We'll use a familiar scenario across all labs, allowing us to think about features and outcomes in the context of a real-world use case. 

**Contoso Travel** is a fictitious mid-size travel agency whose team of human advisors can no longer keep up with the volume of customer inquiries. They need an AI-powered travel assistant — a system of intelligent agents that can search real inventory, make personalized recommendations, and plan multi-leg trips just like their best human advisors.

Let's see how we can build an agentic implementation with observability in focus.

<br/>

## Workshop Outline

### Setup: UI-First with Foundry Portal

This is your chance to get familiar with the new Foundry portal experience and quickstart workflow. Create a **Contoso Travel Portal** _prompt agent_ with just a few clicks - getting a deployed model and activated Application Insights resource created along the way.

We can use this agent to quickly get a sense for the key observability features using the Foundry Portal - and allow you to experiment with them before writing a single line of code.
- Tracing - try a test prompt - observe trace elements in portal
- Evaluations - explore default metrics - create a new evaluation run
- Red Teaming - explore risks & attacks - create a red teaming scan

Then, it's time to pick a path for _prototyping_ code-first! Here, we want to take that base agent and do more complex development with it. You can pick one of two paths to follow:

### Path 1: Code-First With Foundry SDK

This is a **structured path** where you run notebooks in order, look at what happens in the code, and build your intuition for the various features in the Foundry SDK - with a sandbox you can use to explore them in more detail later.

By the end of it, you should have built a _workflow agent_ that reflects the multi-agent solution approach using the basic Foundry SDK and APIs (no framework).


### Path 2: Code-First With Foundry Skills 🆕

This is the **experimental path** where you will go on an open-ended journey to explore the new _Foundry Skills_ capabilities to streamline your development workflow with coding agents (using GitHub Copilot chat).

By the end of this journey, you should have a better intuition for the new _observe_ sub-skill - watch as the coding agent takes you from a basic agent, to building out evaluation datasets, running batch evaluations, analyzing the outcomes, building custom evaluators and more.

_This path is non-determinsitic_ - while we may all start with the same initial prompt, the continuation of the journey will be customized to the conversational decisions you make, as you explore the skill further. **Your feedback here is valuable!!**

<br/>

## Microsoft Foundry Tools & Experiences

Microsoft Foundry provides different tools and features to streamline developer experiences for both low-code and code-first developers. We have instrumented this repository with a _devcontainer_ that has all dependencies pre-installed so you can use this as a sandbox to explore any of the following later:

- Foundry Portal - low-code UI experience perfect for initial planning
- Foundry SDK - code-first experience perfect for complex prototyping
- AI Toolkit Extension - bring low-code UI experiences into VS Code
- Copilot for Azure Extension - bring "skills" into VS Code for coding agents
- Azure CLI & Azure Developer CLI - command-line tools to simplify infra setup

In our default paths, we prioritize _starting_ at the Foundry Portal then getting familiar with either the Foundry SDK option (traditional way) or Foundry Skills option (coding agent way) as the next step.

<br/>

## Future Work: Explore Hosted Agents

Keep an eye on the repo for updates over the next few weeks. Our goal is to add additional paths as described below - which can explore Foundry Skills and end-to-end observability workflows for _hosted agent_ implementations for the same Contoso Travel scenario.


| Approach | Folder | Framework | Best For |
|----------|--------|-----------|----------|
| **Prompt Agents** | `1-prompt-agents/` | Azure AI Projects SDK | Simple agents defined via instructions + tools, no custom hosting |
| **Hosted Agents (MAF)** | `2-hosted-agents-maf/` | Microsoft Agent Framework | Custom Python agents with in-process tools, business logic, ML models |
| **Hosted Agents (LangGraph)** | `3-hosted-agents-langgraph/` | LangGraph + Foundry Adapter | Declarative graph-based agents with visual control flow and conditional routing |

One takeaway is that evaluation and red-teaming are **agent-agnostic** — they test external behavior through Responses API regardless of how hat agent was implementated. Tracing is where the **approaches differ** most, giving you progressively deeper visibility from prompt → MAF → LangGraph.

## Getting Started

Visit the [Workshop Guide](./labs/README.md) page to get started. You will need to use your own Azure subscription for this lab. Don't forget to tear down the resources at the end, to avoid unnecessary costs.


## Relevant Resources 

The figure below provides a great visual representation of the _Foundry Control Plane_ capabilities. It combines capabilities for _security, compliance, fleet management and observability_ into a unified role-aware management interface accessed through the Microsoft Foundry portal.  

In this workshop, we focus mostly on the _Observability_ features (tracing, evaluations, metrics) and explore _red teaming_ in the context of _adversarial testing_ that aligns with both evaluations (how) and security (why) components of Foundry Control Plane. Use the linked resources to learn more about individual features:

| Resource | Description |
|----------|-------------|
| [Foundry Control Plane Overview](https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview?view=foundry) | Enterprise-wide visibility, governance, and control of AI agents, models & tools |
| [Observability Overview](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability?view=foundry) | Monitor, understand, and troubleshoot your AI agents |
| [Agent Tracing Overview](https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-agent-concept?view=foundry) | OpenTelemetry (OTel) protocols & semantic conventions support in Foundry |
| [Evaluations Overview](https://learn.microsoft.com/en-us/azure/foundry/concepts/built-in-evaluators?view=foundry) | Built-in and custom evaluators for quality, safety & agentic performance |
| [Red Teaming Overview](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent?view=foundry) | Adversarial testing for targeted risk categories & attack strategies |

![FCP](./labs/assets/foundry-control-plane.png)

## Contributing

This project welcomes contributions and suggestions.  Most contributions require you to agree to a
Contributor License Agreement (CLA) declaring that you have the right to, and actually do, grant us
the rights to use your contribution. For details, visit [Contributor License Agreements](https://cla.opensource.microsoft.com).

When you submit a pull request, a CLA bot will automatically determine whether you need to provide
a CLA and decorate the PR appropriately (e.g., status check, comment). Simply follow the instructions
provided by the bot. You will only need to do this once across all repos using our CLA.

This project has adopted the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
For more information see the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) or
contact [opencode@microsoft.com](mailto:opencode@microsoft.com) with any additional questions or comments.

## Trademarks

This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft
trademarks or logos is subject to and must follow
[Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
Use of Microsoft trademarks or logos in modified versions of this project must not cause confusion or imply Microsoft sponsorship.
Any use of third-party trademarks or logos are subject to those third-party's policies.