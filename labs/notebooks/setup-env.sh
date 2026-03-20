#!/usr/bin/env bash
# ============================================================
#  Contoso Travel Workshop — Environment Setup Script
# ============================================================
#  This script:
#    1. Checks Azure CLI login status (prompts az login if needed)
#    2. Creates a .env file from sample.env (if it doesn't exist)
#    3. Auto-populates values it can discover via Azure CLI
#    4. Reports which values still need manual entry
#
#  Usage:
#    chmod +x setup-env.sh
#    ./setup-env.sh
#
#  Prerequisites:
#    - Azure CLI (az) installed
#    - A Microsoft Foundry project already created
# ============================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${SCRIPT_DIR}/.env"
SAMPLE_FILE="${SCRIPT_DIR}/sample.env"

# ── Colors ──
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo ""
echo -e "${CYAN}╔══════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║  🧳 Contoso Travel Workshop — Environment Setup        ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════════════╝${NC}"
echo ""

# ────────────────────────────────────────────────────────────
#  Step 1: Check Azure CLI login
# ────────────────────────────────────────────────────────────
echo -e "${BLUE}[1/5]${NC} Checking Azure CLI authentication..."

if ! command -v az &> /dev/null; then
    echo -e "${RED}  ✗ Azure CLI (az) is not installed.${NC}"
    echo "    Install it: https://learn.microsoft.com/en-us/cli/azure/install-azure-cli"
    exit 1
fi

if az account show &> /dev/null; then
    ACCOUNT_NAME=$(az account show --query "user.name" -o tsv 2>/dev/null || echo "unknown")
    SUBSCRIPTION_NAME=$(az account show --query "name" -o tsv 2>/dev/null || echo "unknown")
    echo -e "${GREEN}  ✓ Logged in as: ${ACCOUNT_NAME}${NC}"
    echo -e "${GREEN}  ✓ Subscription: ${SUBSCRIPTION_NAME}${NC}"
else
    echo -e "${YELLOW}  ⚠ Not logged in to Azure CLI.${NC}"
    echo -e "${YELLOW}    Running 'az login --use-device-code'...${NC}"
    echo ""
    az login --use-device-code
    echo ""
    echo -e "${GREEN}  ✓ Login successful!${NC}"
fi

# ────────────────────────────────────────────────────────────
#  Step 2: Create .env from sample.env if it doesn't exist
# ────────────────────────────────────────────────────────────
echo ""
echo -e "${BLUE}[2/5]${NC} Checking .env file..."

if [ ! -f "${SAMPLE_FILE}" ]; then
    echo -e "${RED}  ✗ sample.env not found at: ${SAMPLE_FILE}${NC}"
    echo "    Make sure you're running this script from the labs/notebooks/ directory."
    exit 1
fi

if [ ! -f "${ENV_FILE}" ]; then
    cp "${SAMPLE_FILE}" "${ENV_FILE}"
    echo -e "${GREEN}  ✓ Created .env from sample.env${NC}"
else
    echo -e "${GREEN}  ✓ .env already exists (will update empty values)${NC}"
fi

# ────────────────────────────────────────────────────────────
#  Helper: set a value in .env only if currently empty
# ────────────────────────────────────────────────────────────
set_env_if_empty() {
    local key="$1"
    local value="$2"
    local current
    current=$(grep "^${key}=" "${ENV_FILE}" | cut -d'=' -f2-)
    if [ -z "${current}" ] && [ -n "${value}" ]; then
        # Use a different delimiter for sed to handle URLs with /
        sed -i "s|^${key}=.*|${key}=${value}|" "${ENV_FILE}"
        echo -e "${GREEN}  ✓ ${key} → ${value:0:50}...${NC}"
        return 0
    elif [ -n "${current}" ]; then
        echo -e "${GREEN}  ✓ ${key} already set${NC}"
        return 0
    else
        return 1
    fi
}

