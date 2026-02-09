from openai import OpenAI

client = OpenAI()


def summarize_research(content):

    prompt = f"""
Summarize key insights from this research:

{content}
"""

    res = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return res.output_text
