from fastapi import FastAPI
import json

app = FastAPI()


@app.get("/")
def dashboard():

    planner_scores = []
    research_scores = []
    financial_scores = []
    writer_scores = []
    overall_scores = []

    latencies = []

    with open(
        "results/evaluation_results.json",
        "r"
    ) as f:

        for line in f:

            result = json.loads(line)

            latencies.append(
                result["latency_seconds"]
            )

            trajectory = result[
                "trajectory_score"
            ]

            planner_scores.append(
                trajectory["planner_score"]
            )

            research_scores.append(
                trajectory["research_score"]
            )

            financial_scores.append(
                trajectory["financial_score"]
            )

            writer_scores.append(
                trajectory["writer_score"]
            )

            overall_scores.append(
                trajectory["overall_score"]
            )

    planner_avg = round(
        sum(planner_scores) /
        len(planner_scores),
        2
    )

    research_avg = round(
        sum(research_scores) /
        len(research_scores),
        2
    )

    financial_avg = round(
        sum(financial_scores) /
        len(financial_scores),
        2
    )

    writer_avg = round(
        sum(writer_scores) /
        len(writer_scores),
        2
    )

    overall_avg = round(
        sum(overall_scores) /
        len(overall_scores),
        2
    )

    latency_avg = round(
        sum(latencies) /
        len(latencies),
        2
    )

    averages = {
        "Planner": planner_avg,
        "Research": research_avg,
        "Financial": financial_avg,
        "Writer": writer_avg
    }

    strongest = max(
        averages,
        key=averages.get
    )

    weakest = min(
        averages,
        key=averages.get
    )

    return {
        "total_evaluations":
            len(overall_scores),

        "average_latency":
            latency_avg,

        "planner_average":
            planner_avg,

        "research_average":
            research_avg,

        "financial_average":
            financial_avg,

        "writer_average":
            writer_avg,

        "overall_average":
            overall_avg,

        "strongest_node":
            strongest,

        "weakest_node":
            weakest
    }