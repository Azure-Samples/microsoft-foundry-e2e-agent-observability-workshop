# Deploy A Prompt Agent using AITK Agent Builder

## Current Status

1. We have an existing Foundry resource and project
1. We have a deployed model and a sample prompt agent 
1. We have GitHub Codespaces open, with AITK installed

_For now, we have not done any local environment setup for development in GitHub Codespaces. Let's see what AITK can do for us, next_.

## AITK vs. Foundry Extension

The AI Toolkit extension also installs the Microsoft Foundry extension by default. The latter [provides a Foundry-specific low-code UI/UX](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode) experience within VS Code. The table below shows screenshots of the two extensions side-by-side for comparison. Note:

1. Each extension can be accessed with a unique icon on the sidebar (see orange box for AITK and blue for Foundry). 
1. The Foundry sidebar will be retired in June 2026, and all operations will happen via AITK - so prioritize that

| Foundry Extension | AITK Extension |
|:---:|:---:|
| ![Foundry](./assets/0.foundry-ext.png) | ![AITK](./assets/0.aitk-ext.png) |
| | |


## AITK Quickstart: Prompt Agent

To get started, _sign in_ to Azure and set your default project to the one created via the portal (e.g., `nitya-mvpsummit-demo` is mine). **You are now set to explore and manage your Foundry resources locally, via AITK**

Let's test this out by **creating a prompt agent from AITK** to understand the features and capabilities - and contrast it to the portal experience. Note that you can:

1. Create agents and save them to Foundry
1. Improve agent prompts within VS Code IDE (and save as a new version)
1. Test agents with a playground experience in VS Code (and see traces in portal)

You can also do a lot more with the AITK toolkit - including having it create evaluators and store evaluation results to Foundry. But for now, let's also test our ability to create a _Hosted Agent_ using AITK.


## AITK Quickstart: Hosted Agent

Select the Hosted Agent experience and walk through the steps. Once done, it will restart GitHub Codespaces _with the new codebase added_

1. Main Workspace: `/workspaces/microsoft-foundry-e2e-agent-observability-workshop-FORK`
1. AITK Workspace: `/home/vscode/AIFoundryProjects/contoso-travel-hosted-aitk`

To switch between them use Command Palette (Dev Containers: Open Folder in Container). 
- Or use `File -> Open Workspace from File` and it will treat that folder as the root of the workspace.



