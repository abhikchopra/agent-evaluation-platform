import json


def save_trace(result):

    with open(
        "results/evaluation_results.json",
        "a"
    ) as f:

        json.dump(result, f)

        f.write("\n")