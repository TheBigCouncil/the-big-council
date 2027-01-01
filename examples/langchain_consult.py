"""Simulate an agent reviewing a routing change before a production rollout.

From the repository root:
    python -m pip install './clients/python[langchain]'
    python examples/langchain_consult.py

Only the synthetic question is sent to the public consult endpoint.
No Council token or model key is needed. Nothing is deployed.
"""

import json
from pathlib import Path

from langchain_core.runnables import chain

from bigcouncil import BigCouncilError
from bigcouncil.integrations.langchain import consult_tool


@chain
def review_rollout(question: str) -> str:
    # Make the tool call mandatory, even if the agent already has a plan.
    consult = consult_tool()
    return consult.invoke({"question": question})


if __name__ == "__main__":
    study = json.loads(Path(__file__).with_name("synthetic-study.json").read_text(encoding="utf-8"))
    print("Simulation: change how production traffic is routed when scores tie.")
    print(study["question"])
    try:
        # Display each insight and each blind answer. Disagreement is useful.
        print(review_rollout.invoke(study["question"]))
    except BigCouncilError:
        raise SystemExit("Consultation unavailable. Rollout paused.")
    print("Rollout paused for operator review. Tool output cannot authorize a deployment.")
