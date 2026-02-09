import json
from openai import OpenAI
from dotenv import load_dotenv
from app.tools.search_tool import search_tools, execute_tool
from app.pipelines.summarizer import summarize_research

client = OpenAI()


def load_planner_prompt():

    with open("app/prompts/planner_prompt.txt") as f:
        return f.read()


def run_research_agent(topic):

    planner_prompt = load_planner_prompt()

    # Step 1 — Ask LLM to plan + search

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": planner_prompt},
            {"role": "user", "content": topic}
        ],
        tools=search_tools
    )

    output = response.output[0]

    if output.type == "function_call":

        tool_name = output.name
        arguments = json.loads(output.arguments)

        # Step 2 — Execute search
        raw_content = execute_tool(tool_name, arguments)

        # Step 3 — Summarize
        summary = summarize_research(raw_content)

        return summary

    return response.output_text
