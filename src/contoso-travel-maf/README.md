# Contoso Travel Agent — Microsoft Agent Framework

A production-ready travel concierge agent built with the Microsoft Agent Framework (MAF). It searches Contoso Travel's flight, hotel, and car rental inventory across five destination pairs (Seattle↔Paris, NYC↔London, SF↔Tokyo, Chicago↔Rome, Denver↔Cancún), returning real pricing and availability data.

## Prerequisites

- Python 3.11+
- Azure subscription with an AI Foundry project
- Foundry Agent Service access (`azd` CLI installed)

## Environment Variables

| Variable | Description |
|---|---|
| `AZURE_AI_PROJECT_ENDPOINT` | Your Azure AI Foundry project endpoint (required) |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Model deployment name (default: `gpt-4.1-mini`) |

## Quick Start

**Run locally:**

```bash
pip install -r requirements.txt
export AZURE_AI_PROJECT_ENDPOINT="https://<your-project>.services.ai.azure.com/api/projects/<id>"
python agent.py
```

**Deploy to Foundry Agent Service:**

```bash
azd agent deploy
```

## Project Structure

```
contoso-travel-maf/
├── agent.py           # Main agent entry point
├── agent.yaml         # Foundry deployment manifest
├── tools.py           # Flight, hotel, and car rental search tools
├── requirements.txt   # Python dependencies
├── Dockerfile         # Container build for deployment
├── README.md
└── data/
    ├── flights.csv
    ├── hotels.csv
    └── car_rentals.csv
```
