from config import *

from langchain_google_vertexai import ChatVertexAI

import json


llm = ChatVertexAI(
    model="gemini-2.5-flash"
)


def judge_trajectory(data):

    prompt = f"""
    Evaluate this agent workflow.

    Question:
    {data["question"]}

    Planner Output:
    {data["research_plan"]}

    Research Output:
    {data["research_notes"]}

    Financial Output:
    {data["financial_analysis"]}

    Writer Output:
    {data["report"]}

    Return ONLY JSON.

    {{
      "planner_score": 0,
      "research_score": 0,
      "financial_score": 0,
      "writer_score": 0,
      "overall_score": 0
    }}

    Score each stage from 1 to 10.

    Evaluation Criteria:

    Planner:
    - Quality of research plan
    - Coverage of key areas

    Research:
    - Depth of research
    - Relevance of findings

    Financial:
    - Quality of financial analysis
    - Soundness of investment reasoning

    Writer:
    - Clarity
    - Structure
    - Recommendation quality

    Overall:
    - Overall workflow quality
    """

    response = llm.invoke(prompt)

    try:

        raw = response.content

        print("\nRAW TRAJECTORY RESPONSE:")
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
            f"\nTRAJECTORY PARSE ERROR: {e}"
        )

        return {
            "planner_score": 5,
            "research_score": 5,
            "financial_score": 5,
            "writer_score": 5,
            "overall_score": 5
        }