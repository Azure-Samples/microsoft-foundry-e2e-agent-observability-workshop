# Deploy A Hosted Agent with VS Code

In this  [quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode), you:

- Set up a hosted agent sample with Foundry tools (web search and MCP)
- Test the agent locally
- Deploy to Foundry Agent Service
- Verify your agent in the Foundry playground

These are the steps we'll cover below - ✅ indicates pre-completed steps.

1. [Create a Foundry Project](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#step-1-create-a-foundry-project) - we created it manually ✅
1. [Deploy a Model](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#step-2-deploy-a-model) - we deployed `gpt-4.1-mini` ✅
1. [Create Hosted Agent project](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#step-3-create-a-hosted-agent-project) - we'll start here (below)
1. [Install Dependencies](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#step-4-install-dependencies)
1. [Test Agent Locally](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#step-5-test-the-agent-locally)
1. [Deploy To Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#step-6-deploy-to-foundry-agent-service)
1. [Verify and test agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#verify-and-test-your-agent)
1. [Cleanup resources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#clean-up-resources) - ‼️important!

<br/>

## 1. Use the AITK Extension

The instructons to created a Hosted Agent specify the [Microsoft Foundry Extension in VS Code](https://marketplace.visualstudio.com/items?itemName=TeamsDevApp.vscode-ai-foundry). However, as you can see in the screenshots below, this extension will soon be deprecated in favor of the [AI Toolkit extension for VS Code](https://code.visualstudio.com/docs/intelligentapps/overview) which installs it by default (now) and will integrate all features seamlessly into its own sidebar (next).

**This project devcontainer is already instrumented with AITK so that is the process we are following here. Click the AITK icon to open its sidebar menu.**


| AITK Extension ✅ | Foundry Extension ❌ |
|:---:|:---:|
| ![FX](./assets/0-foundry-extension.png) | ![AITK](./assets/0-aitk-extension.png)|

<br/>

## 2. Complete "Create New Hosted Agent" Workflow

### 2.1 Open Command Palette (Ctrl+Shift+P)

Type "Microsoft Foundry" and select the _Create new Hosted Agent_ option.

![Screenshot](./assets/1-aitk1-command-palette.png)

### 2.2 Select Agent Type (Single Agent)

![Screenshot](./assets/1-aitk2-choose-agent-type.png)

### 2.3  Choose Language (Python)

![Screenshot](./assets/1-aitk3-choose-language.png)

### 2.4 Select Deployed Model (gpt-4.1-mini)

![Screenshot](./assets/1-aitk4-choose-model.png)

### 2.5 Select Default Folder (.hosted/AITK-demo)

![Screenshot](./assets/1-aitk5-choose-folder.png)

### 2.6 Define Agent Name (travel-planner-aitk)

![Screenshot](./assets/1-aitk6-agent-name.png)


### 2.7 Confirm to Create

After a few minutes you may find it _launches a new browser tab_ with the Codespaces open to just the _travel-planner-aitk_ agent folder as shown below. This is still in the same repository - just a convenience view into the same Codespaces that provides clear focus on agent. _You should be able to use the original codespaces and just change directory to `.hosted/AITK-demo/travel-planner-aitk` instead).

![Screenshot](./assets/1-aitk7-project-launched.png)

<br/>

## 3. Install Dependencies

Let's follow [these instructions](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?view=foundry&pivots=vscode#step-4-install-dependencies) and setup a virtual environment for this project separately.

```bash
# Change directory
cd .hosted/AITK-demo/travel-planner-aitk

# Activate virtual environment
python -m venv .venv
source .venv/bin/activate

# Install Dependencies
pip install -r requirements.txt

# Verify installs
pip list | grep azure-ai
```

You should see something like this. _Your environment is ready_.

```bash
agent-framework-azure-ai                 1.0.0rc3
azure-ai-agents                          1.2.0b5
azure-ai-agentserver-agentframework      1.0.0b16
azure-ai-agentserver-core                1.0.0b16
azure-ai-inference                       1.0.0b9
azure-ai-projects                        2.0.0b4
```


<br/>

## 4. Test The Agent Locally

The agent is defined in `main.py`. Take a minute to open the file and study the contents. Specifically, look for:

1. Environment variables - should have project endpoint & model name
1. Agent instructions - define its task to search for hotes
1. Agent Tools - look at the "get_available_hotels" function

Note that since the AITK extension is already logged into your Azure subscription, it removes the need to do manual _.env_ setup. The extension just gets that done for you - giving you a fast start! **To test this agent, run this command from the terminal:**

```bash
python main.py
```

In Codespaces, you may see a pop-up showing the server is running on port 8088. Visiting it will give a 404-NotFound since there is nothing at the base URL to return. However, the API endpoint is live and we can test it, next - using this curl command:

```bash
curl -sS -H "Content-Type: application/json" -X POST http://localhost:8088/responses \
   -d '{"input": "Find me hotels in Seattle for March 20-23, 2025 under $200 per night","stream":false}'
```

It takes a few minutes - buy you should see something like this as the response object:

```json
{"object":"response","metadata":{"foundry_agents_metadata":"{\"package\": {\"name\": \"azure-ai-agentserver-agentframework\", \"version\": \"1.0.0b16\"}, \"runtime\": {\"python_version\": \"3.12.13\", \"platform\": \"Linux-6.8.0-1044-azure-x86_64-with-glibc2.41\", \"host_name\": \"\", \"replica_name\": \"\"}}"},"agent":null,"conversation":null,"type":"message","role":"assistant","temperature":1.0,"top_p":1.0,"user":"","id":"resp_6QcjjraGzTNSU6kOSFWWzuK4Ic7QDcSkssC43gk2hL3AtGO2oO","created_at":1774260571,"output":[{"id":"func_6QcjjraGzTNSU6kOSFQ5OsWPkQMr65IKpz3IzSCf22KKdN8jKd","type":"function_call","status":"completed","call_id":"[\"run_NyoBxCPBfdO60roGtXMtc9Hg\", \"call_BvXoOPmblHt0dg3V53gDcVzM\"]","name":"get_available_hotels","arguments":"{\"check_in_date\":\"2025-03-20\",\"check_out_date\":\"2025-03-23\",\"max_price\":200}"},{"id":"funcout_6QcjjraGzTNSU6kOSF9ARYLWVNxiVjgVE1wJ0DNIgx0L720DYJ","type":"function_call_output","status":"completed","call_id":"[\"run_NyoBxCPBfdO60roGtXMtc9Hg\", \"call_BvXoOPmblHt0dg3V53gDcVzM\"]","output":"[\"Available hotels in Seattle from 2025-03-20 to 2025-03-23 (3 nights):\\n\\n**Contoso Suites**\\n   Location: Downtown\\n   Rating: 4.5/5\\n   $189/night (Total: $567)\\n\\n**Fabrikam Residences**\\n   Location: Pike Place Market\\n   Rating: 4.2/5\\n   $159/night (Total: $477)\\n\\n**Northwind Inn**\\n   Location: Capitol Hill\\n   Rating: 4.0/5\\n   $139/night (Total: $417)\\n\\n**Relecloud Hotel**\\n   Location: University District\\n   Rating: 3.8/5\\n   $99/night (Total: $297)\\n\\n\"]"},{"id":"msg_6QcjjraGzTNSU6kOSFCYCQEFOwdCHbfUB4g855RPiiFL4l2fjh","type":"message","status":"completed","role":"assistant","content":[{"type":"output_text","text":"I found several hotels in Seattle for your dates, March 20-23, 2025, under $200 per night:\n\n1. Contoso Suites (Downtown) - $189/night, rated 4.5/5\n2. Fabrikam Residences (Pike Place Market) - $159/night, rated 4.2/5\n3. Northwind Inn (Capitol Hill) - $139/night, rated 4.0/5\n4. Relecloud Hotel (University District) - $99/night, rated 3.8/5\n\nWould you like more details about any of these hotels or help with something else related to your Seattle trip?","annotations":[],"logprobs":[]}]}],"parallel_tool_calls":true,"status":"completed"}
```

The actual *output_text* segment displayed to a user is:

```bash
I found several hotels in Seattle for your dates, March 20-23, 2025, under $200 per night:\n\n1. Contoso Suites (Downtown) - $189/night, rated 4.5/5\n2. Fabrikam Residences (Pike Place Market) - $159/night, rated 4.2/5\n3. Northwind Inn (Capitol Hill) - $139/night, rated 4.0/5\n4. Relecloud Hotel (University District) - $99/night, rated 3.8/5\n\nWould you like more details about any of these hotels or help with something else related to your Seattle trip?
```

This shows the agent is functioning _and_ calling the right "get_available_hotels" tool to get hotels matching your ask. _Feel free to replace the test input with a different request and try this again to explore edge cases_.

<br/>

## 5. Deploy Agent To Foundry Service

1. Open the Command Palette (Ctrl+Shift+P) again.
1. Select Microsoft Foundry: Deploy Hosted Agent.