# ────────────────────────────────────────────────────────────
#  Step 3: Discover subscription & resource group
# ────────────────────────────────────────────────────────────
echo ""
echo -e "${BLUE}[3/5]${NC} Discovering Azure resources..."

# Get subscription ID
SUB_ID=$(az account show --query "id" -o tsv 2>/dev/null || echo "")
set_env_if_empty "AZURE_SUBSCRIPTION_ID" "${SUB_ID}" || true

# Try to find AI Services / Foundry resources
echo ""
echo -e "${BLUE}[4/5]${NC} Looking for AI Services accounts and Foundry projects..."

# Find Azure AI Services accounts (type: Microsoft.CognitiveServices/accounts with kind=AIServices)
AI_ACCOUNTS=$(az resource list \
    --resource-type "Microsoft.CognitiveServices/accounts" \
    --query "[?kind=='AIServices' || kind=='OpenAI'].{name:name, rg:resourceGroup, location:location}" \
    -o json 2>/dev/null || echo "[]")

ACCOUNT_COUNT=$(echo "${AI_ACCOUNTS}" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))" 2>/dev/null || echo "0")

if [ "${ACCOUNT_COUNT}" -eq "0" ]; then
    echo -e "${YELLOW}  ⚠ No AI Services accounts found in subscription.${NC}"
    echo -e "${YELLOW}    Create a Foundry project first (see Lab 00).${NC}"
elif [ "${ACCOUNT_COUNT}" -ge "1" ]; then
    # Use the first account found (or let user pick if multiple)
    ACCOUNT_NAME=$(echo "${AI_ACCOUNTS}" | python3 -c "import sys,json; print(json.load(sys.stdin)[0]['name'])" 2>/dev/null)
    ACCOUNT_RG=$(echo "${AI_ACCOUNTS}" | python3 -c "import sys,json; print(json.load(sys.stdin)[0]['rg'])" 2>/dev/null)

    if [ "${ACCOUNT_COUNT}" -gt "1" ]; then
        echo -e "${YELLOW}  ℹ Found ${ACCOUNT_COUNT} AI Services accounts. Using first: ${ACCOUNT_NAME}${NC}"
        echo "    (Edit .env manually if you need a different one)"
    else
        echo -e "${GREEN}  ✓ Found AI Services account: ${ACCOUNT_NAME}${NC}"
    fi

    set_env_if_empty "AZURE_RESOURCE_GROUP" "${ACCOUNT_RG}" || true

    # Build the MODEL_ENDPOINT from the account
    ENDPOINT_BASE="https://${ACCOUNT_NAME}.services.ai.azure.com"
    set_env_if_empty "MODEL_ENDPOINT" "${ENDPOINT_BASE}" || true

    # Try to get an API key
    API_KEY=$(az cognitiveservices account keys list \
        --name "${ACCOUNT_NAME}" \
        --resource-group "${ACCOUNT_RG}" \
        --query "key1" -o tsv 2>/dev/null || echo "")
    if [ -n "${API_KEY}" ]; then
        set_env_if_empty "MODEL_API_KEY" "${API_KEY}" || true
    else
        echo -e "${YELLOW}  ⚠ Could not retrieve API key (check permissions)${NC}"
    fi

    # Try to find the project endpoint
    # The project endpoint follows the pattern: https://<account>.services.ai.azure.com/api/projects/<project>
    # Try to discover projects via the AI Services account
    PROJECTS=$(az resource list \
        --resource-type "Microsoft.MachineLearningServices/workspaces" \
        --resource-group "${ACCOUNT_RG}" \
        --query "[?kind=='Project'].{name:name}" \
        -o json 2>/dev/null || echo "[]")

    PROJECT_COUNT=$(echo "${PROJECTS}" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))" 2>/dev/null || echo "0")

    if [ "${PROJECT_COUNT}" -ge "1" ]; then
        PROJECT_NAME=$(echo "${PROJECTS}" | python3 -c "import sys,json; print(json.load(sys.stdin)[0]['name'])" 2>/dev/null)
        PROJECT_ENDPOINT="${ENDPOINT_BASE}/api/projects/${PROJECT_NAME}"
        echo -e "${GREEN}  ✓ Found Foundry project: ${PROJECT_NAME}${NC}"
        set_env_if_empty "AZURE_AI_PROJECT_ENDPOINT" "${PROJECT_ENDPOINT}" || true
    else
        echo -e "${YELLOW}  ⚠ No Foundry projects found in resource group ${ACCOUNT_RG}${NC}"
        echo -e "${YELLOW}    Set AZURE_AI_PROJECT_ENDPOINT manually in .env${NC}"
    fi

    # Try to find model deployments
    DEPLOYMENTS=$(az cognitiveservices account deployment list \
        --name "${ACCOUNT_NAME}" \
        --resource-group "${ACCOUNT_RG}" \
        --query "[].{name:name, model:properties.model.name}" \
        -o json 2>/dev/null || echo "[]")

    DEPLOY_COUNT=$(echo "${DEPLOYMENTS}" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))" 2>/dev/null || echo "0")

    if [ "${DEPLOY_COUNT}" -ge "1" ]; then
        DEPLOY_NAME=$(echo "${DEPLOYMENTS}" | python3 -c "import sys,json; d=json.load(sys.stdin); print(next((x['name'] for x in d if 'gpt' in x.get('model','').lower()), d[0]['name']))" 2>/dev/null)
        echo -e "${GREEN}  ✓ Found model deployment: ${DEPLOY_NAME}${NC}"
        set_env_if_empty "AZURE_AI_MODEL_DEPLOYMENT_NAME" "${DEPLOY_NAME}" || true
    else
        echo -e "${YELLOW}  ⚠ No model deployments found. Deploy a model (e.g., gpt-4.1-mini) in the Foundry portal.${NC}"
    fi
