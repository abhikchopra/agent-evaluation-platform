from config import *

from langchain_google_vertexai import ChatVertexAI

import json

llm = ChatVertexAI(
    model="gemini-2.5-flash"
)


def judge_report(report):

    prompt = f"""
    Evaluate this investment report.

    Return ONLY JSON.

    {{
      "accuracy": score,
      "completeness": score,
      "reasoning": score,
      "investment_quality": score,
      "overall": score
    }}

    Score from 1 to 10.

    Report:

    {report}
    """

    response = llm.invoke(prompt)

    try:

        raw = response.content

        print("\nRAW JUDGE RESPONSE:")
        print(raw)

        raw = raw.replace(
            "```json",
            ""
        )

        raw = raw.replace(
            "```",
            ""
        )

        return json.loads(
            raw.strip()
        )

    except Exception as e:

        print(
            f"\nJUDGE PARSE ERROR: {e}"
        )

        return {
            "accuracy": 5,
            "completeness": 5,
            "reasoning": 5,
            "investment_quality": 5,
            "overall": 5
        }