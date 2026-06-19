import json


planner_scores = []

research_scores = []

financial_scores = []

writer_scores = []

overall_scores = []


with open(
    "results/evaluation_results.json",
    "r"
) as f:

    for line in f:

        result = json.loads(
            line
        )

        trajectory = result[
            "trajectory_score"
        ]

        planner_scores.append(
            trajectory[
                "planner_score"
            ]
        )

        research_scores.append(
            trajectory[
                "research_score"
            ]
        )

        financial_scores.append(
            trajectory[
                "financial_score"
            ]
        )

        writer_scores.append(
            trajectory[
                "writer_score"
            ]
        )

        overall_scores.append(
            trajectory[
                "overall_score"
            ]
        )


print("\nAGENT SCORECARD\n")


print(
    f"Planner Average: "
    f"{sum(planner_scores)/len(planner_scores):.2f}"
)

print(
    f"Research Average: "
    f"{sum(research_scores)/len(research_scores):.2f}"
)

print(
    f"Financial Average: "
    f"{sum(financial_scores)/len(financial_scores):.2f}"
)

print(
    f"Writer Average: "
    f"{sum(writer_scores)/len(writer_scores):.2f}"
)

print(
    f"Overall Average: "
    f"{sum(overall_scores)/len(overall_scores):.2f}"
)
averages = {

    "Planner":
        sum(planner_scores) /
        len(planner_scores),

    "Research":
        sum(research_scores) /
        len(research_scores),

    "Financial":
        sum(financial_scores) /
        len(financial_scores),

    "Writer":
        sum(writer_scores) /
        len(writer_scores)
}

weakest = min(
    averages,
    key=averages.get
)

strongest = max(
    averages,
    key=averages.get
)

print(
    f"\nStrongest Node: {strongest}"
)

print(
    f"Weakest Node: {weakest}"
)