fi

# ────────────────────────────────────────────────────────────
#  Step 5: Final report
# ────────────────────────────────────────────────────────────
echo ""
echo -e "${BLUE}[5/5]${NC} Verifying .env configuration..."
echo ""

MISSING=0
while IFS='=' read -r key value; do
    # Skip comments and empty lines
    [[ "${key}" =~ ^#.*$ ]] && continue
    [[ -z "${key}" ]] && continue
    # Skip optional vars for the final check
    if [[ "${key}" == "AZURE_SUBSCRIPTION_ID" ]] || [[ "${key}" == "AZURE_RESOURCE_GROUP" ]]; then
        continue
    fi
    if [ -z "${value}" ]; then
        echo -e "  ${RED}✗ ${key} — NOT SET${NC}"
        MISSING=$((MISSING + 1))
    else
        DISPLAY="${value:0:40}"
        [ ${#value} -gt 40 ] && DISPLAY="${DISPLAY}..."
        echo -e "  ${GREEN}✓ ${key} = ${DISPLAY}${NC}"
    fi
done < <(grep "^[A-Z]" "${ENV_FILE}")

echo ""
if [ "${MISSING}" -eq "0" ]; then
    echo -e "${GREEN}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║  🎉 All required variables are set! You're ready.       ║${NC}"
    echo -e "${GREEN}╚══════════════════════════════════════════════════════════╝${NC}"
else
    echo -e "${YELLOW}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${YELLOW}║  ⚠  ${MISSING} variable(s) need manual entry.                  ║${NC}"
    echo -e "${YELLOW}║  Edit: ${ENV_FILE}  ║${NC}"
    echo -e "${YELLOW}╚══════════════════════════════════════════════════════════╝${NC}"
fi

echo ""
echo -e "  ${CYAN}📄 .env location: ${ENV_FILE}${NC}"
echo -e "  ${CYAN}📝 Reference:     ${SAMPLE_FILE}${NC}"
echo ""
