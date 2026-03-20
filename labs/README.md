# Workshop Guide

This repository contains all the code and instructions required to complete the _core_ 2-hour workshop described in the Session agenda. It also contains _more_ labs that you should be able to explore in your own time later. **You will need your own Azure subscription** to complete this workshop. 


## 1. Pre-Requisites

1. Personal GitHub account → We use GitHub Codespaces by default.
1. Active Azure subscription → With sufficient permissions as outlined below.
1. Familiarity with Python and Jupyter Notebooks → GitHub Copilot can help!

You need a Python development environment with Visual Studio Code and relevant command-line tools and extensions installed. This repository is instrumented with a `devcontainer.json` to simplify setup. **We recommend using GitHub Codespaces to for fast and consistent setup**.

## 2. Getting Started

1. **Open a Private Browser** → Log into GitHub and navigate to [this link](https://github.com/Azure-Samples/microsoft-foundry-e2e-agent-observability-workshop/fork) to fork the repo.
1. **Complete the Fork Workflow** → you now have a personal sandbox you can experiment in.
1. **Launch GitHub Codespaces** from this fork → opens a new browser tab with a VS Code IDE
1. **Wait till session is ready** → verify that all VS Code extensions are installed & terminal is active.

You can now move on to the **SETUP** stage of the session outline below, and start with the first lab.


## 3. Session Outline

The workshop is setup to take you on an end-to-end developer journey. You will start at the Microsoft Foundry Portal (low-code) _for initial setup & validation_, then migrate to a Visual Studio Code (code-first) experience using GitHub Codespaces _for active agent development & operationalization_. Each step is documented using a lab notebook for convenience, as shown below. 


| Step | Description | Lab Links |
|:---|:---|:---|
| ✅ | **PRESENTER OVERVIEW** - 30 mins| |
| ✅ | **FORK REPO & LAUNCH CODESPACES** - 5 mins| |
| ☑️ |  | **CODESPACES READY** |
|  👉🏽| **SETUP** - 20 mins| |
| 1 | Setup Foundry Project using Portal. Create & validate first agent. | Lab-0 |
| 2 | Configure & Validate Dev Environment (GitHub Codespaces). | Lab-1|
| 3 | Create prompted agent (code-first) using Foundry SDK | Lab-2|
| 4 | Create hosted agent (low-code) using AI Toolkit.  | Lab-3 |
| 5 | Create hosted agent (low-code) using Azure Developer CLI |  Lab-4 |
| ☑️ |  | **CHECKPOINT 1** |
| | **TRACING** - 20 mins| |
| 1 | Trace a prompted agent | |
| 2 | Trace a hosted agent | |
| ☑️ |  | **CHECKPOINT 2** |
| | **EVALUATIONS** - 20 mins| |
| 1 | Evaluate a prompted agent | |
| 2 | Evaluate a hosted agent | |
| ☑️ |  | **CHECKPOINT 3** |
| | **RED TEAMING** - 20 mins| |
| 1 | Red Team a prompted agent | |
| 2 | Red Team a hosted agent | |
| ☑️ |  | **CHECKPOINT 4** |
| | **TEARDOWN**- 5 mins| |
| 1 | Delete the resource group | |
| 2 | Verify models were released | |
| ☑️ |  | **CLEANUP COMPLETE** |
| | | |


## 4. Questions or Comments?

🛑 | _The MVP Summit session is under NDA. Please do NOT make your fork public or share your feedback in a public forum at this time._ 

1. Use the feedback form provided in the MVP Summit to send us comments for now.
1. The repository may be made public at a later date - after which we will open up Issues for further feedback.
