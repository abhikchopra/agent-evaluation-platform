import json
import requests

from judge import judge_report
from trajectory_judge import judge_trajectory

from metrics import (
    start_timer,
    end_timer
)

from trace_logger import save_trace


API_URL = "http://127.0.0.1:8000/analyze"


with open(
    "evaluation_dataset.json",
    "r"
) as f:

    dataset = json.load(f)


for test_case in dataset:

    question = test_case["question"]

    print(
        f"\nEvaluating: {question}"
    )

    start = start_timer()

    response = requests.post(
        API_URL,
        json={
            "question": question
        }
    )

    response.raise_for_status()

    workflow_output = response.json()

    latency = end_timer(start)

    # -------------------------
    # FINAL REPORT EVALUATION
    # -------------------------

    judge_result = judge_report(
        workflow_output["report"]
    )

    # -------------------------
    # TRAJECTORY EVALUATION
    # -------------------------

    trajectory_score = judge_trajectory(
        {
            "question": question,

            "research_plan":
                workflow_output[
                    "research_plan"
                ],

            "research_notes":
                workflow_output[
                    "research_notes"
                ],

            "financial_analysis":
                workflow_output[
                    "financial_analysis"
                ],

            "report":
                workflow_output[
                    "report"
                ]
        }
    )

    # -------------------------
    # SAVE RESULT
    # -------------------------

    result = {

        "question": question,

        "latency_seconds":
            latency,

        "judge_result":
            judge_result,

        "trajectory_score":
            trajectory_score
    }

    save_trace(result)

    # -------------------------
    # CONSOLE OUTPUT
    # -------------------------

    print(
        "\nFinal Report Evaluation:"
    )

    print(
        json.dumps(
            judge_result,
            indent=2
        )
    )

    print(
        "\nTrajectory Evaluation:"
    )

    print(
        json.dumps(
            trajectory_score,
            indent=2
        )
    )

    print(
        f"\nCompleted in {latency}s"
    )

    print(
        "\n----------------------------------"
    )