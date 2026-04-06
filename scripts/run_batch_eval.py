"""Run batch evaluation for contoso-travel-portal agent via Azure CLI REST calls."""
import json
import subprocess
import sys
import time

PROJECT_ENDPOINT = "https://aie-contoso-travel-resource.services.ai.azure.com/api/projects/aie-contoso-travel"
API_VERSION = "2025-11-15-preview"
AGENT_NAME = "contoso-travel-portal"
AGENT_VERSION = "5"
JUDGE_DEPLOYMENT = "gpt-4.1"
DATASET_FILE = ".foundry/datasets/contoso-travel-portal-eval-seed-v1.jsonl"

EVALUATORS = ["relevance", "task_adherence", "intent_resolution", "indirect_attack"]


def az_rest(method, url, body=None):
    cmd = ["az", "rest", "--method", method, "--url", url, "--resource", "https://ai.azure.com"]
    if body:
        cmd += ["--body", json.dumps(body)]
        cmd += ["--headers", "Content-Type=application/json"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: {result.stderr}", file=sys.stderr)
        return None
    if result.stdout.strip():
        return json.loads(result.stdout)
    return {}


def load_dataset(path):
    rows = []
    with open(path) as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def create_batch_eval():
    input_data = load_dataset(DATASET_FILE)
    print(f"Loaded {len(input_data)} test queries from {DATASET_FILE}")

    body = {
        "agentName": AGENT_NAME,
        "agentVersion": AGENT_VERSION,
        "evaluatorNames": EVALUATORS,
        "deploymentName": JUDGE_DEPLOYMENT,
        "inputData": input_data,
        "evaluationName": f"{AGENT_NAME}-smoke-core-phase1"
    }

    url = f"{PROJECT_ENDPOINT}/evaluations/runs?api-version={API_VERSION}"
    print(f"Creating batch evaluation run...")
    print(f"  Agent: {AGENT_NAME} v{AGENT_VERSION}")
    print(f"  Judge: {JUDGE_DEPLOYMENT}")
    print(f"  Evaluators: {', '.join(EVALUATORS)}")
    print(f"  Dataset: {len(input_data)} queries")

    result = az_rest("POST", url, body)
    if result is None:
        print("Failed to create batch evaluation.", file=sys.stderr)
        sys.exit(1)

    return result


def poll_eval(eval_id, run_id):
    url = f"{PROJECT_ENDPOINT}/evaluations/{eval_id}/runs/{run_id}?api-version={API_VERSION}"
    print(f"\nPolling evaluation run: {run_id}")
    print(f"Evaluation group: {eval_id}")

    while True:
        result = az_rest("GET", url)
        if result is None:
            print("Failed to poll evaluation status.", file=sys.stderr)
            sys.exit(1)

        status = result.get("status", "unknown")
        print(f"  Status: {status}")

        if status in ("Completed", "completed", "Failed", "failed", "Cancelled", "cancelled"):
            return result

        time.sleep(15)


def main():
    result = create_batch_eval()
    print(f"\nCreation response:")
    print(json.dumps(result, indent=2))

    eval_id = result.get("evaluationId") or result.get("id", "")
    run_id = result.get("runId") or result.get("id", "")

    if eval_id and run_id and eval_id != run_id:
        final = poll_eval(eval_id, run_id)
    elif eval_id:
        # Try listing runs for this eval
        list_url = f"{PROJECT_ENDPOINT}/evaluations/{eval_id}?api-version={API_VERSION}&isRequestForRuns=true"
        runs = az_rest("GET", list_url)
        if runs:
            print(f"\nEvaluation runs:")
            print(json.dumps(runs, indent=2))
    else:
        print("\nCould not extract evaluation/run IDs from response.")
        print("Full response saved for inspection.")

    # Save result
    output_path = f".foundry/results/dev/eval-creation-response.json"
    with open(output_path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\nResult saved to {output_path}")


if __name__ == "__main__":
    main()
